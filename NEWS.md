# Changelog / 变更日志

本文件记录 dhuBeamer 的版本变更。日期均为发布日。

## v2.3（2026-11-25）

对照界面设计范式（留白与分割线、视觉层级、弱化文字对比度、同色明暗阶、渐进式披露）
做的系统性整理。

### 对齐与分组

- **统一页头栅格**：新增版心边距 `\dhubeamer@margin` 与标题横坐标 `\dhubeamer@titlex`
  （= 边距 + 徽标 0.68cm + 间隙 0.36cm，`\AtBeginDocument` 时按最终纸张求值）。
  徽标左缘 = 正文左缘，标题紧随徽标；内容页与红底页（目录页）共用页头绘制
  `\dhubeamer@header`，目录页不再另写一份 frametitle 模板
- **标题首行位置固定**：标题盒顶对齐在条顶下 0.21cm 处，副标题与换行向下生长。
  条高 = 标题盒高 + 0.42cm，不再依赖 0.72cm 阈值（ctex 下 `\Large` 行高为 22pt，
  该阈值恒被超过，0.95cm 分支实际是死代码）
- **标题盒只排版一次**：测量与绘制共用同一个 `\sbox` 盒子（`\usebox` 复用）
- **目录页**：节序号两位补零，"目录 / Table of Contents / 条目"左对齐到 `\dhubeamer@titlex`
- **列表分组间距**：beamer 在 `\list` 之后执行 `\beamer@cramped` 把 `\itemsep` 清零，
  且 `[t]` 帧选项会随时重定义它，所以在 `\@item` 开头按层级补回
  （`\pretocmd`，一级 0.6em / 二级 0.12em / 三级 0）
- **封面重排**：标题区从右上 LOGO 之下开始（顶部留白 2.6cm，可收缩至 1.6cm），
  作者信息沉底（底部留白 0.75cm）

### 目录页（章节过渡页）

- **`sectionpage` 增加两种样式**，参考课程课件常见的“大号节序号 + 节标题 + 清单”章节导入页：
  - `panel`：左侧锦缎红面板（白色徽标 + 白色大号节序号 + 风帆黄短线），右侧节标题 + 目录
  - `split`：白底，左侧大号节序号，强调色竖线分隔，右侧节标题 + 目录

  两者是整版的导入页（`[plain, noframenumbering]`）。清单为全篇目录：当前节用强调色加粗，
  并在其下展开小节（`\small` 弱化），其他节的小节不画。序号下方的说明行是
  “第 n 节 · 共 m 节”（总节数由 `\AtEndDocument` 写入 aux，首遍编译时只显示“第 n 节”），
  文档用了 `\part` 时显示所属部分名
- **左右比例取黄金比**：面板 : 右侧文字区 = 1 : 1.618，面板宽
  `0.382 ×（纸宽 − 版心边距 − 间隙 0.7cm）`，16:9 下为 5.46cm。
  没有按整页宽取 38.2%：那样右侧文字区只剩 8.1cm，长一点的节名就会折行，
  而且红色实心面板视觉重量大，占太宽会压过右侧
- **清单按需要的高度分四级降级**：常规字号 → 紧凑字号（节 `\normalsize`、小节
  `\footnotesize`）→ 只列节 → 只留序号和节标题，并在日志里警告一次。
  定级靠试排量出自然高度；正式排版放在 `\vtop to <定高>` 里，
  节与节之间由 beamer 的 `\vfill` 弹性拉开，节少时自动拉开、节多时自动收紧
- **默认的 `toc` 样式加同色系大号节序号**（右上角，`white!14!dhuDemaskRed`），
  条目右侧让出 4.4cm，不伸到序号底下；节太多放不下时，目录区字号依次缩到
  `\small`、`\footnotesize`（此前 11 节以上会溢出页脚）
- **字号随纸宽缩放**：节标题 20pt、大号序号 64pt 以 16cm 宽为基准等比缩放
  （4:3 下约 16pt / 51pt），否则 4:3 的节标题会折成单字孤行
- 新增语义色 `section page number / title / label / divider` 与
  `toc number / entry / current / subentry`，全部派生自 `alerted text` 与 `normal text`，
  暗色模式下自动换成风帆黄；序号与说明行淡染到 72%（对比度 4.8:1）
- 红面板由画布模板的新状态 `\ifdhubeamer@panelbg` 绘制（裁出整页纹样的左侧一条）；
  素材宏 `\dhubeamer@badge` / `\dhubeamer@logotop` 由外部主题移入父主题，供各子主题共用

