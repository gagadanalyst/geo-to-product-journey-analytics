#!/usr/bin/env python3
"""Import five GA4 Exploration CSV exports into the ProductBench dashboard JSON."""
import argparse, csv, json, math, re
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
METRICS=("Total users","Sessions","Views","Engaged sessions","Engagement rate")
REPORTS={
 "daily_performance.csv":("Date","daily"),
 "acquisition_channels.csv":("Session default channel group","channels"),
 "landing_pages.csv":("Landing page + query string","landing_pages"),
 "devices.csv":("Device category","devices"),
 "countries.csv":("Country","countries"),
}

def number(value, column):
 try: n=float(value)
 except (TypeError,ValueError) as exc: raise ValueError("Invalid numeric value for "+column+": "+repr(value)) from exc
 if not math.isfinite(n) or n<0 or (column=="Engagement rate" and n>1): raise ValueError("Invalid numeric value for "+column+": "+repr(value))
 if column!="Engagement rate" and not n.is_integer(): raise ValueError(column+" must be an integer")
 return n if column=="Engagement rate" else int(n)

def read_report(path, dimension, expected_property):
 lines=path.read_text(encoding="utf-8-sig").splitlines()
 if len(lines)<6: raise ValueError(path.name+": missing GA4 metadata or header")
 metadata=[line[1:].strip() for line in lines[:5] if line.startswith("#") and line[1:].strip(" #-")]
 prop=metadata[0] if metadata else ""
 if prop.casefold()!=expected_property.casefold():
  raise ValueError(path.name+": expected GA4 property "+repr(expected_property)+", found "+repr(prop)+"; do not publish another property's traffic")
 match=re.fullmatch(r"(\\d{8})-(\\d{8})",metadata[2] if len(metadata)>2 else "")
 if not match: raise ValueError(path.name+": invalid GA4 reporting period")
 period={"start_date":datetime.strptime(match.group(1),"%Y%m%d").date().isoformat(),"end_date":datetime.strptime(match.group(2),"%Y%m%d").date().isoformat()}

 # GA4 Exploration exports can insert blank lines before the CSV header and
 # include harmless trailing whitespace in column names.
 header_line=next((i for i,line in enumerate(lines[5:],start=5) if line.strip() and not line.lstrip().startswith("#")),None)
 if header_line is None: raise ValueError(path.name+": CSV header is missing")
 rows=list(csv.reader(lines[header_line:]))
 header=[cell.strip() for cell in rows[0]] if rows else []
 expected=[dimension,*METRICS]
 if len(header)!=len(expected) or len(set(header))!=len(header) or set(header)!=set(expected):
  raise ValueError(path.name+": expected columns "+repr(expected)+", found "+repr(header))
 indexes={name:i for i,name in enumerate(header)}
 observations=[]; totals=None; seen=set()
 for row in rows[1:]:
  if not row or not any(x.strip() for x in row): continue
  if row[-1].strip()=="Grand total":
   if totals is not None or len(row)!=len(header)+1 or row[indexes[dimension]].strip():
    raise ValueError(path.name+": malformed Grand total row")
   totals={key:number(row[indexes[key]],key) for key in METRICS}; continue
  if len(row)!=len(header): raise ValueError(path.name+": malformed data row "+repr(row))
  label=row[indexes[dimension]].strip()
  if not label or label in seen: raise ValueError(path.name+": empty or duplicate dimension value "+repr(label))
  seen.add(label)
  values={key:number(row[indexes[key]],key) for key in METRICS}
  if dimension=="Date":
   try: label=datetime.strptime(label,"%Y%m%d").date().isoformat()
   except ValueError as exc: raise ValueError(path.name+": invalid GA4 date") from exc
   if not period["start_date"]<=label<=period["end_date"]: raise ValueError(path.name+": date outside reporting period")
  observations.append((label,values))
 if totals is None: raise ValueError(path.name+": Grand total row is missing")
 return {"property":prop,"date_range":period,"totals":totals,"observations":observations}

def build_snapshot(input_dir, expected_property="ProductBench", extracted_at=None):
 reports={}
 for filename,(dimension,section) in REPORTS.items():
  path=Path(input_dir)/filename
  if not path.is_file(): raise FileNotFoundError("Missing GA4 export: "+str(path))
  reports[section]=read_report(path,dimension,expected_property)
 if len({json.dumps(x["date_range"],sort_keys=True) for x in reports.values()})!=1: raise ValueError("All five GA4 exports must use the same reporting period")
 summary=reports["daily"]["totals"]
 for section,report in reports.items():
  for metric in METRICS:
   if not math.isclose(float(report["totals"][metric]),float(summary[metric]),rel_tol=1e-9,abs_tol=1e-9):
    raise ValueError(section+": Grand total for "+metric+" does not match daily performance")
 daily=[{"date":date,"users":v["Total users"],"sessions":v["Sessions"],"page_views":v["Views"],"engaged_sessions":v["Engaged sessions"],"engagement_rate":v["Engagement rate"]} for date,v in reports["daily"]["observations"]]
 daily.sort(key=lambda x:x["date"])
 channels=[{"channel":label,"users":v["Total users"],"sessions":v["Sessions"],"page_views":v["Views"],"engaged_sessions":v["Engaged sessions"],"engagement_rate":v["Engagement rate"]} for label,v in reports["channels"]["observations"]]
 landing=[{"landing_page":label.split("?",1)[0].split("#",1)[0],"users":v["Total users"],"sessions":v["Sessions"],"page_views":v["Views"],"engaged_sessions":v["Engaged sessions"],"engagement_rate":v["Engagement rate"]} for label,v in reports["landing_pages"]["observations"]]
 devices=[{"device":label,"users":v["Total users"],"sessions":v["Sessions"]} for label,v in reports["devices"]["observations"]]
 countries=[{"country":label,"users":v["Total users"],"sessions":v["Sessions"]} for label,v in reports["countries"]["observations"]]
 return {"schema_version":1,"status":"ready","source":"GA4 Exploration CSV export","property":expected_property,"updated_at":extracted_at or datetime.now(timezone.utc).isoformat(),"date_range":reports["daily"]["date_range"],"metrics":{"total_users":summary["Total users"],"sessions":summary["Sessions"],"page_views":summary["Views"],"engaged_sessions":summary["Engaged sessions"],"engagement_rate":summary["Engagement rate"]},"daily":daily,"channels":channels,"landing_pages":landing,"devices":devices,"countries":countries}

def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--input-dir",type=Path,default=ROOT/"data/ga4"); p.add_argument("--output",type=Path,default=ROOT/"product/src/data/ga4-dashboard.json"); p.add_argument("--expected-property",default="ProductBench"); a=p.parse_args()
 payload=build_snapshot(a.input_dir,a.expected_property); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(payload,indent=2)+"\\n",encoding="utf-8")
 print(json.dumps({"output":str(a.output),"property":payload["property"],"date_range":payload["date_range"],"daily_rows":len(payload["daily"]),"channel_rows":len(payload["channels"])},indent=2)); return 0
if __name__=="__main__": raise SystemExit(main())
