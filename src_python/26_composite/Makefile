PY = python3

.PHONY: compile run test clean

compile:
	$(PY) -m py_compile *.py

run: compile
	$(PY) composite.py

test: compile
	$(PY) -m unittest -v

clean:
	rm -rf __pycache__
