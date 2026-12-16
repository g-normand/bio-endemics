import csv
import re
import sys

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
        else:
            results.append([name, name, sci, "??", region])

writer = csv.writer(open(out_file, "w", newline="", encoding="utf-8") if out_file else sys.stdout,
                    lineterminator="\n")
writer.writerows(results)
