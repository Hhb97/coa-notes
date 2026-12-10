---
level: 基础
tags: [组成原理, 学习路线, 课程地图, 考点]
summary: 计算机组成原理学习路线：从数据表示到存储、指令、CPU、总线与 I/O，明确各章之间的依赖与高频考点。
---

# 学习路线与课程地图

> [!ABSTRACT] 一句话版本
> - 组成原理回答的是「程序怎样在硬件上跑起来」：数据怎么表示、指令怎么执行、存储器怎么配合、CPU 怎么控制。
> - 学习顺序应按「数据 → 存储 → 指令 → CPU → 总线/I/O」，而不是跳着看。
> - 考试重点集中在补码运算、Cache 计算、流水线冒险、中断/DMA 与 virtuel 地址转换。

## 一、课程主线

一台计算机可以拆成三条相互交织的线：

- **数据流**：数的表示 → 运算 → 存储 → 传送；
- **控制流**：取指 → 译码 → 执行 → 访存 → 写回；
- **软硬件界面**：指令系统（ISA）与操作系统看到的硬件抽象。

所有章节都围绕这三条线展开。

<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 1：四个学习阶段及其依赖关系">
<text class="th" x="380" y="34" text-anchor="middle">四个阶段，后面的都依赖前面</text>
<rect class="b1" x="30" y="70" width="160" height="50" rx="9"/>
<text class="tb" x="110" y="86" text-anchor="middle" dominant-baseline="middle">① 数据表示</text>
<text class="ts" x="110" y="106" text-anchor="middle" dominant-baseline="middle">补码·浮点·校验</text>
<line class="l" x1="190" y1="95" x2="210" y2="95" marker-end="url(#arr)"/>
<rect class="b2" x="210" y="70" width="170" height="50" rx="9"/>
<text class="tb" x="295" y="86" text-anchor="middle" dominant-baseline="middle">② 存储与指令</text>
<text class="ts" x="295" y="106" text-anchor="middle" dominant-baseline="middle">层次·Cache·ISA</text>
<line class="l" x1="380" y1="95" x2="400" y2="95" marker-end="url(#arr)"/>
<rect class="b3" x="400" y="70" width="160" height="50" rx="9"/>
<text class="tb" x="480" y="86" text-anchor="middle" dominant-baseline="middle">③ CPU</text>
<text class="ts" x="480" y="106" text-anchor="middle" dominant-baseline="middle">数据通路·流水线</text>
<line class="l" x1="560" y1="95" x2="580" y2="95" marker-end="url(#arr)"/>
<rect class="b5" x="580" y="70" width="150" height="50" rx="9"/>
<text class="tb" x="655" y="86" text-anchor="middle" dominant-baseline="middle">④ 总线与 I/O</text>
<text class="ts" x="655" y="106" text-anchor="middle" dominant-baseline="middle">中断·DMA</text>
<text class="ta" x="380" y="152" text-anchor="middle">跳过 ① 直接学 ③，会卡在「这个数到底怎么存的」</text>
<rect class="bg" x="40" y="168" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="186" text-anchor="middle" dominant-baseline="middle">① 和 ② 是地基：不会算补码就看不懂 ALU，不懂 Cache 就看不懂流水线停顿</text>
<text class="ts" x="380" y="206" text-anchor="middle" dominant-baseline="middle">④ 相对独立，可以最后补</text>
</svg>
<figcaption>图 1：顺序不是随便排的，前两阶段是后两阶段的前提</figcaption>
</figure>

