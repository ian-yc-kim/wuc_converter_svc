build:
	poetry install

setup:
	echo

unittest:
	poetry run pytest tests

run:
	poetry run streamlit run src/wuc_converter_svc/app.py