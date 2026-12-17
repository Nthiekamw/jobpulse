import os, json, requests
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()
URL = "https://api.adzuna.com/v1/api/jobs/fr/search/{}"
dossier = "data/bronze/" + datetime.now().strftime("%Y-%m-%d")
os.makedirs(dossier, exist_ok=True)

for filtre, pages in (("permanent", 3), ("contract", 2)):
    for page in range(1, pages + 1):
        p = {"app_id": os.getenv("ADZUNA_APP_ID"), "app_key": os.getenv("ADZUNA_APP_KEY"),
             "results_per_page": 50, "category": "it-jobs",
             "content-type": "application/json", filtre: 1}
        r = requests.get(URL.format(page), params=p, timeout=30)
        if r.status_code != 200:
            print(filtre, page, "arret : HTTP", r.status_code)
            break
        d = r.json()
        if not d.get("results"):
            break
        with open(f"{dossier}/adzuna_page_{filtre}{page}.json", "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False)
        print(filtre, page, len(d["results"]), "offres")
