# dhuBeamer 对标学习报告

> 调研日期：2026-11-09
> 对标对象：novabeamer-theme（CTAN）、metropolis/mtheme、Madrid（内置）、BeamerStyleSlides + beamer-theme-matrix、SJTUBeamer、THU/PKU/USTC/SCU 等高校模板、Focus/Auriga/Argüelles/SimplePlus/owl 等高星主题
> 本地参考源码：`refer/SJTUBeamer`、`refer/NovaBeamer-Theme`（第三方源码仅本地留存，不入库）
>
> **落地情况（v2.1，2026-11-09）**：P0 全部完成；P1 完成（pgfkeys 选项系统、
> frametitle 动态高度、`[standout]` 帧、`noframenumbering`、`c` 键修正、表格等宽数字）；
> P2 完成 NEWS / CI / Makefile（含 CTAN 打包目标），CTAN 提交待办。
> 回归测试见 `tests/options.tex`；实现中发现并修复的三个 beamer 深坑
> （帧选项分组泄漏 / normal text 运行时激活 / 暗色画布绘制点）已记录在各 .sty 注释中。

---

## 0. 两处认知澄清（调研中发现的事实更正）

1. **BeamerStyleSlides 不在 beamer-theme-matrix 上**。hartwork.org/beamer-theme-matrix 收录的是 beamer **内置** 27 个演示主题 × 15 个颜色主题 = 405 张截图，不含任何第三方主题；活跃维护的现代版是 [mpetroff/beamer-theme-matrix](https://github.com/mpetroff/beamer-theme-matrix)。而 [wzpan/BeamerStyleSlides](https://github.com/wzpan/BeamerStyleSlides) 是反方向的项目：把 beamer 内置主题**复刻成 PowerPoint/Keynote 母版**，供不用 LaTeX 的人获得 beamer 观感。两者是不同物种。
2. **novabeamer-theme 是单文件小主题**（作者 Riccardo Martelli，v1.1，138 行一个 .sty，红白学院风），没有 color/font/inner/outer 拆分、没有任何选项。它的价值在于当"极简红白风"的对照组，以及**反面教材**：只改了 `title` 的颜色没改 `structure`/`section in toc`，导致目录页仍是 beamer 默认深蓝，与红色主题冲突。

---

## 1. 对标对象事实速览

| 主题 | Star | 形态 | 选项系统 | 颜色系统 | 亮点 | 短板 |
|---|---|---|---|---|---|---|
| **metropolis** (matze/mtheme) | 6920★ | 五件套 + dtx | pgfkeys `\metroset{}` | 语义锚点 `use=`/`parent=` 全派生 | 事实标准；standout 帧；Fira 三级回退；`\ratio` 定点进度条 | 2022 后停更；无中文考虑 |
| **Madrid**（内置） | — | whale+orchid+rounded+infolines 组合 | `secheader` 等 | 四级明度调色板 | 三格信息页脚（作者/标题/日期+帧号）自足；三色 block 语义明确 | 2000s 审美；默认无 headline 章节定位弱 |
| **novabeamer** | 小 | 单文件 | 无 | 2 色硬编码 | 全宽圆角 TikZ 标题条写法；页脚"细线+四元素 `\hfill`"布局 | 颜色链不完整；零选项；文档与实现漂移 |
| **SJTUBeamer** | 834★ | 五件套 + dtx + l3build | 单词式选项（red/blue、light/dark、封面 4 式、logo 位置） | 校色 red/blue + 亮度 | 中文高校工程化天花板：3 份 PDF 文档、3 个 Actions workflow、contrib 插件生态 | 未上 CTAN；选项非 key=value |
| **SCU-Beamer** | 203★ | 五件套 | key=value 十余项（颜色/块/代码/语言/字体/文献/背景） | ColorDisplay 钩子 | 高校模板中选项化最高；manual.pdf；Gitee 镜像 | 未上 CTAN；无 CI |
| **thubeamer** (YangLaTeX) | 106★ | dtx | 少 | — | 清华系**唯一上 CTAN/TeX Live** 的模板 | 2023 后停更 |
| **THU** (tuna) | 470★ | 单文件 | 无 | 紫色写死 | tuna 背书 + Overleaf；一大片高校模板的祖先 | 2020 停更；无文档 |
| **PKU** (inFaaa) | 203★ | 单文件 | 无 | — | 教程 PDF；**附 4 个 AI 助手技能目录**（表格/公式/BibTeX/插图） | 无拆分无选项 |
| **ustcbeamer** | 359★ | sty + TikZ 背景 | 三色选项 | **一行 `\definecolor{themecolor}` 整体换肤** | 最简洁的换色钩子设计 | 停更；无手册 |
| **Focus** | 545★ | — | `numbering` 三态 | 仅 `main`+`background` 两锚点色，两行换肤即亮暗切换 | 极简聚焦；demo 逐页截图 | — |
| **Argüelles** | 288★ | 五件套 | 词选项 | 自研 opencolor 宏包（Open Color 调色板） | README 即架构文档；2026 仍活跃迭代 | — |
| **Auriga** | 407★ | slides/ 每页一文件 | 无 | — | make 同时产出讲稿 PDF + 备注 PDF；Actions CI | 克隆即用型，无可配置性 |
| **owl**（颜色主题） | 298★ | 独立 colortheme | — | 高对比暗色 | 可与 metropolis 组合的暗色搭档 | — |
| **ultimate-beamer-theme-list** | 1826★ | 索引 | — | — | 社区主题目录 + CI 死链检查 | — |

---

## 2. dhuBeamer v2 对标矩阵

| 维度 | dhuBeamer v2 | 对标最佳实践 | 差距 |
|---|---|---|---|
| 五件套拆分 | ✅ theme/color/font/inner/outer | metropolis/SJTU/SCU/Argüelles | **已达标**，优于 novabeamer/THU/PKU |
| 选项系统 | ⚠️ 仅 `noprogress` 一个布尔 | metropolis pgfkeys / SCU 十余项 key=value | **最大差距之一** |
| 颜色系统 | ⚠️ 5 个命名色，但 `setbeamercolor` 硬引用 | metropolis 语义锚点全派生；ustc 一行换肤钩子 | **最大差距之一** + 颜色链不完整（见 §4.1） |
| 字体回退 | ✅ CJK 四级回退链（SimHei→Heiti SC→Noto→Fandol）+ 西文 Arial→Heros | metropolis Fira 三级回退 | **已达标**，中文处理超过所有通用主题 |
| 视觉资产 | ✅ 官方红纹样 VI 满铺（独家） | — | 无对手，差异化优势 |
| 进度条 | ⚠️ 固定页脚挂载，仅开/关 | metropolis 5 挂载点（head/foot/frametitle/frame/counter） | 需选项化 |
| 亮暗模式 | ❌ | metropolis/SJTU `dark`、Focus 双色锚点 | 可低成本补（配合颜色派生） |
| standout 帧 | ⚠️ 有 `\makebottom` 命令但非 frame 选项 | metropolis `[standout]` frame 选项 | 可升级 |
| 文档 | ⚠️ README + main.pdf demo | SJTU 三份 PDF；metropolis dtx 手册 | 需补手册 |
| CI/工程化 | ❌ | SJTU 3×Actions；Auriga CI；metropolis Makefile+Docker | 需补 |
| 分发 | ⚠️ GitHub + Overleaf | CTAN（同类高校仅 thubeamer 上榜） | **差异化机会** |

---

## 3. 我们已经做对的（保持信心）

1. **架构**：五件套拆分与 SJTU/SCU/metropolis 同级，注释清晰，`@` 内部宏有命名规范（`\@dhuprogressbar`、`\@footlinepayoff`）。
2. **中文字体链**：`beamerfontthemedhuBeamer.sty` 的 `IfFontExistsTF` 四级回退 + `\dhuSerif` 展示衬线（中西文同步切换），是同类模板中最完善的做法之一（PKU/THU/novabeamer 均无此考虑，metropolis 完全无中文）。
3. **视觉方向**：v2 的"内容页纯白 + 红竖条点缀、标题页/章节页纹样满铺"与 metropolis "minimize noise, maximize content" 哲学同向；相比 Madrid 三格色带页脚、novabeamer 全宽红条的"重装饰"，我们的一行灰页脚更现代。
4. **官方 VI 纹样**是所有对标对象都没有的独家资产。
5. **进度条在红底页自动换风帆黄**（`beamerinnerthemedhuBeamer.sty:29-34`）这种细节意识是对的。

---

## 4. 差距与具体问题（按优先级）

### P0-1 颜色链不完整 —— 正是 novabeamer 的反面教训

`beamercolorthemedhuBeamer.sty` 未设置：

- `example text`、`block title example`、`block body example` → **exampleblock 掉回 beamer 默认绿色标题条**，与锦缎红主题冲突（main.tex 中未演示 exampleblock，所以尚未暴露）；
- `structure` → description 列表标签、theorem 题头等仍为 beamer 默认深蓝；
- `block title alerted` / `block body alerted` 未显式设置（碰巧因 `alerted text` 已设而基本可用，但属未设计状态）。

**修法**（metropolis 式派生，一处改全局）：

```latex
\setbeamercolor{structure}{fg=dhuDemaskRed}
\setbeamercolor{example text}{fg=dhuSailYellow!80!black}
\setbeamercolor{block title alerted}{use=alerted text, fg=white, bg=alerted text.fg}
\setbeamercolor{block title example}{use=example text, fg=dhuBaseLime, bg=example text.fg!25!white}
```

进一步可把全主题颜色改为 `use=`/`parent=` 派生自 `normal text`/`alerted text` 锚点，则亮暗模式只需覆盖锚点（metropolis 的 highcontrast 变体全文仅 20 行）。

### P0-2 静态资源路径三种写法混用，TDS 安装未经验证

- 父主题 `\graphicspath{{static/}}`（beamerthemedhuBeamer.sty:20）；
- inner/outer 主题写死前缀：`static/dhuBadgeWhite.png`、`static/dhuLogoNameWhite.png`（inner:44、outer:30/72/87）；
- 纹样却用裸文件名：`dhuPattern.pdf`（父主题:58）。

仓库内三种都能编译；但头注释宣称"可直接安装到 TDS"，届时图片解析路径没有设计保证。**修法**：统一为裸文件名 + graphicspath，TDS 布局把 `static/` 装到主题目录旁；或定义 `\dhu@staticdir` 单一变量。

### P0-3 模块间隐式耦合

inner 主题的 `\AtBeginSection` 里 `\renewcommand{\@dhuprogressbar}{...}`（inner:29）引用了 **outer** 主题的私有宏，且 `\setBackground` 在父主题中**晚于** `\useinnertheme` 才定义——靠 LaTeX 宏延迟展开才不炸。单独使用 `\useinnertheme{dhuBeamer}` 换其他 outer 会直接坏。**修法**：把 `\@dhuprogressbar` 的定义提到父主题，或 inner 里 `\providecommand` 兜底。

### P1-1 选项系统：从 1 个布尔到 pgfkeys

对齐 metropolis 的 `pgfopts` 模式（每个子主题一个命名空间 + `.search also` 串联 + 运行时 `\dhuset{}`）：

```latex
\usetheme[progressbar=foot, numbering=fraction, sectionpage=toc]{dhuBeamer}
% 运行时（可分组局部生效）：
{\dhuset{color=dark} ...}
```

建议首批选项（对标 metropolis/SJTU/SCU 高频项）：

| 选项 | 取值 | 对标 |
|---|---|---|
| `progressbar` | none/foot/frametitle | metropolis 5 挂载点 |
| `numbering` | none/counter/fraction | metropolis |
| `sectionpage` | toc/none/simple | 现在强制插目录页，无法关闭 |
| `color` | red/dark | SJTU red/blue + light/dark |
| `footline` | info/minimal/none | Madrid infolines vs 现极简 |

保留 `noprogress` 作为向后兼容别名（metropolis 的 6 个旧选项别名写法可抄）。

### P1-2 frametitle 固定高度条对多行标题不鲁棒

outer 主题的 TikZ 通栏红条固定 0.95cm（outer:83-84），标题换行即溢出（novabeamer 同病）。metropolis 用 `beamercolorbox` + 双 strut（`\rule{0pt}{padding+\totalheightof{X}}` + `\nointerlineskip`）自动适配多行标题且基线稳定——中文章节名普遍较长，**建议改 colorbox 方案或动态测高**。顺带补 `frametitle continuation`（续页 i/ii/iii）模板。

### P1-3 标题页/结尾页计入帧号

`\maketitle`/`\makebottom` 的 frame 用 `[plain]` 但没有 `noframenumbering`（outer:38、54），页码 n/N 把封面和致谢页都算进去。metropolis 两者均不计。设计见仁见智，但应做成选项（对齐 `numbering` 选项一起处理）。

### P1-4 metropolis 源码中可直接抄的技巧清单

源码在 `_research_metropolis.dir/`，重点文件 `beamerouterthememetropolis.dtx`、`beamercolorthememetropolis.dtx`：

1. **进度条首编译保护**：`\def\inserttotalframenumber{100}` 防止无 .aux 时除 1 导致长度超限（我们在 tikz 内用 pgfmath 浮点运算，无此崩溃风险，但若改为长度运算需加）。
2. **`\ratio` 定点比例**：`\paperwidth * \ratio{\insertframenumber pt}{\inserttotalframenumber pt}`（calc 包）。
3. **standout 帧**：`\define@key{beamerframe}{standout}` + `\begingroup` 隔离 + `\pretocmd{\beamer@reseteecodes}{...\endgroup}` 恢复——可把 `\makebottom` 升级为 `\begin{frame}[standout]`。
4. **appendix 自动处理**：`\apptocmd{\appendix}{numbering=none, progressbar=none}`，配合 appendixnumberbeamer。
5. **block 参数化单宏**：`\metropolis@block{ alerted}` 一个宏生成三种 block，避免三份重复。
6. **pgfplots 按需集成**：`\AtEndPreamble{\@ifpackageloaded{pgfplots}{...}{}}`，用户不画图零开销。
7. **表格数字等宽**：`\AtBeginEnvironment{tabular}{\addfontfeature{Numbers={Monospaced}}}`。
8. **frame 居中修正**：重定义 `c` 键令上下弹性等分，修正 beamer 居中偏高的老毛病。
9. **`\iffontsavailable` 字体探测**（etoolbox `\forcsvlist` 遍历逗号列表）——比我们嵌套 7 层的 `IfFontExistsTF` 宋体回退链更整洁，可重构。

### P2 生态与工程化

1. **CI**：GitHub Actions，xelatex+luatex 双引擎编译 main.pdf 上传 artifact（SJTU/Auriga 均有）；可加 main.pdf 自动渲染成逐页 PNG 的 demo gallery（Focus 式）。
2. **文档**：从 README 里长出的《使用手册》PDF（SJTU 三件套：快速入门/用户文档/开发指南）；`NEWS` 变更日志 + README 顶部破坏性变更通告（metropolis 实践）。
3. **CTAN 提交**：高校 Beamer 模板里只有 thubeamer 上榜 TeX Live——**这是最容易拿的差异化身位**。打包可参考 `_research_metropolis.dir/Makefile` 的 `ctan` target。
4. **收录**：申请进 ultimate-beamer-theme-list（1826★ 目录仓库）与 mpetroff 矩阵之外的社区列表；Overleaf/TeXPage 入口保持。
5. **PKU 的 2026 新趋势**：模板附带 AI 助手技能（`.agents/skills/`：表格/公式/插图/文献）——低成本高话题性，可选。

---

## 5. 一页结论

- **架构与中文字体链已是第一梯队**（五件套 + 四级回退），超过大多数对标对象；
- **两大硬差距**：颜色系统（不完整 + 未派生化）与选项系统（1 个布尔 vs pgfkeys）；
- **两个正确性隐患**：exampleblock 默认绿色冲突、静态资源路径混用；
- **最容易的差异化**：CTAN 发布（同类高校仅 thubeamer）+ 官方纹样 VI 本就是独家资产；
- **抄作业优先级**：metropolis 的 pgfkeys/颜色派生/standout/strut 技巧（源码已存 `_research_metropolis.dir/`），SJTU 的 CI 与文档三件套（源码在 `refer/SJTUBeamer`），ustc 的一行换色钩子。
