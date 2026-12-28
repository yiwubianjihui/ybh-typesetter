# YBH Typesetter · 一编汇排版器

面向中文书刊、专著、讲义、论文和试卷的可视化排版工具。目标是让作者直接编辑内容、比较版式、定位分页问题并导出可印刷的 PDF。

**当前交付为《山河入卷》可编辑 XeLaTeX 样张和开发规划。可视化软件与原生模板适配尚待实现。**

[八页 PDF](proofs/review.pdf) · [模板源码](templates/shanhe/) · [字体与版心](docs/FONTS.md) · [开发路线与验收](docs/PLAN.md) · [任务队列](https://github.com/yiwubianjihui/ybh-typesetter/issues)

![山河入卷八页样张](proofs/preview.png)

[独立可配置模板](https://github.com/yiwubianjihui/ybh-shanhe) · [多语言和 Emoji 样张](proofs/languages.pdf)

## 第二次审定

[默认样张](proofs/review.pdf) 使用宋体正文、衬线公式和黑体小标题。[切换对照](proofs/alternate.pdf) 使用黑体正文、非衬线公式和宋体小标题。第 5、6、8 页适合并排看。首三页固定。三个参数可独立设置，选项均为 serif 和 sans。

![标题与公式局部](proofs/detail.png)

    python -X utf8 templates/shanhe/build.py --text sans --math sans --heading serif

需安装 unicode-math 和对应 OpenType 数学字体。可用 --plain 测试普通文字印记。可选地区字体与缺字处理见 [字体规范](docs/FONTS.md)。

## 复现样张

直接查看 PDF 无需安装。复现环境为 Windows、Python 3、TeX Live 2026，使用 XeLaTeX、ctex、xeCJK、TikZ 等。先核对 [样式前 15 行](templates/shanhe/ybhproof.sty) 的字体文件名及 TTC 索引。UF 指用户字体目录，WF 指系统字体目录。准备好字体后从仓库根目录运行

    python -X utf8 templates/shanhe/build.py

脚本生成本机 machine.tex，编译两遍，输出 templates/shanhe/review.pdf。失败时查看同目录 review.log。review.tex 管理内容和矢量图，ybhproof.sty 管理样式。仅使用可信源文件。三款可选印记放在 templates/shanhe/marks/m1.otf 至 m3.otf。缺少印记时使用普通文字，原版效果见 proofs。混合纸型按 1–5 页和 6–8 页分别原尺寸打印。

## 贡献与授权

从最早可执行的 M 阶段开始，提交附复现步骤、测试环境、实际结果、未测项和下一步。保留原始样张，视觉更新另附对照与理由。请勿提交个人字体、真实稿件、构建路径或凭据。

本项目使用 AI 辅助设计、编写模板与规划开发。原创项目代码采用 [MITNC-1.0](LICENSE)（LicenseRef-MITNC-1.0），具体条款见许可全文。第三方字体、TeX 组件、参考模板及专用合字各自保留原权利。样张仅含排版所需的嵌入字形，仓库不分发独立字体。引入上游代码或随软件分发字体前逐项核对授权并附声明。
