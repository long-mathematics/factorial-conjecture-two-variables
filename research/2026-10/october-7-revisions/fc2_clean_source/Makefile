.PHONY: all test clean
all:
	latexmk -pdf -interaction=nonstopmode -halt-on-error factorial_conjecture_two_variables.tex

test:
	python verify_degree6.py
	python verify_identities.py

clean:
	latexmk -c factorial_conjecture_two_variables.tex
