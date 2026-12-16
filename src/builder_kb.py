import json
from utils.config import load_config

config = load_config()

# Load the cleaned data
with open(config["paths"]["data_file"], "r", encoding="utf-8") as f:
    works = json.load(f)

facts = []          # This will store all FOL facts as strings
seen_authors = set()
seen_institutions = set()
seen_concepts = set()

for work in works:
    work_id = work["id"].split("/")[-1]          # short ID
    title = work["title"].replace('"', "'") if work["title"] else "Unknown"
    year = work["year"] if work["year"] else 0

    # Fact: Work
    facts.append(f'Work("{work_id}", "{title}", {year}).')

    # Authors and relations
    for author in work["authors"]:
        if not author["id"]:
            continue
        author_id = author["id"].split("/")[-1]
        author_name = author["name"].replace('"', "'")

        if author_id not in seen_authors:
            facts.append(f'Author("{author_id}", "{author_name}").')
            seen_authors.add(author_id)

        # Relation: authored
        facts.append(f'Authored("{work_id}", "{author_id}").')

        # Institutions
        for inst in author["institutions"]:
            if not inst["id"]:
                continue
            inst_id = inst["id"].split("/")[-1]
            inst_name = inst["name"].replace('"', "'") if inst["name"] else "Unknown"
            country = inst["country"] if inst["country"] else "Unknown"

            if inst_id not in seen_institutions:
                facts.append(f'Institution("{inst_id}", "{inst_name}", "{country}").')
                seen_institutions.add(inst_id)

            # Relation: affiliated
            facts.append(f'Affiliated("{author_id}", "{inst_id}").')

    # Concepts / Topics
    for concept in work["concepts"]:
        concept_name = concept["name"].replace('"', "'")
        score = round(concept["score"], 3) if concept["score"] else 0

        if concept_name not in seen_concepts:
            facts.append(f'Concept("{concept_name}").')
            seen_concepts.add(concept_name)

        facts.append(f'HasConcept("{work_id}", "{concept_name}", {score}).')

# Save the Knowledge Base
kb_path = "data/knowledge_base.pl"     # Prolog-style facts (easy to read)
with open(kb_path, "w", encoding="utf-8") as f:
    f.write("% First-Order Logic Knowledge Base\n")
    f.write("% Generated from OpenAlex data\n\n")
    for fact in facts:
        f.write(fact + "\n")

print(f"Knowledge Base created successfully!")
print(f"Total facts generated: {len(facts)}")
print(f"Unique authors: {len(seen_authors)}")
print(f"Unique institutions: {len(seen_institutions)}")
print(f"Unique concepts: {len(seen_concepts)}")
print(f"Saved to: {kb_path}")