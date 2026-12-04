<div class="hero">
<div class="eyebrow">COA Notes · 计算机组成原理</div>
<h1>看懂程序如何在硬件上跑起来</h1>
<p>从数据表示到存储系统、指令系统、CPU、总线与 I/O，沿一条主线系统展开。每篇配结构图、公式与计算步骤、易混点对比和复习提示。</p>
<div class="hero-actions">
<a class="btn btn-primary" href="#/overview/roadmap">从课程地图开始</a>
<a class="btn btn-ghost" href="#/overview/von-neumann">直接看冯诺依曼结构</a>
</div>
</div>

<div id="reviewBox"></div>
<div id="home-stats"></div>

## 学习地图

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="组成原理学习地图：数据、存储、指令、CPU、总线与 I/O、复习">
<a href="#/data/number-system"><rect class="b1" x="20" y="50" width="165" height="48" rx="9"/><text class="ts" x="102" y="74" text-anchor="middle" dominant-baseline="middle">① 数据表示</text></a>
<a href="#/memory/hierarchy"><rect class="b2" x="205" y="50" width="165" height="48" rx="9"/><text class="ts" x="287" y="74" text-anchor="middle" dominant-baseline="middle">② 存储系统</text></a>
<a href="#/instruction/format"><rect class="b3" x="390" y="50" width="165" height="48" rx="9"/><text class="ts" x="472" y="74" text-anchor="middle" dominant-baseline="middle">③ 指令系统</text></a>
<a href="#/cpu/structure"><rect class="b5" x="575" y="50" width="165" height="48" rx="9"/><text class="ts" x="657" y="74" text-anchor="middle" dominant-baseline="middle">④ CPU 与流水线</text></a>
<line class="l" x1="185" y1="74" x2="205" y2="74" marker-end="url(#arr)"/>
<line class="l" x1="370" y1="74" x2="390" y2="74" marker-end="url(#arr)"/>
<line class="l" x1="555" y1="74" x2="575" y2="74" marker-end="url(#arr)"/>
<text class="ts" x="380" y="26" text-anchor="middle">数据流 · 控制流 · 软硬件界面，是三条主线</text>
<rect class="bg" x="20" y="130" width="720" height="62" rx="10"/>
<text class="th" x="380" y="152" text-anchor="middle" dominant-baseline="middle">横切能力：性能公式 · 时序分析 · 地址转换 · 易混对比</text>
<text class="ts" x="380" y="176" text-anchor="middle" dominant-baseline="middle">总线与 I/O 把 CPU 和外部世界连起来</text>
<text class="ts" x="380" y="220" text-anchor="middle">适合计算机专业课程学习与考研复习</text>
</svg>
<figcaption>图 1：从数据到处理器，再到总线与 I/O 的完整路径</figcaption>
</figure>

## 学习路线

| 目标 | 怎么读 |
| --- | --- |
| **建立整机视角** | [课程地图](#/overview/roadmap) → [冯诺依曼结构](#/overview/von-neumann) |
| **掌握数据与运算** | [数制](#/data/number-system) → [补码](#/data/fixed-point) → [浮点数](#/data/floating-point) → [校验码](#/data/check-code) |
| **攻克存储计算** | [存储层次](#/memory/hierarchy) → [DRAM](#/memory/dram) → [Cache](#/memory/cache) → [虚拟存储](#/memory/virtual) |
| **理解执行过程** | [指令格式](#/instruction/format) → [指令周期](#/instruction/cycle) → [CPU 结构](#/cpu/structure) → [流水线](#/cpu/pipeline) → [冒险](#/cpu/hazard) |
| **系统互连** | [总线仲裁](#/bus/arbitration) → [PCIe](#/bus/pcie) → [I/O 接口](#/io/interface) → [中断与 DMA](#/io/interrupt-dma) |
| **考前冲刺** | [计算题汇总](#/review/calculation) → [易混概念](#/review/confusion) |

> [!TIP] 每章三问
> 数据从哪来、到哪去？这个机制解决什么瓶颈？代价是什么？能回答这三点，就不只是背定义。

<div id="home-cats"></div>

## 阅读约定

- **核心要点**：先看结论与边界，再看机制。
- **公式与计算**：写清步骤和单位，避免数量级错误。
- **深化 / 进阶**：深化讲本页延伸，进阶讲边界条件与工程取舍。
- **复习页**：计算题与易混概念集中整理，适合考前快速回顾。
- **自测题**：可标记掌握程度，按 1/3/7/14/30 天复习。
- 快捷键：<kbd>Ctrl</kbd> + <kbd>K</kbd> 或 <kbd>/</kbd> 打开搜索。
