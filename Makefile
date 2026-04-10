.PHONY: install dev test web api frontend-install frontend-dev frontend-build build-mac clean

install:
	python3 -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -e .
	.venv/bin/python -m spacy download fi_core_news_sm
	.venv/bin/python -m spacy download en_core_web_sm
	@echo "\nDone! Activate with: source .venv/bin/activate"

dev:
	python3 -m venv .venv
	.venv/bin/pip install --upgrade pip
	.venv/bin/pip install -e ".[all]"
	.venv/bin/python -m spacy download fi_core_news_sm
	.venv/bin/python -m spacy download en_core_web_sm
	@echo "\nDone! Activate with: source .venv/bin/activate"

test:
	.venv/bin/python -m pytest tests/ -v

web:
	.venv/bin/anonymize --web

api:
	.venv/bin/anonymize --api

frontend-install:
	cd web && npm install

frontend-dev:
	cd web && npm run dev

frontend-build:
	cd web && npm run build

build-mac:  ## Build standalone macOS app (DMG)
	bash scripts/build_mac.sh

clean:
	rm -rf .venv .pytest_cache __pycache__ src/*.egg-info web/node_modules web/dist .build_venv build/pyinstaller
