# 山河入卷 · 字体与版式规范 v2

采用第 3 页 B 作为文学默认，第 2 页 A 保留为经典预设。讲义保留青色。正式试卷新增纯黑、隐藏装饰页脚的模式，保留必要页码。第 7 页仍保留彩色版式。印记优先 03 思宋，小字号可选 02 思黑，01 方黑用于特色栏目。仅在指定印记位置使用，禁止全局替换正文。

## 三套字体组合

| 角色 | 汉字、假名与地区 | 西文与阿拉伯数字 | 缺字处理 |
|---|---|---|---|
| YBH Sans | 思源黑体，Light / Regular / Bold 三档，假名采用相应地区字形 | Inter，字重与中文同步，按更纱黑体的搭配方向 | 以遍黑体（Plangothic）含生僻字 |
| YBH WK | 简中霞鹜文楷，繁中霞鹜文楷 TC，韩文霞鹜文楷 KR，日文 Klee One | Inter Italic | 以遍黑体（Plangothic）含生僻字 |
| YBH Serif | 思源宋体，按简中、繁中、香港、日文、韩文选择地区字形 | 思源宋体，包括英文标题和摘要 | 天珩字库（TH-Tshyn） |

三组 Emoji 均指定 Noto Emoji。按文本语言属性选择地区，尊重用户指定，不能通过单个汉字猜语言。WK 用于正文斜体和引文，中文不机械倾斜。数学变量由数学字体提供斜体，函数名、单位和微分符号用数学正体。保留语义差别，同时统一衬线风格。

## 三个独立开关

从仓库根目录运行 python templates/shanhe/build.py，按需追加下表参数。默认值是这轮设计选择。固定封面、两页长文和第八页对照不跟随正文参数重排。

| 参数 | serif | sans | 默认 |
|---|---|---|---|
| --text | YBH Serif | YBH Sans | serif |
| --math | TeX Gyre Termes Math | New Computer Modern Sans Math | serif |
| --heading | 思源宋体 Bold 中西文 | 思源黑体 Bold 与 Inter Bold | sans |

小标题整体切换，编号与题名不得分别继承外层样式。公式用 unicode-math，图中的公式、行内公式和独立公式共用同一选择。第 5 页看函数与分式，第 6 页看“2 极值”和英文摘要，第 8 页对照两种标题、单位及公式。类文件接入后将这三项写入工程样式并在属性面板分别提供选择。

## 可选字体与测试边界

样张加载 Windows 用户字体目录中的 SourceHanSerif.ttc 时，可用 fonttools 按内部名称发现地区 Regular，命令为 \YBHSerifja、\YBHSerifkr、\YBHSeriftc、\YBHSerifhk。WK 的地区命令为 \YBHWKja、\YBHWKtc、\YBHWKkr，表情用 \YBHEmoji{…}。只在对应字体可用时定义。所需文件名见 templates/shanhe/build.py。

已实测简中、西文、日文 Klee One 和 U+20000 的两条回退路径。地区宋体四个索引可加载，尚需逐地区校字。已在 [多语言实样](../proofs/languages.pdf) 验证 TC、KR、Klee One、Inter Italic 及 Noto Emoji 六个单码位字形。另附两套可选标题字。后续需验证整段语言切换、Emoji 字素簇、自动斜体映射及跨平台回退。当前样张用显式命令，未实现编辑器自动识别。

## 八页基准

第 1 页为原创 TikZ 封面。以下为试排记录，选型以上述结论为准。

1. 将第 2 页 A 与第 3 页 B 并排、按实际大小查看。两者同文、同字号、同行距。建议文学长文以 B 为默认，A 保留为原刊风格。若需贴近原 YBH 刊物，优先 A。轻黑细横在复印时是否足够清晰需要实印。
2. 第 4、5 页以同一测量问题分别展示专著和讲义。前者突出章节与图，后者给出步骤、计算表和书写空间。
3. 第 6、7 页是论文与试卷。检查双栏宽度、注释和答题线，试卷建议再做一次教室打印机的灰度复印。第 7 页参考答案为 C、A、20√3 米、24 米、18+6√3 米。
4. 第 8 页对照 4 款正文用字和三款「只因」印记。建议书刊采用 03 思宋，强调小字号轮廓时可改 02 思黑。01 的笔画更有个性，可用于独立栏目。试卷是否保留装饰性页脚由审稿决定。

## 字体与排版参数核对

| 用途 | 本稿实用字体或设定 | 选择理由 |
|---|---|---|
| 主标题 | 思源宋体 SC Heavy | 正文最大层级，字腔与笔画对比明显 |
| 正文 A | 思源黑体 SC Light | 对照旧书刊轻黑风格。本机 TTC 索引 7 |
| 正文 B | 思源宋体 SC Regular | 用于长文、讲义及学术说明 |
| 导航与层级 | 思源黑体 CN Regular / Bold | 使用独立字重文件，避免合成粗体 |
| 引文 | 霞鹜文楷 Regular | 短句点缀，不承担公式和数据表 |
| 西文与数字 | 按上表与中文绑定 | 同步切换字体风格与字重 |
| 数学 | TeX Gyre Termes Math 或 New Computer Modern Sans Math | 函数、变量与数字保持同一风格 |
| 合字 | Zhiyin Flare / Sans / Serif | 三款来自用户工作区，12、24、40 bp 对照 |

