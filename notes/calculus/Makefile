MAIN     = main
LATEX    = xelatex
OUT_DIR  = dist
LATEX_FLAGS = -interaction=nonstopmode -halt-on-error -output-directory=$(OUT_DIR)

.PHONY: all build watch clean clean-all open

all: build

build:
	@mkdir -p $(OUT_DIR)
	$(LATEX) $(LATEX_FLAGS) $(MAIN).tex
	$(LATEX) $(LATEX_FLAGS) $(MAIN).tex   # 第二遍生成目录

clean:
	rm -f $(OUT_DIR)/*.log $(OUT_DIR)/*.aux $(OUT_DIR)/*.toc \
	      $(OUT_DIR)/*.out $(OUT_DIR)/*.lof $(OUT_DIR)/*.lot \
	      $(OUT_DIR)/*.bbl $(OUT_DIR)/*.blg

clean-all:
	rm -rf $(OUT_DIR)
