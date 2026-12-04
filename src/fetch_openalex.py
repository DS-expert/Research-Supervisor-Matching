import requests
from utils.config import load_config
import json
import time

config = load_config()

# url = "https://api.openalex.org/works?search=knowledge%20representation&per-page=1"

# response = requests.get(url)

# data = response.json()

# clean_data = []

# for work in data["results"]:
#     work_info = {
#         "id": work["id"],
#         "title": work["title"],
#         "year": work["publication_year"],
#         "authors": []
#     }

#     for authorship in work["authorships"]:
#         author = authorship["author"]
#         institution = []

#         for inst in author.get("institutions", []):
#             institution.append(inst["display_name"])

#         work_info["authors"].append({
#             "name": author["display_name"],
#             "institutions": institution
#         })

#     clean_data.append(work_info)

# with open(config["paths"]["data_file"] , "w", encoding="utf-8") as f:
#     json.dump(clean_data, f, indent=4, ensure_ascii=False)

# print(f"Data saved to {config["paths"]["data_file"]}")
# print(f"Total work saved: {len(clean_data)}")



config = load_config()

BASE_URL = "https://api.openalex.org/works"
QUERY = "knowledge representation OR first-order logic OR knowledge graph"
PER_PAGE = 25          # We only take the first page for now

def fetch_works(query, per_page=25):
    params = {
        "search": query,
        "per-page": per_page,
        "page": 1,
        "mailto": "workmy.chd@gmail.com"   # your real email
    }
    
    headers = {
        "User-Agent": "KRR-Project-Student/1.0 (mailto:workmy.chd@gmail.com)"
    }
    
    print("Sending request to OpenAlex...")
    response = requests.get(BASE_URL, params=params, headers=headers)
    
    # Print status for debugging
    print("Status code:", response.status_code)
    
    if response.status_code != 200:
        print("Error response:", response.text)
        response.raise_for_status()
    
    data = response.json()
    results = data.get("results", [])
    print(f"Fetched {len(results)} works.")
    return results

def clean_work(work):
    authors = []
    for authorship in work.get("authorships", []):
        author = authorship.get("author", {})
        institutions = []
        for inst in authorship.get("institutions", []):
            institutions.append({
                "id": inst.get("id"),
                "name": inst.get("display_name"),
                "country": inst.get("country_code")
            })
        
        authors.append({
            "id": author.get("id"),
            "name": author.get("display_name"),
            "institutions": institutions
        })
    
    concepts = []
    for concept in work.get("concepts", [])[:8]:
        concepts.append({
            "id": concept.get("id"),
            "name": concept.get("display_name"),
            "score": concept.get("score")
        })
    
    return {
        "id": work.get("id"),
        "title": work.get("title"),
        "year": work.get("publication_year"),
        "doi": work.get("doi"),
        "cited_by_count": work.get("cited_by_count"),
        "authors": authors,
        "concepts": concepts,
        "type": work.get("type"),
        "language": work.get("language")
    }

# ---------- Main ----------
print("Fetching data from OpenAlex...")
raw_works = fetch_works(QUERY, PER_PAGE)

clean_data = [clean_work(w) for w in raw_works]

output_path = config["paths"]["data_file"]
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(clean_data, f, indent=2, ensure_ascii=False)

print(f"\nData saved to {output_path}")
print(f"Total works saved: {len(clean_data)}")