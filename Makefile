.PHONY: setup notes-aws notes-system-design notes-concurrency notes-db notes-os notes-behavioral notes-all fetch-blind75 fetch-nc150 all

VENV   := .venv
PYTHON := $(VENV)/bin/python3
PIP    := $(VENV)/bin/pip

setup:
	python3 -m venv $(VENV)
	$(PIP) install -r tools/requirements.txt

notes-aws:
	$(PYTHON) tools/notes_generator.py --section aws

notes-system-design:
	$(PYTHON) tools/notes_generator.py --section system_design

notes-concurrency:
	$(PYTHON) tools/notes_generator.py --section concurrency

notes-db:
	$(PYTHON) tools/notes_generator.py --section database_sql

notes-os:
	$(PYTHON) tools/notes_generator.py --section os_networking

notes-behavioral:
	$(PYTHON) tools/notes_generator.py --section behavioral

notes-all:
	$(PYTHON) tools/notes_generator.py --all

fetch-blind75:
	$(PYTHON) tools/neetcode_fetcher.py --list blind75

fetch-nc150:
	$(PYTHON) tools/neetcode_fetcher.py --list neetcode150

all: notes-all fetch-nc150
