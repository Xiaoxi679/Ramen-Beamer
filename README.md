# RamenBeamer

> 欢迎大家提建议，一起维护该模板！

东华大学（Donghua University，民间爱称“拉面大学”🍜）非官方学术汇报与答辩 LaTeX Beamer 模板（v1.0，基于 [3000ye/dhuBeamer](https://github.com/3000ye/dhuBeamer) 深度重构与重新设计；LaTeX 主题调用名仍为 `\usetheme{dhuBeamer}`）。

![样式总览](docs/style-preview.png)

## 免责声明

本模板为非官方开源项目，仅供学术汇报、开题与毕业答辩等场景参考使用。**作者不对使用本模板排版的演示文稿是否完全符合学校或学院的格式审查要求作任何明示或暗示的保证**，具体版式与视觉规范请以东华大学官方要求及导师/学院意见为准。

`static/` 与 `assets/logos/` 中的校徽、辅助图形及学院标识仅用于东华大学相关学术展示，使用时请遵守学校视觉形象识别（VI）管理规范。

## 模板文件与示例

仓库包含主题样式、演示文稿及可选标识素材：

- **主题核心文件**：根目录 5 个 `beamer*themedhuBeamer.sty` 与 `static/` 下的校徽及矢量底纹（`dhuPattern.pdf`）。
- **基础使用说明与示例**：[`main.tex`](main.tex) / [`main.pdf`](main.pdf)（包含完整功能演示与排版示例）。
- **综合答辩示例**：[`tests/defense_demo.tex`](tests/defense_demo.tex)（以“校园短期能耗预测”模拟案例展示 `minimal` 答辩风格、`varblock`、`\myref`、算法伪代码、代码高亮与多栏/表格排版；数据与指标均为模拟示例）。
- **回归测试与预览图生成**：[`tests/options.tex`](tests/options.tex)、[`tests/make_style_preview.py`](tests/make_style_preview.py)。

## 快速开始

### Overleaf 在线使用

将本仓库打包为 Zip 上传至 Overleaf，在项目设置中将编译器选择为 **XeLaTeX** 即可直接编译。

### 本地编译

```shell
git clone https://github.com/Xiaoxi679/Ramen-Beamer.git
cd Ramen-Beamer
xelatex main.tex && xelatex main.tex   # 编译两遍以生成正确的目录、总页数与页面对齐
```

如需编译综合答辩示例（从仓库根目录执行两遍）：

```shell
xelatex -interaction=nonstopmode -halt-on-error -jobname=defense_demo tests/defense_demo.tex
xelatex -interaction=nonstopmode -halt-on-error -jobname=defense_demo tests/defense_demo.tex
```

### 在个人项目中使用

将根目录 5 个 `beamer*themedhuBeamer.sty` 与 `static/` 目录复制到文稿同级目录（或安装到全局 TeX 目录），导言区三行即可启用：

```latex
\documentclass[12pt, aspectratio=169, fontset=none]{ctexbeamer}
\usetheme{dhuBeamer}   % 默认：[progressbar=foot, numbering=fraction, sectionpage=toc, background=light]
% 4:3 幻灯片请改为 aspectratio=43
```

### 安装到全局 TeX 目录（macOS / Linux）

```shell
sudo mkdir -p /usr/local/texlive/texmf-local/tex/latex/dhuBeamer/
sudo cp beamer*themedhuBeamer.sty /usr/local/texlive/texmf-local/tex/latex/dhuBeamer/
sudo cp -r static/ /usr/local/texlive/texmf-local/tex/latex/dhuBeamer/static/
sudo mktexlsr
```

## 环境与字体说明

- **TeX 发行版与编译器**：建议使用 TeX Live 2023 及以上版本或最新 MiKTeX，并统一使用 **XeLaTeX** 编译（`ctexbeamer` 配合 `fontset=none` 由主题接管字体配置）。
- **跨平台字体回退**：参考《东华大学视觉形象识别规范》与各平台常见字体，主题内建自动回退链，无需在 Overleaf 手动上传字体即可编译：
  - **展示衬线（`\dhuSerif`）**：`思源宋体 CN Heavy` → `思源宋体 CN` → `Source Han Serif CN/SC` → `Noto Serif CJK SC` → `Songti SC` → `SimSun` → `FandolSong`；英文匹配 `Century` → `Century Schoolbook` → `TeX Gyre Schola` → `Times New Roman`。
  - **正文无衬线**：`思源黑体 CN` → `思源黑体` → `Source Han Sans CN/SC` → `Noto Sans CJK SC` → `Microsoft YaHei` → `SimHei` → `Heiti SC` → `FandolHei`；英文匹配 `Myriad Pro` → `Arial` → `TeX Gyre Heros`。
  - **等宽代码（`dhucode`）**：`CodeNewRoman Nerd Font Mono` → `CodeNewRoman Nerd Font` → `Consolas` → `TeX Gyre Cursor`。
- 若需在特定文稿中覆盖默认字体，可在 `\usetheme{dhuBeamer}` 之后自行调用 `\setCJKsansfont{...}`、`\setsansfont{...}` 或 `\setmonofont{...}`。

## 常见错误及解决方法

1. **编译报错或中文不显示**：请确认 `.tex` 文件保存为 **UTF-8** 编码，且编译器设置为 **XeLaTeX**（不要使用 pdfLaTeX）。
2. **目录、总页数或页眉徽标位置异常**：请务必完整编译**两遍** `xelatex`；若曾切换编译选项或目录，建议清理 `.aux`、`.toc`、`.nav`、`.snm` 等辅助文件后重新编译。
3. **编译 `tests/defense_demo.tex` 提示缺包**：该综合示例额外使用了 `diagbox`（依赖 `pict2e`）、`algorithms`、`algorithmicx` 与 `subfig` 宏包，请在 TeX Live / MiKTeX 中补齐对应宏包；仅使用主题本身（如 `main.tex`）不需要这些宏包。
4. **代码帧报错**：在包含 `lstlisting`（`style=dhucode`）的页面，请为 `frame` 添加 `[fragile]` 选项。

## 主题选项与自定义

### key=value 选项系统

支持在 `\usetheme[...]{dhuBeamer}` 中配置，也可在正文通过 `\dhuset{...}` 运行时切换（置于花括号组内可局部生效）：

```latex
\usetheme[progressbar=foot, numbering=fraction, sectionpage=toc, background=light]{dhuBeamer}
\dhuset{background=dark}
```

| 选项 | 取值 | 说明 |
| --- | --- | --- |
| `progressbar` | `foot`（默认）/ `frametitle` / `none` | 进度条位置：页脚 / 标题条下沿 / 关闭 |
| `numbering` | `fraction`（默认）/ `counter` / `none` | 页码格式：`n/N` / 仅当前页 / 无 |
| `sectionpage` | `toc`（默认）/ `panel` / `split` / `simple` / `none` | 章节目录页样式：红纹样 + 节序号 / 红面板 / 白底分栏 / 极简大标题页 / 不插入 |
| `titlestyle` | `bar`（默认）/ `minimal` | 标题样式：通栏锦缎红条（汇报风）/ 白底粗竖条 + 右上校徽校名（答辩风） |
| `alignment` | `top`（默认）/ `center` | 帧内容垂直对齐：顶端对齐 / beamer 默认居中 |
| `background` | `light`（默认）/ `dark` | 明暗双模式（暗色模式自动切换风帆黄强调色） |
| `covered` | `invisible`（默认）/ `transparent` / `dynamic` | 分步显示（overlay）时未出现内容的呈现方式 |
| `noprogress` | — | 兼容别名，等价于 `progressbar=none` |

### 常用扩展与微调

- **全屏强调页**：`\begin{frame}[standout] ... \end{frame}` 提供红纹样满铺、不计页码的关键结论/致谢页；`\makebottom{感谢聆听}` 即基于此实现。
- **答辩辅助命令**：`\begin{varblock}<2->[0.75\textwidth]{研究目标}` 使用圆角块（省略宽度时默认为 `0.9\linewidth`）；`\myref{参考文献}` 可配合 `\vfill` 置于页底，随明暗模式自动配色。
- **颜色体系**：`beamercolorthemedhuBeamer.sty` 定义了东华大学标识色 `dhuDemaskRed`（锦缎红）、`dhuDawnRed`（晨曦红）、`dhuSailYellow`（风帆黄）、`dhuBaseLime`（基石灰）。
- **页脚与校训**：`\footlinecolor{}` 隐藏页脚（任意非空值恢复显示）；`\footlinepayoff{...}` 自定义页脚文字（如 `\footlinepayoff{崇德博学 \enspace$\cdot$\enspace 励志尚实}`）。
- **表格线与列表间距**：表格默认使用随明暗模式派生的中性灰细线 `\arrayrulecolor{dhuRule}`（恢复黑线可设 `\arrayrulecolor{black}`）；列表按层级保留分组间距（`\dhubeamer@itemsep@i` / `\dhubeamer@itemsep@ii`），块内边距为 `\dhubeamer@blockpad`。
- **代码高亮**：`\begin{lstlisting}[language=c++, style=dhucode]`（所在帧需加 `[fragile]`）。

### 可选标识素材（`assets/logos/`）

主题运行仅依赖 `static/` 目录下的文件；`assets/logos/` 为文稿插图可选素材，编译主题本身不强制加载：

| `assets/logos/` 文件名 | 说明 |
| --- | --- |
| `dhu-badge-pure.png` | 纯校徽 |
| `dhu-logo-red.png` | 透明底学校 LOGO（红色） |
| `dhu-logo-white.png` | 透明底学校 LOGO（白色） |
| `dhu-sem-badge.png` | 旭日经济与管理学院纯院徽 |
| `dhu-sem-no-dhu.png` | 旭日经济与管理学院 Logo（无 DHU 字样） |
| `dhu-sem-light.png` | 旭日经济与管理学院白色底 Logo |
| `dhu-sem-red.png` | 旭日经济与管理学院红色底 Logo |
| `dhu-ist-logo.png` | 信息与智能科学学院 Logo |
| `dhu-ist-badge.png` | 信息与智能科学学院纯徽标 |

### 兼容旧版（原 `resume/` 结构）

| 原版写法 | 本模板（v1.0） |
| --- | --- |
| `\documentclass[12pt]{beamer}` + `\usepackage{resume/dhuBeamer}` | `\documentclass[12pt, aspectratio=169, fontset=none]{ctexbeamer}` + `\usetheme{dhuBeamer}` |
| 主题文件在 `resume/` 目录 | 主题文件在仓库根目录（5 个 `beamer*themedhuBeamer.sty`） |
| `\setBackground{}` 白底水印 | 纯白底（移除水印）；`\setBackground{red}` 为官方红纹样 |
| `\makebottom{...}` | 不变；留空 `{}` 时正确显示默认文案 |
| 页脚红色填充条 | 极简灰字 + 页码 + 进度条；`\footlinecolor{}` 隐藏页脚 |
| 主题自动加载 `subfigure` | 已移除（过时），需要子图请自行加载 `subcaption` 或 `subfig` |

## 修改记录

- **v1.0（2026-12）**：基于 `3000ye/dhuBeamer` 完成全面架构重构与视觉升级：
  - **标准 Beamer 主题架构**：拆分为根目录 5 个 `beamer*themedhuBeamer.sty` 文件与 `static/` 资源目录，支持 `16:9` / `4:3`、`pgfkeys`/`pgfopts` 选项系统及 `\dhuset{...}` 运行时切换。
  - **视觉与排版规范化**：采用东华大学官方红纹样底图、紧裁白徽、自适应高度通栏红条（`bar`）与极简学术答辩风（`minimal`）；统一页头栅格、标题首行基线、顶端对齐（`alignment=top`）、列表分组间距、弱化文字对比度与表格线配色。
  - **多模式与扩展能力**：支持 `background=dark` 深色模式（风帆黄强调色）、`[standout]` 全屏强调页、`toc` / `panel` / `split` 三种目录页样式（黄金比分栏与防溢出自动降级）、`covered` 分步显示与 `dhucode` 代码高亮。
  - **答辩辅助与规范字体**：内置 `varblock` / `\myref` 答辩辅助宏，提供 `tests/defense_demo.tex` 综合答辩示例与 `assets/logos/` 标识素材；按东华大学 VI 规范完善中英文及 `CodeNewRoman Nerd Font Mono` 等宽字体跨平台回退链。
  - 更细粒度的演进记录与主题横向对比可参阅 [`NEWS.md`](NEWS.md) 与 [`docs/comparison-report.md`](docs/comparison-report.md)。

## 参考与致谢

- [3000ye/dhuBeamer：东华大学学术汇报 PPT 模板](https://github.com/3000ye/dhuBeamer)
- [lixinthesis | MathICU](https://mathicu.github.io/lixinthesis/)
- [SJTUBeamer](https://github.com/sjtug/SJTUBeamer)
- [PKU-Beamer-Template](https://www.overleaf.com/latex/templates/bei-da-zhong-wen-mo-ban-pku-beamer-template/kfxpbtzrqhrn)
- [metropolis](https://github.com/matze/mtheme)

## TODO List

- [x] Title Page、Frame title/subtitle、官方红纹样背景、Footline、Block 与 `dhucode`
- [x] `key=value` 选项系统、`[standout]` 帧与 `background=dark` 深色模式
- [x] 统一页头栅格、`toc` / `panel` / `split` 目录页、`covered` 分步显示与综合答辩示例
- [ ] 备份页（appendix）页码重置（可配合 `appendixnumberbeamer` 使用）
- [ ] 提交 CTAN / 收录 `ultimate-beamer-theme-list`
