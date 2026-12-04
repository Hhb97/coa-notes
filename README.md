# COA Notes · 计算机组成原理笔记

在线阅读：https://hhb97.github.io/coa-notes/

系统覆盖数据表示、存储系统、指令系统、CPU、总线与 I/O。每篇配结构图、公式与计算步骤、易混点与复习提示。共 **4 个顶部标签 / 8 个分类 / 24 篇**。

| 顶部标签 | 分类（篇数） |
| --- | --- |
| 入门与数据 | 课程地图（2）、数据表示（4） |
| 存储与指令 | 存储系统（4）、指令系统（3） |
| 处理器与总线 | 中央处理器（4）、总线（2） |
| 系统与考点 | 输入输出（3）、复习与考点（2） |

工具链：`tools/gen_coa_*.py` 生成页面，`tools/pagegen.py` 统一骨架；`python tools/build_index.py && python tools/check.py && python tools/svgcheck.py` 完成校验。

本地预览：`python -m http.server 8000` 后打开 http://localhost:8000 。

写作原则：不堆定义，讲清机制、公式来源、典型流程和易混点；寄存器名与参数以所用教材/硬件手册为准。