**顺序不是随便排的。** 不会算补码就看不懂 ALU 在干什么；不懂 Cache 的命中与缺失，就理解不了流水线为什么会停顿。跳过前面直接啃 CPU，多半会卡在「这个数到底是怎么存的」上。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：四阶段学习路线">
<text class="ts" x="380" y="24" text-anchor="middle">先搭骨架，再填细节</text>
<rect class="b1" x="25" y="62" width="130" height="44" rx="9"/>
<rect class="b2" x="185" y="62" width="130" height="44" rx="9"/>
<rect class="b3" x="345" y="62" width="130" height="44" rx="9"/>
<rect class="b5" x="505" y="62" width="110" height="44" rx="9"/>
<rect class="b1" x="640" y="62" width="95" height="44" rx="9"/>
<line class="l" x1="155" y1="84" x2="185" y2="84" marker-end="url(#arr)"/>
<line class="l" x1="315" y1="84" x2="345" y2="84" marker-end="url(#arr)"/>
<line class="l" x1="475" y1="84" x2="505" y2="84" marker-end="url(#arr)"/>
<line class="l" x1="615" y1="84" x2="640" y2="84" marker-end="url(#arr)"/>
<text class="ts" x="90" y="75" text-anchor="middle" dominant-baseline="middle">① 数据</text>
<text class="ts" x="90" y="94" text-anchor="middle" dominant-baseline="middle">补码/浮点</text>
<text class="ts" x="250" y="75" text-anchor="middle" dominant-baseline="middle">② 存储/指令</text>
<text class="ts" x="250" y="94" text-anchor="middle" dominant-baseline="middle">Cache/寻址</text>
<text class="ts" x="410" y="75" text-anchor="middle" dominant-baseline="middle">③ CPU/总线</text>
<text class="ts" x="410" y="94" text-anchor="middle" dominant-baseline="middle">流水线/仲裁</text>
<text class="ts" x="560" y="75" text-anchor="middle" dominant-baseline="middle">④ I/O</text>
<text class="ts" x="560" y="94" text-anchor="middle" dominant-baseline="middle">中断/DMA</text>
<text class="ts" x="687" y="75" text-anchor="middle" dominant-baseline="middle">复习</text>
<text class="ts" x="687" y="94" text-anchor="middle" dominant-baseline="middle">公式/易混</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">核心公式 · 对比表 · 流程图，是复习三件套</text>
</svg>
<figcaption>图 2：四阶段学习路线</figcaption>
</figure>

## 二、四阶段路线

| 阶段 | 章节 | 核心问题 |
| --- | --- | --- |
| ① 基础 | 数据表示 | 数怎么存、怎么算、怎么校验 |
| ② 存储与指令 | 存储系统、指令系统 | 数据放哪、怎么找到、怎么被 CPU 理解 |
| ③ 处理与互连 | CPU、总线 | 指令怎么执行、部件怎么连接 |
| ④ 系统与考点 | I/O、复习 | 外设怎么接入、公式怎么算 |

## 三、怎么学才有效

- 每章都画一张「数据从哪来、到哪去」的图；
- 计算题必须写单位与公式，不要只背结论；
- 对比类概念（如 Cache/虚存、中断/DMA）用表格整理；
- 做完题回头看机制，而不是只刷题。

## 例子：一章一张图

整本书可以压成六个问题，每一章回答其中一个：

| 章 | 它回答什么 | 一句话答案 |
| --- | --- | --- |
| 数据表示 | 0 和 1 怎么表示数 | 补码让加减统一，浮点用精度换范围 |
| 存储系统 | 数据放哪、取多快 | 分层 + 局部性，上层小而快、下层大而慢 |
| 指令系统 | CPU 认什么命令 | 指令集是契约，寻址方式决定访存次数 |
| CPU | 一条指令怎么被执行 | 数据通路搬数据，控制器发信号 |
| 流水线 | 怎么提高吞吐 | 重叠执行，冒险是代价 |
| 总线与 I/O | 外设怎么接进来 | 仲裁定秩序，中断与 DMA 定分工 |

**六章之间不是并列的，是有依赖的。** 顺序建议：

```text
数据表示 → 指令系统 → CPU → 流水线
                ↓
            存储系统 → 总线与 I/O
```

