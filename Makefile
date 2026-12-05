PYTHON = .venv/bin/python

.PHONY: setup test run clean

setup:
	python3 -m venv .venv
	$(PYTHON) -m pip install -r requirements.txt

test:
	PYTHONPATH=src $(PYTHON) -m unittest discover -s tests -v

clean:
	find src tests -name __pycache__ -type d -exec rm -rf {} +
