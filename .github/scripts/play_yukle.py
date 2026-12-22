"""İmzalı AAB'yi Play kapalı test (alpha) kanalına yükler. Üretime yüklemez.
Notlar: magaza/surum-notu-<sürüm>.json ({"tr-TR": "...", ...}). Dosya adı: LiD-Kocu-<sürüm>-<kod>.aab
"""
import json, os, re, sys
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

PAKET, KANAL = "com.lidkocu.app", "alpha"
aab = sys.argv[1]
surum, kod = re.search(r"LiD-Kocu-([\d.]+)-(\d+)\.aab$", aab).groups()
notlar = json.load(open(f"magaza/surum-notu-{surum}.json", encoding="utf-8"))
assert all(len(v) <= 500 for v in notlar.values()), "Sürüm notu 500 karakteri aşıyor"

kimlik = service_account.Credentials.from_service_account_info(
    json.loads(os.environ["PLAY_SERVICE_ACCOUNT_JSON"]),
    scopes=["https://www.googleapis.com/auth/androidpublisher"])
e = build("androidpublisher", "v3", credentials=kimlik, cache_discovery=False).edits()
no = e.insert(packageName=PAKET, body={}).execute()["id"]
kanallar = e.tracks().list(packageName=PAKET, editId=no).execute().get("tracks", [])
for k in kanallar:
    print("Kanal", k["track"], [(r.get("name"), r.get("status"), r.get("versionCodes")) for r in k.get("releases", [])])
if KANAL not in [k["track"] for k in kanallar]:
    sys.exit("alpha kanalı bulunamadı; yükleme yapılmadı")
b = e.bundles().upload(packageName=PAKET, editId=no,
                       media_body=MediaFileUpload(aab, mimetype="application/octet-stream", resumable=True)).execute()
if str(b["versionCode"]) != kod:
    sys.exit(f"Sürüm kodu uyuşmuyor: {b['versionCode']} / {kod}; yayınlanmadı")
e.tracks().update(packageName=PAKET, editId=no, track=KANAL, body={"track": KANAL, "releases": [{
    "name": f"{surum} ({kod})", "versionCodes": [kod], "status": "completed",
    "releaseNotes": [{"language": d, "text": t} for d, t in notlar.items()]}]}).execute()
e.commit(packageName=PAKET, editId=no).execute()
print(f"YÜKLENDİ: {surum} ({kod}) -> {KANAL}")