### 可读性

- `footline` 墨色 50% → 72% 淡染（对比度 2.7:1 → 4.8:1）；
  红底页局部改为 `white!75!dhuDemaskRed`（同色明暗阶）
- `framesubtitle` 墨色 55% → 75%（对比度 3.1:1 → 5.3:1）
- **表格线**：父主题加载 `colortbl` 并在文档开始时 `\arrayrulecolor{dhuRule}`
  （亮 = 墨色 60% 淡染，暗 = 白色 60% 淡染）
- **块内边距** 0.14cm → 0.30cm：在 `beamerboxesrounded` 的正文 minipage 内收窄
  `\hsize` 并加 `\leftskip`，不改其内部绘制
- **暗色模式警示块保持红色**：新增语义色 `alert block`（亮 = 强调色，暗 = 晨曦红），
  此前 alertblock 跟随 `alerted text` 变黄，与 exampleblock 同色

### 新增

- **`covered = invisible | transparent | dynamic`**（默认 `invisible`，即 beamer 原行为）：
  overlay 中未出现内容的画法，映射到 `\setbeamercovered{...}`
- 演示文档新增"分步显示（渐进式披露）"页；"主题选项"页改为表格，默认值加粗；
  三节各用一种目录页样式（`toc` / `panel` / `split`），第三节分为四个小节

### 修复

- **封面长标题压到右上校徽**：标题与 LOGO 同处一行且标题未限宽
- **minimal 样式多行标题 + 副标题重叠**：副标题原本钉在 y = 1.3cm，现并入标题盒
- **长标题在页脚压到页码**：页脚改用 `\insertshorttitle`，过宽时等比缩小
- **全篇没有计帧页面时进度条 `0/0` 报错**：填充宽度统一经 `\dhubeamer@setprogress`
  求值，总帧数为 0 时退化为 0
- **`\makebottom` 长文本**：限制在版心宽度的 90% 内换行
- 演示文档：并排表格相撞、单张表格题注位置、逐行 `\hline` 改 booktabs、
  minimal 说明文案（"双竖条"→"粗竖条"）、结尾页示例注释里的默认文案
- 回归测试 `tests/options.tex` 扩充：封面长标题、minimal 多行标题 + 副标题、
  暗色警示块、`covered` 分组还原、三种目录页样式（含暗色分栏）

> 实现备注：beamer 的 `use={a, b}` 会把逗号后的空格带进颜色名（变成 `" b"`），
> 该引用实际是断的；老代码里同写法能工作，只是因为那些颜色恰好在别处被全局定义过。
> 新增派生色时 `use` 列表不要留空格。
>
> 目录页实现中踩到的 beamer / TeX 行为：
> - `columns` 默认把各栏在整页宽度上均匀铺开（两侧与栏间留相等的弹性空隙），
>   左栏会跑到版心边距之外；要按指定宽度从边距紧排必须加 `onlytextwidth`
> - `\vbox to H` 内容超出时是从**顶部**冒出来的（会压到标题），`\vtop to H` 才是从底部超出
> - `\tableofcontents` 开头就是 `\vspace*`，不能放进 `\sbox` 这类水平盒子里试排
> - pgfmath（非 FPU）的中间值上限约为 16384，`22*\paperwidth/16cm` 先乘后除会溢出，
>   要写成先除后乘 `\paperwidth/16cm*22`
> - beamer 把目录的每个条目包在 `\hbox{\vbox{...}}` 里，条目之间的行距取的是
>   目录区**外层**字体的 `\baselineskip`。想让目录变矮，只缩小条目自己的字号没用
>   （实测 12 个条目总共只矮了 5pt），外层字号必须跟着一起缩

## v2.2（2026-11-09）

响应手写批注的设计微调：

- **新增 `alignment = top | center` 选项**（默认 `top`）：beamer 类默认将帧内容
  垂直居中（`beamer.cls` 中 `\ExecuteOptionsBeamer{c}`），内容少的页正文悬在
  页面中部；v2.2 起默认顶端对齐，正文紧跟标题区（视觉间隙约 5mm），并以
  `\dhubeamer@flowfix` 负向补偿 beamer 帧流的固有开销（帧首空行 + 标题盒后间距）
- **红条校徽重制**：旧 `dhuBadgeWhite.png` 带大量透明边衬（可见圆徽仅占画布
  37%），自 VI 高清稿圆形蒙版重抠为 760×760 紧裁版并做 alpha 膨胀加粗笔画，
  红条内显示高度 0.62→0.68cm
