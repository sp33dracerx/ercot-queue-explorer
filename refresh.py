"""Rebuild public dashboard snapshots directly from ERCOT GIS workbooks."""
import argparse, datetime as dt, hashlib, io, json, re
import math
import zipfile
from pathlib import Path
import httpx
import openpyxl
CATALOG='https://www.ercot.com/misapp/servlets/IceDocListJsonWS?reportTypeId=15933'
SOURCE='https://www.ercot.com/mp/data-products/data-product-details?id=PG7-200-ER'

# Admission limits calibrated against the public October/November 2026 GIS
# workbooks (60/61 members, under 2.7 MB expanded). These are not a sandbox
# or a bound on XML object memory/CPU. Fail explicitly when a source grows.
XLSX_MAX_COMPRESSED_BYTES = 25_000_000
XLSX_MAX_MEMBERS = 512
XLSX_MAX_MEMBER_BYTES = 32_000_000
XLSX_MAX_EXPANDED_BYTES = 64_000_000

def validate_xlsx(content):
    """Check ZIP central-directory admission limits before openpyxl reads XML."""
    if len(content) > XLSX_MAX_COMPRESSED_BYTES:
        raise ValueError('XLSX compressed size exceeds limit')
    try:
        with zipfile.ZipFile(io.BytesIO(content)) as z:
            members = z.infolist()
            if not members or len(members) > XLSX_MAX_MEMBERS:
                raise ValueError('XLSX member count outside limits')
            seen = set()
            total = 0
            for member in members:
                name = member.filename
                parts = name.rstrip('/').split('/')
                if (not name or name.startswith('/') or '\\' in name
                        or ':' in name or any(p in ('', '.', '..') for p in parts)):
                    raise ValueError('Unsafe XLSX member path')
                if name in seen:
                    raise ValueError('XLSX duplicate member')
                seen.add(name)
                if member.flag_bits & 1:
                    raise ValueError('XLSX encrypted member unsupported')
                if member.compress_type not in (zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED):
                    raise ValueError('XLSX compression unsupported')
                if member.file_size > XLSX_MAX_MEMBER_BYTES:
                    raise ValueError('XLSX member size exceeds limit')
                total += member.file_size
                if total > XLSX_MAX_EXPANDED_BYTES:
                    raise ValueError('XLSX expanded size exceeds limit')
    except zipfile.BadZipFile as exc:
        raise ValueError('Malformed XLSX archive') from exc

def scalar(v):
    if isinstance(v,(dt.datetime,dt.date)):
        return v.date().isoformat() if isinstance(v,dt.datetime) else v.isoformat()
    return v.strip() if isinstance(v,str) else v

def milestone(v):
    # Legacy 1900 placeholders mean no actual date is known.
    if isinstance(v,(dt.datetime,dt.date)): return v.year>1900
    return False

def parse(content):
    validate_xlsx(content)
    w=openpyxl.load_workbook(io.BytesIO(content),data_only=True,read_only=True)
    s=w['Project Details - Large Gen']; rows=iter(s.values)
    for h in rows:
        if h[0]=='INR' and 'Capacity (MW)' in h: break
    else: raise ValueError('Expected GIS header missing; schema needs review')
    cols={str(v).strip():i for i,v in enumerate(h) if v is not None}
    required=['INR','Project Name','County','Capacity (MW)','Fuel','Technology','IA Signed','FIS Approved','Construction Start','Approved for Synchronization']
    if any(k not in cols for k in required): raise ValueError('Missing required GIS columns')
    out=[]; seen=set()
    for n,row in enumerate(rows,1):
        g=lambda k: row[cols[k]] if k in cols and cols[k]<len(row) else None
        ident=g('INR')
        if not isinstance(ident,str) or not re.fullmatch(r'\d{2}INR\d+',ident.strip()): continue
        ident=ident.strip()
        if ident in seen: raise ValueError(f'Duplicate INR: {ident}; review workbook before publication')
        seen.add(ident)
        mw=g('Capacity (MW)')
        if isinstance(mw,bool) or not isinstance(mw,(int,float)) or not math.isfinite(mw): raise ValueError(f'Non-numeric capacity: {ident}')
        stage=('Synchronization approved' if milestone(g('Approved for Synchronization')) else
               'Construction reported' if milestone(g('Construction Start')) else
               'IA + FIS dates reported' if milestone(g('IA Signed')) and milestone(g('FIS Approved')) else
               'IA date reported' if milestone(g('IA Signed')) else 'No IA date reported')
        fuel={'SOL':'Solar','WIN':'Wind','GAS':'Gas','NUC':'Nuclear','WAT':'Hydro','OIL':'Oil','COA':'Coal'}.get(g('Fuel'),str(g('Fuel') or 'Unknown'))
        if g('Technology')=='BA':fuel='Battery'
        out.append({'id':ident,'name':scalar(g('Project Name')),'developer':scalar(g('Interconnecting Entity')),
                    'county':scalar(g('County')),'zone':scalar(g('CDR Reporting Zone')),'fuel':fuel,
                    'mw':mw,'cod':scalar(g('Projected COD')),'stage':stage,
                    'milestones':{k:scalar(g(k)) for k in required[6:]},'source_sheet':s.title})
    if not out: raise ValueError('No valid records; refusing empty snapshot')
    return out

