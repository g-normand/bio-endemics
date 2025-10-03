# bio endemics

Which bio endemic birds have you seen? 

Inspired by <a href="https://github.com/Zoziologie">Zoziologie</a> web apps :)

# Installation

```
git clone git@github.com:g-normand/bio-endemics.git
cd bio-endemics
npm install

FOR DEV:
npm run dev

FOR PROD:
make deploy
```

To add regions:
```
Add region in regions.json

Change scientific_names.txt
python3 get_ebird_name.py
Then, add species in data/species_list.csv 
npm run processSpecies
```
