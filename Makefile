.PHONY: install dev test web clean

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

clean:
	rm -rf .venv .pytest_cache __pycache__ src/*.egg-info
