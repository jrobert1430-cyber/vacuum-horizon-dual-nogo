.PHONY: all verify-lean verify-py figures paper clean

LEAN ?= $(shell command -v lean 2>/dev/null || echo $(HOME)/.elan/bin/lean)
UV ?= uv
PDFLATEX ?= pdflatex
BIBTEX ?= bibtex

all: verify-lean verify-py figures paper

verify-lean:
	$(LEAN) G2_Dual_NoGo_Theorem.lean

verify-py:
	$(UV) run --with numpy --with scipy --with mpmath python3 verify/shard_a_eotwash_degrav.py
	$(UV) run --with numpy --with scipy --with mpmath python3 verify/shard_b_lvk_vainshtein.py

figures:
	$(UV) run --with matplotlib --with numpy --with scipy python3 paper/make_figures.py

paper: figures
	cd paper && $(PDFLATEX) -interaction=nonstopmode main.tex \
	  && $(BIBTEX) main \
	  && $(PDFLATEX) -interaction=nonstopmode main.tex \
	  && $(PDFLATEX) -interaction=nonstopmode main.tex

clean:
	rm -f paper/*.aux paper/*.log paper/*.bbl paper/*.blg paper/*.out \
	      paper/*.toc paper/*.fls paper/*.fdb_latexmk paper/*.synctex.gz
