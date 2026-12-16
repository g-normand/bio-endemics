import csv
from collections import defaultdict

FILE = "data/species_list.csv"
COLUMNS = ["cornell_name", "english_name"]  # add "scientific_name" if you want

# names[column][species_code] -> set of distinct values
names = {col: defaultdict(set) for col in COLUMNS}
rows_by_code = defaultdict(list)

with open(FILE, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        row = {k: (v or "").strip() for k, v in row.items()}
        code = row["species_code"]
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