def changes(old,new):
    a={p['id']:p for p in old};b={p['id']:p for p in new}
    return {'added':sorted(b.keys()-a.keys()),'absent':sorted(a.keys()-b.keys()),
            'changed':[{'id':k,'fields':{f:{'before':a[k].get(f),'after':b[k].get(f)} for f in sorted((a[k].keys() | b[k].keys()) - {'id'}) if a[k].get(f)!=b[k].get(f)}} for k in sorted(a.keys()&b.keys()) if a[k]!=b[k]]}

def fetch(c,url):
    # Enforce the cap during decoded streaming, before buffering the full body.
    with c.stream('GET',url) as r:
        r.raise_for_status()
        content=bytearray()
        for chunk in r.iter_bytes():
            if len(content)+len(chunk)>25_000_000:
                raise ValueError('Response too large')
            content.extend(chunk)
        return bytes(content)

def select_reports(catalog):
    """Choose latest public revision for each of the two newest report months."""
    months = {}
    for item in catalog:
        d = item.get('Document', {})
        match = re.fullmatch(r'GIS_Report_([A-Za-z]+)_?(\d{4})', d.get('FriendlyName', ''))
        if not match or d.get('SecurityStatus') != 'P':
            continue
        try:
            period = dt.datetime.strptime(match[1] + ' ' + match[2], '%B %Y')
        except ValueError:
            period = dt.datetime.strptime(match[1] + ' ' + match[2], '%b %Y')
        month = period.strftime('%Y-%m')
        if month not in months or d['PublishDate'] > months[month]['PublishDate']:
            months[month] = d
    if len(months) < 2:
        raise ValueError('Need two distinct public GIS report months')
    return [months[k] for k in sorted(months, reverse=True)[:2]]


def persist_result(output, result):
    """Retain old/current source snapshots and suppress fetch-time-only writes."""
    destination = output / 'queue.json'
    old = json.loads(destination.read_text()) if destination.exists() else None
    snapshots = [result['current'], result['previous']]
    if old:
        snapshots.extend([old['current'], old['previous']])
    # Content-addressed names preserve revised workbooks as separate evidence.
    archive = output / 'history'
    archive.mkdir(parents=True, exist_ok=True)
    for snapshot in snapshots:
        digest = snapshot['sha256']
        if not re.fullmatch(r'[a-f0-9]{64}', digest):
            raise ValueError('Invalid snapshot hash')
        target = archive / (digest + '.json')
        if not target.exists():
            temporary = target.with_suffix('.tmp')
            temporary.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2))
            temporary.replace(target)
    if old and {k:v for k,v in old.items() if k != 'generated_at'} == {k:v for k,v in result.items() if k != 'generated_at'}:
        return False
    temporary = output / 'queue.tmp'
    temporary.write_text(json.dumps(result, ensure_ascii=False, indent=2))
    temporary.replace(destination)
    return True


def main():
    p=argparse.ArgumentParser();p.add_argument('--output',default='data');args=p.parse_args()
    output=Path(args.output);output.mkdir(parents=True,exist_ok=True)
    with httpx.Client(timeout=40,follow_redirects=False) as c:
        catalog=json.loads(fetch(c,CATALOG))['ListDocsByRptTypeRes']['DocumentList']
        docs=select_reports(catalog)
        snapshots=[]
        for d in docs[:2]:
            ident=d['DocID']
            if not str(ident).isdigit(): raise ValueError('Invalid document identifier')
            url=f'https://www.ercot.com/misdownload/servlets/mirDownload?doclookupId={ident}'
            content=fetch(c,url); projects=parse(content)
            snapshots.append({'report':d['FriendlyName'],'published':d['PublishDate'],'source_url':url,
                'sha256':hashlib.sha256(content).hexdigest(),'projects':projects})
    if len(snapshots)!=2:raise ValueError('Need two GIS snapshots for comparison')
    result={'generated_at':dt.datetime.now(dt.timezone.utc).isoformat(),'source_catalog':SOURCE,
      'population':'Large Gen sheet only; signed MW including zero and negative adjustments. Small Gen excluded.',
      'current':snapshots[0],'previous':snapshots[1],'changes':changes(snapshots[1]['projects'],snapshots[0]['projects'])}
    changed = persist_result(output, result)
    print('Snapshot updated' if changed else 'No substantive snapshot change')
    print(f"Validated {len(snapshots[0]['projects'])} records; {sum(p['mw'] for p in snapshots[0]['projects']):,.2f} signed MW")
if __name__=='__main__':main()
