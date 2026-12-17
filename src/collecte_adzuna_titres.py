import os, json, time, requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
URL = "https://api.adzuna.com/v1/api/jobs/fr/search/1"
dossier = "data/bronze/" + datetime.now().strftime("%Y-%m-%d")
os.makedirs(dossier, exist_ok=True)

for mot, nom in (("CDD", "cdd"), ("interim", "interim")):
    p = {"app_id": os.getenv("ADZUNA_APP_ID"), "app_key": os.getenv("ADZUNA_APP_KEY"),
         "results_per_page": 50, "title_only": mot, "content-type": "application/json"}
    for essai in range(3):
        r = requests.get(URL, params=p, timeout=30)
        if r.status_code == 200:
            d = r.json()
            with open(f"{dossier}/adzuna_page_{nom}1.json", "w", encoding="utf-8") as f:
                json.dump(d, f, ensure_ascii=False)
            print(mot, len(d.get("results", [])), "offres")
            break
        print(mot, "HTTP", r.status_code, "- nouvel essai")
        time.sleep(15)
