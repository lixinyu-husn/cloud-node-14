import os, json, urllib.request, ssl, datetime, concurrent.futures
OUT = os.environ["CLOUD_RESULT_DIR"]
CTX = ssl._create_unverified_context()
UA = {"User-Agent": "OmniVirtualIntel/1.0 (cloud fleet)"}
def getj(u, t=18):
    req = urllib.request.Request(u, headers=UA)
    with urllib.request.urlopen(req, timeout=t, context=CTX) as r:
        return json.loads(r.read(4*1024*1024).decode("utf-8", "replace"))
def gett(u, t=18):
    req = urllib.request.Request(u, headers=UA)
    with urllib.request.urlopen(req, timeout=t, context=CTX) as r:
        return r.read(4*1024*1024).decode("utf-8", "replace")

cities = ["Beijing", "Shanghai", "Guangzhou", "Tokyo", "New York", "London"]
out = {"platform": "OpenStreetMap Nominatim", "items": []}
for c in cities:
    try:
        rows = getj("https://nominatim.openstreetmap.org/search?q=" + urllib.parse.quote(c) + "&format=json&limit=3", 15)
        out["items"].extend([{"query": c, "display_name": x.get("display_name"), "lat": x.get("lat"), "lon": x.get("lon")} for x in rows])
    except Exception as e:
        out["items"].append({"query": c, "error": str(e)[:150]})
import urllib.parse
open(os.path.join(OUT, "_result.json"), "w", encoding="utf-8").write(json.dumps(out, ensure_ascii=False, indent=2))
print("osm", len(out["items"]))
