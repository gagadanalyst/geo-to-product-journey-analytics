import tempfile
import unittest
from pathlib import Path
from analytics_engineering.import_ga4_csv import build_snapshot

DIMENSIONS={"daily_performance.csv":"Date","acquisition_channels.csv":"Session default channel group","landing_pages.csv":"Landing page + query string","devices.csv":"Device category","countries.csv":"Country"}
TOTAL=",3,4,4,2,0.5,Grand total"
class ImportTests(unittest.TestCase):
 def write(self,d,prop="ProductBench",period="20261201-20261204"):
  for name,dim in DIMENSIONS.items():
   lines=["# ----------------------------------------","# "+prop,"# ProductBench exploration","# "+period,"# ----------------------------------------",",".join([dim,"Total users","Sessions","Views","Engaged sessions","Engagement rate"])]
   if name=="daily_performance.csv": lines += ["20261201,1,1,1,1,1","20261202,2,3,3,1,0.333333"]
   elif name=="acquisition_channels.csv": lines += ["Referral,1,2,2,0,0","AI Assistant,1,1,1,1,1","Organic Search,1,1,1,1,1"]
   elif name=="landing_pages.csv": lines += ["/start/?campaign=private,3,4,4,2,0.5"]
   elif name=="devices.csv": lines += ["desktop,3,4,4,2,0.5"]
   else: lines += ["India,2,2,2,2,1","United Kingdom,1,2,2,0,0"]
   lines.append(TOTAL); (d/name).write_text("\\n".join(lines)+"\\n")
 def test_imports_and_normalizes_five_exports(self):
  with tempfile.TemporaryDirectory() as t:
   d=Path(t); self.write(d); x=build_snapshot(d,extracted_at="2026-12-05T12:00:00+00:00")
  self.assertEqual(x["metrics"]["sessions"],4); self.assertEqual(x["daily"][0]["date"],"2026-12-01")
  self.assertEqual(x["channels"][1]["channel"],"AI Assistant"); self.assertEqual(x["landing_pages"][0]["landing_page"],"/start/")
  self.assertEqual(x["countries"][0]["country"],"India")
 def test_accepts_ga4_blank_line_whitespace_and_reordered_headers_with_zero_totals(self):
  with tempfile.TemporaryDirectory() as t:
   d=Path(t)
   for name,dimension in DIMENSIONS.items():
    header=[dimension,"Total users","Sessions","Engaged sessions","Views","Engagement rate "]
    (d/name).write_text("\\n".join([
     "# ----------------------------------------","# ProductBench","# GEO project exploration",
     "# 20261107-20261204","# ----------------------------------------","",
     ",".join(header),"",",0,0,0,0,0,Grand total",""
    ]))
   x=build_snapshot(d)
  self.assertEqual(x["metrics"],{"total_users":0,"sessions":0,"page_views":0,"engaged_sessions":0,"engagement_rate":0})
  self.assertEqual(x["daily"],[]); self.assertEqual(x["channels"],[])
 def test_rejects_other_property(self):
  with tempfile.TemporaryDirectory() as t:
   d=Path(t); self.write(d,prop="Analytics Engineer Portfolio")
   with self.assertRaisesRegex(ValueError,"do not publish another property's traffic"): build_snapshot(d)
 def test_rejects_period_mismatch(self):
  with tempfile.TemporaryDirectory() as t:
   d=Path(t); self.write(d); p=d/"countries.csv"; p.write_text(p.read_text().replace("20261201-20261204","20261101-20261130"))
   with self.assertRaisesRegex(ValueError,"same reporting period"): build_snapshot(d)
 def test_rejects_inconsistent_totals(self):
  with tempfile.TemporaryDirectory() as t:
   d=Path(t); self.write(d); p=d/"countries.csv"; p.write_text(p.read_text().replace(TOTAL,",3,5,4,2,0.4,Grand total"))
   with self.assertRaisesRegex(ValueError,"does not match daily performance"): build_snapshot(d)
 def test_rejects_missing_file(self):
  with tempfile.TemporaryDirectory() as t:
   with self.assertRaises(FileNotFoundError): build_snapshot(Path(t))
if __name__=="__main__": unittest.main()
