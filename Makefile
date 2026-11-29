.PHONY: preflight verify test check
PYTHON ?= python3

preflight:
	$(PYTHON) -B scripts/preflight.py

verify:
	$(PYTHON) -B scripts/package.py verify

test:
	PYTHONDONTWRITEBYTECODE=1 $(PYTHON) -m unittest discover -s tests -v

check: preflight
	$(MAKE) verify
	$(MAKE) test
	git diff --check
