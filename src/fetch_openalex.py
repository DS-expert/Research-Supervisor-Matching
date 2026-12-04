import requests

url = "https://api.openalex.org/works?search=knowledge%20representation&per-page=1"

response = requests.get(url)

data = response.json()

clean_data = []

for work in data["results"]:
    work_info = {
        "id": work["id"],
        "title": work["title"],
        "year": work["publication_year"],
        "authors": []
    }

    for authorship in work["authorships"]:
        author = authorship["author"]
        institution = []

        for inst in author.get("institutions", []):
            institution.append(inst["display_name"])

        work_info["authors"].append({
            "name": author["display_name"],
            "institutions": institution
        })

    clean_data.append(work_info)