- **副标题移入红条**：白偏红小字紧贴标题下方，红条高度随之自适应，
  修复"条外悬浮灰字"的观感（minimal 样式的副标题仍在标题下方灰字）
- **minimal 标题样式**：双细竖条改为单根粗竖条（0.16cm），暗色模式自动风帆黄
- 新增样式总览拼图 `docs/style-preview.png`（十种页面样式一图速览）
- 新增透明底高清红校徽素材 `static/dhuBadgeRed.png`

## v2.1（2026-11-09）

对标 metropolis、SJTUBeamer、SCU-Beamer-Theme 等主题的全面升级（对比报告见
[`docs/comparison-report.md`](docs/comparison-report.md)）。

### 新增

- **key=value 选项系统**（pgfopts / pgfkeys，metropolis 同款架构）：
  - `progressbar = none | foot | frametitle`：进度条挂载位置（默认 `foot`，新增标题条下沿挂载）
  - `numbering = none | counter | fraction`：页码格式（默认 `fraction`，即 n/N）
  - `sectionpage = toc | simple | none`：章节过渡页样式（默认 `toc`，新增极简过渡页与关闭选项）
  - `titlestyle = bar | minimal`：标题样式（默认 `bar` 通栏红条；`minimal` 为白底双竖条
    极简学术风 + 右上校徽校名组合，参考校内教师常用模板，暗色模式自动换白色 LOGO）
  - `background = light | dark`：明暗双模式（暗色模式自动切换风帆黄强调色与深灰画布）
  - 运行时接口 `\dhuset{...}`，支持花括号分组局部生效；`noprogress` 旧选项保留为兼容别名
- **`[standout]` 帧选项**：红纹样满铺 + 垂直居中的全屏大字页，不计页码；
  `\makebottom` 改为基于它实现（实现采用 metropolis 的 `\beamer@reseteecodes`
  配对 `\endgroup` 方案，避免背景泄漏到后续页）
- **帧标题条高度自适应**：先测量标题自然高度再绘制红条，多行长标题不再溢出，
  副标题位置与正文起始位置随条高自适应
- **表格数字等宽**：fontspec 环境下 `tabular` 内数字自动使用等宽数字特性
- **章节过渡页选项**：`simple` 极简过渡页（纯底色 + 结构色大标题）
- 回归测试 `tests/options.tex`：覆盖全部选项组合与运行时切换

### 修复

- **颜色链补全**：`structure`、`block title/body alerted|example`、`example text`
  此前未设置，exampleblock 掉回 beamer 默认绿色、定理题头残留默认蓝；
  现全部派生自主题语义锚点
- **运行时明暗切换正文颜色不生效**：beamer 的 `normal text` 修改后需显式
  切换颜色流（`\usebeamercolor{normal text}` + `\color{fg}`），否则正文墨色
  停留在旧模式（回归测试发现）
- **暗色模式画布未绘制**：画布此前固定空模板；现改为单一画布模板 + 局部布尔
  状态（红纹样 / 纯色），同时修复帧选项场景下的背景泄漏
- **静态资源路径统一**：主题内一律裸文件名引用（配合 `\graphicspath`），
  仓库布局与 TDS 安装布局均可解析（此前 `static/` 前缀与裸名混用）
- **模块解耦**：`\@dhuprogressbar`、`\setBackground` 等公共接口移入父主题，
  inner 不再反向依赖 outer 的私有宏
- **封面页 / 结尾页计入页码**：改为 `noframenumbering`（与 metropolis 一致）
- **beamer `[c]` 垂直居中偏高**：上下弹性留空等分修法（Enrico Gregorio）
- main.tex 演示扩充：块与定理环境（block/alertblock/exampleblock/定理/定义/证明）、
  `[standout]` 帧、主题选项说明页

## v2.0（2026-11）

- 视觉重设计：通栏锦缎红标题条、官方红纹样满铺标题/章节/结尾页、白色衬线大标题、
  极简页脚 + 底部进度条
- 跨平台字体回退链（SimHei → Heiti SC → Noto Sans CJK SC → FandolHei 等）
- 主题拆分为 color/font/inner/outer 四件套 + 父主题
- `ctexbeamer` 文档类 + `aspectratio=169`，16:9 / 4:3 切换
- 修复 `\makebottom{}` 默认文案不显示的问题

## v1.0（2024-02）

- 首个版本：东华大学学术汇报 Beamer 模板
