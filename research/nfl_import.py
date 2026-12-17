"""Import completed NFL games; use next UTC day plus 12h as conservative availability proxy."""
import csv, datetime as dt, json, sys
from zoneinfo import ZoneInfo
def convert(rows, cutoff):
    seen=set()
    result=[]
    for row in rows:
        if row.get("game_type") not in {"REG","WC","DIV","CON","SB"}: continue
        if not row.get("home_score") or not row.get("away_score"): continue
        start=dt.datetime.fromisoformat(row["gameday"]+"T"+row["gametime"]).replace(tzinfo=ZoneInfo("America/New_York")).astimezone(dt.timezone.utc)
        available=start+dt.timedelta(hours=36)
        if available>cutoff: continue
        ident=row["game_id"]
        if ident in seen: raise ValueError("duplicate "+ident)
        seen.add(ident)
        h,a=int(row["home_score"]),int(row["away_score"])
        if min(h,a)<0: raise ValueError("negative score")
        result.append(dict(id=ident,home=row["home_team"],away=row["away_team"],start=start.isoformat(),finalAt=available.isoformat(),result=1 if h>a else 0 if h<a else .5))
    return sorted(result,key=lambda x:x["start"])
if __name__=="__main__":
    with open(sys.argv[1],encoding="utf-8-sig",newline="") as f:
        rows=convert(csv.DictReader(f),dt.datetime.now(dt.timezone.utc))
    if not rows: raise ValueError("No completed games")
    print(json.dumps(rows))
