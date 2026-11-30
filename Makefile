.PHONY: install test unittest pytest coverage integration html clean

install:
	poetry install

test: unittest pytest coverage integration

unittest:
	cd lab07_1_unittest && poetry run python -m unittest -v

pytest:
	cd lab07_2_pytest && poetry run pytest -v

coverage:
	cd lab07_3_coverage && poetry run pytest --cov=app --cov-branch --cov-report=term-missing -v

integration:
	cd lab07_4_integration && poetry run pytest -m integration -v

html:
	cd lab07_3_coverage && poetry run coverage html

clean:
	rm -rf .pytest_cache htmlcov .coverage */.pytest_cache */htmlcov */.coverage
