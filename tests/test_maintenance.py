import copy,io,json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from refresh import select_reports,persist_result,parse
import test_refresh
class MaintenanceTests(unittest.TestCase):
 def doc(self,name,date,status='P'):
  return {'Document':{'FriendlyName':name,'PublishDate':date,'SecurityStatus':status}}
 def test_distinct_months_and_latest_revision(self):
  newer=self.doc('GIS_Report_November2026','2026-12-03')
  older=self.doc('GIS_Report_November2026','2026-12-01')
  oct=self.doc('GIS_Report_October_2026','2026-11-02')
  self.assertEqual(select_reports([older,oct,newer,self.doc('GIS_Report_December2026','2027-01-02','S')]),[newer['Document'],oct['Document']])
 def test_abbreviated_month_names(self):
  rows=[self.doc('GIS_Report_Jun2026','2026-07-01'),self.doc('GIS_Report_May2026','2026-06-01')]
  self.assertEqual(select_reports(rows),[x['Document'] for x in rows])
 def test_single_month_rejected(self):
  with self.assertRaises(ValueError):select_reports([self.doc('GIS_Report_November2026','2026-12-01')])
 def snapshot(self,digest):return {'sha256':digest*64,'projects':[],'report':'GIS'}
 def result(self):return {'generated_at':'first','current':self.snapshot('a'),'previous':self.snapshot('b')}
 def test_no_churn_and_archive(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);a=self.result();self.assertTrue(persist_result(root,a));raw=(root/'queue.json').read_bytes()
   b=copy.deepcopy(a);b['generated_at']='later';self.assertFalse(persist_result(root,b))
   self.assertEqual(raw,(root/'queue.json').read_bytes());self.assertEqual(len(list((root/'history').glob('*.json'))),2)
 def test_rollover_retains_both_previous_snapshots(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);persist_result(root,self.result());new=self.result();new['current']=self.snapshot('c');new['previous']=self.snapshot('a')
   self.assertTrue(persist_result(root,new));self.assertEqual(len(list((root/'history').glob('*.json'))),3)
 def test_nonfinite_capacity_rejected(self):
  # A boolean is not a valid MW quantity, despite being an int subclass.
  fixture=test_refresh.Tests().fixture([['26INR0001','A','Hale',True,'SOL','PV',None,None,None,None]])
  with self.assertRaises(ValueError):parse(fixture)
if __name__=='__main__':unittest.main()
