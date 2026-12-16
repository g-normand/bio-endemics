TAG_NAME := DEPLOY
TAG_DATE := $(TAG_NAME)_$(shell date -u "+%Y_%m_%d_%H_%M_%S")


deploy:
	npm run build
	scp -r dist/* guiguide@ssh-guiguide.alwaysdata.net:/home/guiguide/www/bio_endemics/
	git tag $(TAG_DATE); git push origin $(TAG_DATE) --no-verify

processSpecies:
	npm run processSpecies

dev:  processSpecies
	npm run dev

check_csv:
	python3 check_csv.py

add_new_species:
	python3 add_new_species.py
