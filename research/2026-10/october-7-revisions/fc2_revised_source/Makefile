.PHONY: all test clean
all:
	latexmk -pdf -interaction=nonstopmode -halt-on-error fc2_revised.tex

test:
	python verify_degree6.py
	python verify_identities.py

clean:
	latexmk -c fc2_revised.tex
