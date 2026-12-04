# dhuBeamer 构建脚本
#   make build   编译演示文档 main.pdf（两遍，定位 remember picture / 目录 / 总页数）
#   make test    编译选项回归测试 tests/options.tex
#   make clean   清理编译产物
#   make ctan    打包 CTAN 投递包 beamertheme-dhuBeamer.zip
#   make preview 重新生成样式总览图 docs/style-preview.png（需要 pdftoppm 与 Pillow）
# 依赖：xelatex（TeX Live / MiKTeX 均可）

MAIN  = main
TEST  = tests/options
XELATEX = xelatex -interaction=nonstopmode -halt-on-error

.PHONY: build test clean ctan preview

build:
	$(XELATEX) $(MAIN).tex
	$(XELATEX) $(MAIN).tex

test:
	$(XELATEX) $(TEST).tex
	$(XELATEX) $(TEST).tex

# 与 build/test 的输出位置保持一致（tests/ 的产物落在仓库根目录）
AUX = *.aux *.log *.nav *.out *.snm *.toc *.vrb *.synctex.gz *.fdb_latexmk *.fls

# 注意：不清 .render/（存放验收截图与对比图）
clean:
	rm -f $(AUX) $(MAIN).pdf options.pdf tests/*.pdf
	rm -rf ctan beamertheme-dhuBeamer.zip

# 样式总览图：从已编译的 main.pdf / options.pdf 中取代表页拼图（先 make build test）
preview:
	python tests/make_style_preview.py

# CTAN 投递包：tex/ 为运行时文件，doc/ 为文档与演示（CTAN 布局约定）
ctan: build
	rm -rf ctan beamertheme-dhuBeamer.zip
	mkdir -p ctan/beamertheme-dhuBeamer/tex/static \
	         ctan/beamertheme-dhuBeamer/doc/assets
	cp *.sty ctan/beamertheme-dhuBeamer/tex/
	cp static/* ctan/beamertheme-dhuBeamer/tex/static/
	cp README.md NEWS.md ctan/beamertheme-dhuBeamer/
	cp $(MAIN).tex $(MAIN).pdf ctan/beamertheme-dhuBeamer/doc/
	cp assets/*.png assets/*.jpg ctan/beamertheme-dhuBeamer/doc/assets/
	cd ctan && zip -r ../beamertheme-dhuBeamer.zip beamertheme-dhuBeamer
	@echo "CTAN 包已生成：beamertheme-dhuBeamer.zip"
