import csv
import re
import sys

from pathlib import Path

import requests

BASE_DIR = Path(__file__).parent
API_HEADERS = {'X-eBirdApiToken': (BASE_DIR / '.ebird_key').read_text().strip()}

def get_taxonomy():
    r = requests.get(
        'https://api.ebird.org/v2/ref/taxonomy/ebird?fmt=json',
        headers=API_HEADERS,
        timeout=20,
    )
    r.raise_for_status()
    data = r.json()
    ebird_name = dict()
    ebird_sci = dict()
    for species in data:
        ebird_sci[species['sciName']] = species['speciesCode']
        ebird_name[species['sciName']] = species['comName']

    return ebird_name, ebird_sci


ebird_name, ebird_sci = get_taxonomy()

check_file = "new_species"
species_csv = "data/species_list.csv"
out_file = "new_species.csv"

# Lookup: scientific_name (lowercase) -> first matching row of species_list.csv
lookup = {}
with open(species_csv, newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        sci = (row["scientific_name"] or "").strip().lower()
        lookup.setdefault(sci, row)  # keep the first row if the species appears in several regions

pattern = re.compile(r"^\s*(.*?)\s*\(([^)]+)\)")

results = []
with open(check_file, encoding="utf-8-sig") as f:
    region = f.readline().strip()
    for line in f:
        line = line.strip()
        if not line:
            continue
        m = pattern.match(line)
        if not m:
            print(f"Skipped (unrecognised format): {line}", file=sys.stderr)
            continue
        name, sci = m.group(1).strip(), m.group(2).strip()
        row = lookup.get(sci.lower())
        if row:
            results.append([row["cornell_name"].strip(), row["english_name"].strip(),
                            row["scientific_name"].strip(), row["species_code"].strip(), region])
        elif sci in ebird_sci:
            results.append([ebird_name[sci], ebird_name[sci], sci, ebird_sci[sci], region])
        else:
            results.append([name, name, sci, '??', region])

writer = csv.writer(open(out_file, "w", newline="", encoding="utf-8") if out_file else sys.stdout,
                    lineterminator="\n")
writer.writerows(results)
