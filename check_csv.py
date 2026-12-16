import csv
from collections import defaultdict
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
        ebird_name[species['speciesCode']] = species['comName']
        ebird_sci[species['speciesCode']] = species['sciName']

    return ebird_name, ebird_sci


ebird_name, ebird_sci = get_taxonomy()

FILE = "data/species_list.csv"
COLUMNS = ["cornell_name", "english_name"]  # add "scientific_name" if you want

# names[column][species_code] -> set of distinct values
names = {col: defaultdict(set) for col in COLUMNS}
rows_by_code = defaultdict(list)

with open(FILE, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        row = {k: (v or "").strip() for k, v in row.items()}
        code = row["species_code"]
        cornell_name = row["cornell_name"]
        scientific_name = row["scientific_name"]
        if ebird_name[code] != cornell_name:
            print(f'ERROR FOR {code}: should be {ebird_name[code]} but is {cornell_name}')
        if ebird_sci[code] != scientific_name:
            print(f'ERROR FOR {code}: should be {ebird_sci[code]} but is {scientific_name}')
        rows_by_code[code].append(row)
        for col in COLUMNS:
            names[col][code].add(row[col])

bad_codes = set()
for col in COLUMNS:
    bad = sorted(code for code, values in names[col].items() if len(values) > 1)
    bad_codes.update(bad)
    print(f"\n=== Inconsistent {col}: {len(bad)} species_code(s) ===")
    for code in bad:
        print(f"{code}: {sorted(names[col][code])}")
