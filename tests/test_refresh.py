import datetime as dt,io,json,sys,unittest
from pathlib import Path
import openpyxl
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from refresh import parse,changes,milestone
class Tests(unittest.TestCase):
 def fixture(self, rows):
  w=openpyxl.Workbook();s=w.active;s.title='Project Details - Large Gen'
  s.append(['INR','Project Name','County','Capacity (MW)','Fuel','Technology','IA Signed','FIS Approved','Construction Start','Approved for Synchronization'])
  for r in rows:s.append(r)
  b=io.BytesIO();w.save(b);return b.getvalue()
 def test_signed_adjustments_and_legacy_dates(self):
  p=parse(self.fixture([['26INR0001','Repower','Ward',-5,'WIN','WT',dt.datetime(1900,1,1),None,None,None],['26INR0002','Battery','Hale',0,'OTH','BA',dt.datetime(2026,1,1),dt.datetime(2026,1,2),None,None]]))
  self.assertEqual(sum(r['mw'] for r in p),-5);self.assertEqual(p[0]['stage'],'No IA date reported');self.assertEqual(p[1]['fuel'],'Battery');self.assertEqual(p[1]['stage'],'IA + FIS dates reported')
 def test_sync_priority(self):
  p=parse(self.fixture([['26INR0001','A','Hale',100,'SOL','PV',None,None,dt.datetime(2026,1,1),dt.datetime(2026,2,1)]]))
  self.assertEqual(p[0]['stage'],'Synchronization approved')
 def test_duplicate_rejected(self):
  r=['26INR0001','A','Hale',100,'SOL','PV',None,None,None,None]
  with self.assertRaisesRegex(ValueError,'Duplicate'):parse(self.fixture([r,r]))
 def test_missing_schema(self):
  w=openpyxl.Workbook();w.active.title='Project Details - Large Gen';b=io.BytesIO();w.save(b)
  with self.assertRaises(ValueError):parse(b.getvalue())
 def test_diff_absence_not_cancellation(self):
  d=changes([{'id':'a','mw':10},{'id':'b','mw':5}],[{'id':'a','mw':20},{'id':'c','mw':8}])
  self.assertEqual(d['added'],['c']);self.assertEqual(d['absent'],['b']);self.assertEqual(d['changed'][0]['fields']['mw'],{'before':10,'after':20})
 def test_zone_and_source_changes_have_details(self):
  old={'id':'26INR0001','zone':'WEST','source_sheet':'Large Gen','mw':10}
  for key,value in [('zone','NORTH'),('source_sheet','Revised sheet')]:
   new={**old,key:value};result=changes([old],[new])
   self.assertEqual(result['changed'][0]['fields'],{key:{'before':old[key],'after':value}})
 def test_snapshot_diff_matches_source_snapshots(self):
  d=json.loads((Path(__file__).resolve().parents[1]/'data/queue.json').read_text())
  self.assertEqual(d['changes'],changes(d['previous']['projects'],d['current']['projects']))
 def test_live_snapshot_reconciliation(self):
  d=json.loads((Path(__file__).resolve().parents[1]/'data/queue.json').read_text())
  for snapshot in [d['current'],d['previous']]:
   rows=snapshot['projects'];self.assertEqual(len(rows),len({r['id'] for r in rows}))
   groups={}
   for r in rows:groups[r['stage']]=groups.get(r['stage'],0)+r['mw']
   self.assertAlmostEqual(sum(groups.values()),sum(r['mw'] for r in rows),places=5)
if __name__=='__main__':unittest.main()