先有数据表示才谈得上指令，先懂单周期 CPU 才谈得上流水线。存储系统可以在任何时候插进来，但它和流水线一起看效果最好——**因为流水线的停顿有一大半来自访存**。

复习时反过来用这张表：合上书，对着「它回答什么」那一列自己说出答案，说不出来的那一章就是该重看的。

## 深化：高频考点要早知道

- 补码范围与溢出判断；
- Cache 命中率与平均访问时间；
- 流水线时空图与冒险处理；
- 中断响应过程与 DMA 传输周期。

> [!TIP] 按机制记忆
> 把公式和机制绑定：比如 Cache 公式来自「命中走 Cache、缺失走主存」这个流程。

## 进阶：与体系结构的分工

「组成原理」和「体系结构」常被混用，它们的分界线其实很清楚：

<figure class="fig">
<svg viewBox="0 0 760 266" class="dg" role="img" aria-label="图 3：以指令集为界划分体系结构、组成与实现三个层次">
<text class="th" x="380" y="28" text-anchor="middle">指令集是分界线，上下两边关心的事不同</text>
<rect class="b1" x="120" y="56" width="520" height="46" rx="9"/>
<text class="ts" x="380" y="72" text-anchor="middle" dominant-baseline="middle">计算机体系结构</text>
<text class="ts" x="380" y="90" text-anchor="middle" dominant-baseline="middle">指令集、寻址方式、数据类型，程序员看得见</text>
<rect class="b4" x="120" y="108" width="520" height="32" rx="8"/>
<text class="ts" x="380" y="124" text-anchor="middle" dominant-baseline="middle">指令集：这条线以上是契约，以下是实现</text>
<rect class="b2" x="120" y="146" width="520" height="46" rx="9"/>
<text class="ts" x="380" y="162" text-anchor="middle" dominant-baseline="middle">计算机组成</text>
<text class="ts" x="380" y="180" text-anchor="middle" dominant-baseline="middle">数据通路、控制器、存储层次，怎么把契约兑现</text>
<rect class="b3" x="120" y="198" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">具体实现：工艺、布局布线、时序收敛</text>
<text class="ta" x="380" y="258" text-anchor="middle">同一个指令集可以有十种组成方式，这就是兼容性的来源</text>
</svg>
<figcaption>图 3：契约与实现分离，是整个计算机工业能分工的前提</figcaption>
</figure>

这条分界线的实际意义，在三个地方能看到：

- **同一份二进制能在十年前和今天的 CPU 上都跑。** 因为契约没变，变的只是下面两层。
- **服务器核和手机核可以用同一个指令集。** 一个做宽发射大缓存，一个做窄发射低功耗，性能差十倍，契约完全一样。
- **这门课为什么叫「组成原理」。** 它讲的是中间那一层：给定一份契约，硬件怎么把它兑现，以及各种兑现方式的代价。

所以做题时如果分不清一个概念属于哪一层，就问：**程序员写汇编时能不能感知到它？** 能，是体系结构；不能，是组成或实现。Cache 大小属于组成（程序员看不见，只能感知到快慢），寄存器个数属于体系结构（汇编里直接写出来）。

## 常见坑

1. 跳过数据表示直接学 CPU
2. 只背公式不理解机制
3. 不画时空图硬算流水线
4. 忽略单位换算导致数量级错误
5. 到考前才开始整理易混点

## 自测题

> [!QUESTION] 组成原理的课程主线是什么？
> 数据流、控制流与软硬件界面（ISA）；所有章节都围绕它们展开。

> [!QUESTION] 推荐学习顺序是什么？
> 数据表示 → 存储系统 → 指令系统 → CPU → 总线/I/O → 复习。

> [!QUESTION] 高频考点有哪些？
> 补码运算与溢出、Cache 性能计算、流水线冒险、中断与 DMA、虚拟地址转换。

> [!QUESTION] 为什么计算题要写单位与公式？
> 组成原理计算常涉及数量级换算；写单位能避免位/字节、ns/μs 混淆。