书刊开本 182 × 257 mm，单面试排左 18.833、右 15、上 21、下 20.1 mm。正文 A/B 是 12 bp 字号、24 bp 基线距、首行缩进 24 bp，采用开明式标点。bp 为 1/72 英寸。未启用双面镜像装订。论文、试卷和字样使用 A4，四边 24 mm。混合开本打印请按页段选择纸型，不要将缩放后的样张当作原字号。

## 旧模板的核对发现

- projects/typesetting/latex/ybhbook.cls 的字体目录写死了某台机器的用户路径。此机 SourceHanSans.ttc 索引 2、7、12、17、22、27 对应 SC ExtraLight、Light、Normal、Medium、Heavy、Regular。旧文件的粗体命令使用 22，实为 Heavy。建议需要 Bold 的地方明确绑定独立 Bold 文件，不跨版本照搬索引。
- projects/typesetting/zhicheng/deliver/ybhbook.cls 多处引用 SourceHanSansCN-Light，部分声明没有回退。常用系统及用户字体目录中找到 CN Regular、Bold，未找到同名 CN Light 独立文件。本稿 A 采用已核对的 SC Light。旧模板的 InterVariable 正粗配置也值得在接入时复核字重轴。
- 参考 ElegantBook 4.6、ElegantNote 2.60、ElegantPaper 0.12 类文件中的字体选项，可见方正书宋、黑体与楷体组合。这里改用思源系列及文楷作为审阅方案。exam-zh 0.2.6 仅做试卷题型和层级参考。尚未逐个编译这些上游模板或验证其宏兼容性。
- 专用 OTF 字符集很小，不适合全段正文。样稿通过局部命令显式选 U+E000，并给 PDF 写入“只因”的 ActualText。普通正文保留两字。已核对 PyMuPDF 文本提取，未验证各阅读器复制、系统自动连字和读屏行为。


## 实现与验收

按角色保存字体族、地区、字重、字形覆盖、许可与来源。先按字体内部名匹配，再核对版本、字重和文件摘要。索引仅是当前样机记录。预览允许显式替代并显示差异，正式导出需列出缺字、替换范围及受影响页，缺字未解决时停止。禁止静默伪粗体。跨平台版本在项目中记录选择结果，禁止写入用户绝对路径。

缺少任一专用 OTF 时，公开样张全部印记显示普通“只因”。有字体时检查 12、24、40 bp 轮廓、复制搜索和正文两字。两种模式分别留存结果。

本机 TeX Live 2026 两遍编译通过。最终日志未见缺字、溢出或字体尺寸替换警告。8 页逐页渲染查看，PDF 内使用的字体均已嵌入，未检出越过页面边界的文本。此次未做实体印刷、跨平台编译、长篇自动分页或印厂 PDF/X 验证。

## 第二轮复核

正文、公式和小标题各两种选择，共 8 种组合在 Windows、TeX Live 2026 上分别编译两遍。其中一组使用普通文字印记，另七组使用专用合字。PyMuPDF 检查了页数、开本、字体嵌入、页面边界、英文标题、数字 2 与“极值”的字体和公式中 tan 与变量的字形来源。8 组通过。含合字版的前三页与 24be927 的 PDF 逐页渲染相同。保留默认和反向组合两份 PDF 供复核。

## 开源扩展字体

在 templates/shanhe 目录运行 python -m pip install fonttools，再运行 python fetch_fonts.py 和 python build.py --specimen。字体仅保存到项目 fonts 目录，脚本逐项校验 SHA-256。首次下载需要网络。独立模板见 [山河入卷](https://github.com/yiwubianjihui/ybh-shanhe)。

- [霞鹜文楷 TC v1.530](https://github.com/lxgw/LxgwWenKaiTC/releases/tag/v1.530) 和 [KR v0.902](https://github.com/lxgw/LxgwWenKaiKR/releases/tag/v0.902) 用于 WK 地区变体。
- [Noto Emoji](https://github.com/google/fonts/tree/main/ofl/notoemoji) 从可变字体在本地生成 400 字重，适配 XeLaTeX 单色印刷。彩色表情、旗帜及合成序列另测。
- [站酷小薇](https://github.com/google/fonts/tree/main/ofl/zcoolxiaowei) 用于标题，[马善政](https://github.com/google/fonts/tree/main/ofl/mashanzheng) 用于题签。正文不依赖装饰字体。

五款字体均按 SIL OFL 1.1 提供，适用上游各自版权和许可证。未把独立字体文件纳入本项目代码许可。再分发字体时须同时保留对应声明及授权文本。

## 字形选集与排版器接入

[山河入卷 v0.2.0](https://github.com/yiwubianjihui/ybh-shanhe/releases/tag/v0.2.0) 已提供 [两页试排](https://github.com/yiwubianjihui/ybh-shanhe/blob/v0.2.0/proofs/collection.pdf)、[字体目录](https://github.com/yiwubianjihui/ybh-shanhe/blob/v0.2.0/templates/shanhe/catalog.json) 与 [安装和许可](https://github.com/yiwubianjihui/ybh-shanhe/blob/v0.2.0/docs/COLLECTION.md)。由独立仓库维护扩展字体。

M1 保存 titlefont、latin、wk，兼容旧设置中的缺省值 serif、auto、tc。wk=iansui 仅用于显式标记的台湾段落。按芫荽、霞鹜文楷 TC、以遍黑体的顺序查字，西文沿用 Inter Italic。用“臺灣汉𠀀 ABC”验证命中的字体。M2 为局部文字提供按需字体菜单，缺字体时明确提示。保留 851 作者自定许可标记，避免与 OFL 混淆。长文正文和数学默认值保持不变。
