---
level: 进阶
tags: [控制器, 硬布线, 微程序, 时序]
summary: 硬布线控制器与微程序控制器的设计思路、优缺点与适用场景，理解控制信号如何产生。
---

# 控制器：硬布线与微程序

> [!ABSTRACT] 一句话版本
> - 控制器根据指令操作码与时序信号产生控制信号，驱动数据通路完成指令。
> - 硬布线用组合逻辑直接生成，速度快、修改难；微程序用微指令序列解释执行，规整、易修改。
> - RISC 常用硬布线，CISC 常用微程序；现代实现常混合使用。

## 一、控制器的输入与输出

输入：指令操作码、时钟/节拍、状态标志、中断请求。

输出：PC 写使能、寄存器读写选择、ALU 操作码、存储器读写、总线选择等。

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 1：硬布线控制器用组合逻辑算出信号，微程序控制器查微指令存储器">
<text class="th" x="380" y="34" text-anchor="middle">两种控制器：算出来 vs 查出来</text>
<rect class="bg" x="40" y="56" width="330" height="120" rx="10"/>
<text class="th" x="205" y="76" text-anchor="middle">硬布线</text>
<rect class="b2" x="60" y="90" width="290" height="32" rx="7"/>
<text class="ts" x="205" y="106" text-anchor="middle" dominant-baseline="middle">操作码 + 节拍 → 组合逻辑</text>
<rect class="b2" x="60" y="128" width="290" height="32" rx="7"/>
<text class="ts" x="205" y="144" text-anchor="middle" dominant-baseline="middle">直接输出控制信号</text>
<text class="ta" x="205" y="168" text-anchor="middle">快，但改指令要改电路</text>
<rect class="bg" x="390" y="56" width="330" height="120" rx="10"/>
<text class="th" x="555" y="76" text-anchor="middle">微程序</text>
<rect class="b3" x="410" y="90" width="290" height="32" rx="7"/>
<text class="ts" x="555" y="106" text-anchor="middle" dominant-baseline="middle">操作码 → 微程序入口</text>
<rect class="b3" x="410" y="128" width="290" height="32" rx="7"/>
<text class="ts" x="555" y="144" text-anchor="middle" dominant-baseline="middle">逐条读微指令出信号</text>
<text class="ta" x="555" y="168" text-anchor="middle">慢一拍，但改指令只改存储</text>
<rect class="bg" x="40" y="186" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="202" text-anchor="middle" dominant-baseline="middle">RISC 指令少且规整，适合硬布线；CISC 指令多且复杂，适合微程序</text>
</svg>
<figcaption>图 1：一个把控制逻辑固化进电路，一个把它变成可改写的"程序"</figcaption>
</figure>

两种实现的本质差别是**控制信号从哪来**：硬布线用组合逻辑**当场算出来**，微程序从微指令存储器里**查出来**。

这决定了各自的取舍：硬布线快一拍，但指令集一改就得重新设计电路；微程序多一次微指令访存所以慢，但改指令只是改存储内容。所以 RISC（指令少而规整）多用硬布线，CISC（指令多而复杂）多用微程序。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：控制器把指令与时序翻译成控制信号">
<text class="ts" x="380" y="24" text-anchor="middle">控制信号不是数据，而是对数据通路的命令</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="180" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="335" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="490" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="635" y="66" width="100" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="180" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="310" y1="88" x2="335" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="465" y1="88" x2="490" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="610" y1="88" x2="635" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">操作码 IR</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">指令类型</text>
<text class="ts" x="245" y="79" text-anchor="middle" dominant-baseline="middle">节拍/时序</text>
<text class="ts" x="245" y="98" text-anchor="middle" dominant-baseline="middle">当前阶段</text>
<text class="ts" x="400" y="79" text-anchor="middle" dominant-baseline="middle">控制器</text>
<text class="ts" x="400" y="98" text-anchor="middle" dominant-baseline="middle">硬布线/微程序</text>
<text class="ts" x="550" y="79" text-anchor="middle" dominant-baseline="middle">控制信号</text>
<text class="ts" x="550" y="98" text-anchor="middle" dominant-baseline="middle">读写/选择</text>
<text class="ts" x="685" y="79" text-anchor="middle" dominant-baseline="middle">数据通路</text>
<text class="ts" x="685" y="98" text-anchor="middle" dominant-baseline="middle">执行动作</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">硬布线重速度 · 微程序重灵活</text>
</svg>
<figcaption>图 2：控制器把指令与时序翻译成控制信号</figcaption>
</figure>

## 二、硬布线控制器

用逻辑门/PLA 实现：`控制信号 = f(操作码, 节拍, 状态)`。

优点：速度快；缺点：指令或时序改动要重新设计电路。适合指令少且规整的 RISC。

## 三、微程序控制器

每条机器指令对应一段微程序，由若干微指令组成；微指令给出一组控制信号与下一条微指令地址。

```text
取指微程序（公共）→ 按 opcode 转入对应微程序 → 执行完回到取指
```

优点：规整、易扩展、便于修改；缺点：多一次微指令访存，速度较慢。

## 四、对比

| 维度 | 硬布线 | 微程序 |
| --- | --- | --- |
| 速度 | 快 | 较慢 |
| 灵活性 | 差 | 好 |
| 适用 | RISC/简单指令 | CISC/复杂指令 |
| 实现 | 组合逻辑 | 控制存储器 |

## 例子：微程序执行流程

取指阶段的微程序大致是这样四条微指令：

```text
微地址  微操作                            下地址
 0      MAR ← PC, Read                    1
 1      MDR ← M, PC ← PC + 4              2
 2      IR ← MDR                          3
 3      根据 IR 操作码跳到对应的微程序入口   （多路分支）
```

算一下控制存储器要多大：

```text
指令集 100 条，平均每条 6 条微指令  →  约 600 条微指令
加上取指、中断等公共段            →  约 640 条
微指令宽度（水平型）              →  约 80 位
控制存储器 = 640 × 80 bit ≈ 6.4 KB
```

对照硬布线实现：同样的控制逻辑用组合电路做，面积更小、延迟更短（不用查表），但**改一条指令的行为要重新设计电路**。

| | 微程序 | 硬布线 |
| --- | --- | --- |
| 速度 | 慢（多一次查表） | 快 |
| 面积 | 控存占地方 | 小 |
| 可改性 | **改表就行** | 要重新流片 |
| 适合 | 指令复杂、种类多 | 指令简单、追求速度 |

第三行是微程序至今没有消失的原因：**x86 的微码可以在开机时由 BIOS 更新**，这让芯片出厂后仍能修复某些指令级的缺陷——近年几次著名的处理器漏洞，缓解措施就是通过微码更新下发的。

## 深化：微指令与机器指令

- 微指令是硬件内部概念，对程序员不可见。
- 一条机器指令通常对应多条微指令。
- 微程序放在控制存储器（ROM）中。

> [!TIP] 考试怎么考
> 常考两种控制器对比、微指令格式（水平型/垂直型）与取指微程序的公共性。

## 进阶：水平型与垂直型微指令

同一组控制信号，两种编码方式，是典型的空间换时间：

<figure class="fig">
<svg viewBox="0 0 760 262" class="dg" role="img" aria-label="图 3：水平型与垂直型微指令的编码方式对比">
<text class="th" x="380" y="28" text-anchor="middle">同一组控制信号，两种编码方式</text>
<text class="ts" x="24" y="80" dominant-baseline="middle">水平型</text>
<rect class="b1" x="100" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="152" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="204" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="256" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="308" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="360" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="412" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="464" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="516" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="568" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="620" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="672" y="66" width="48" height="28" rx="4"/>
<text class="ts" x="380" y="110" text-anchor="middle">每一位直接对应一个控制信号，并行度高，但指令很宽</text>
<text class="ts" x="24" y="146" dominant-baseline="middle">垂直型</text>
<rect class="b2" x="100" y="132" width="180" height="28" rx="4"/>
<text class="ts" x="190" y="146" text-anchor="middle" dominant-baseline="middle">字段 1 编码</text>
<rect class="b2" x="290" y="132" width="180" height="28" rx="4"/>
<text class="ts" x="380" y="146" text-anchor="middle" dominant-baseline="middle">字段 2 编码</text>
<rect class="b2" x="480" y="132" width="180" height="28" rx="4"/>
<text class="ts" x="570" y="146" text-anchor="middle" dominant-baseline="middle">字段 3 编码</text>
<text class="ts" x="380" y="176" text-anchor="middle">字段编码过，要再译码一次，指令短但多一级延迟</text>
<text class="ta" x="380" y="206" text-anchor="middle">水平型省时间花面积，垂直型省面积花时间</text>
<rect class="bg" x="40" y="220" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="237" text-anchor="middle" dominant-baseline="middle">现代处理器两者都用：常用指令走硬布线，复杂指令走微程序</text>
</svg>
<figcaption>图 3：这是一道纯粹的编码题——用宽度换译码延迟</figcaption>
</figure>

具体的数量级：同一套 80 个控制信号，水平型微指令就是 80 位；垂直型把互斥的信号分组编码（比如 8 个互斥的 ALU 操作只用 3 位表示），整条压到 20 位左右，**控制存储器缩到四分之一**，但每次取出来要多一级译码器的延迟。

现实中的处理器很少二选一，而是**混合**：

- 简单指令（算术、逻辑、分支）走硬布线，一个周期出控制信号，不查表。
- 复杂指令（串操作、某些系统指令）走微程序，慢一点但省面积、可更新。
- 两者的分界线随着工艺进步在移动——晶体管越便宜，走硬布线的比例越高。

所以「微程序 vs 硬布线」在今天不是一道选择题，而是**一条分界线画在哪**的问题。

## 常见坑

1. 把微指令当机器指令
2. 认为硬布线更容易修改
3. 忽略时序信号输入
4. 认为现代 CPU 只用一种控制器
5. 混淆控制存储器与主存

## 自测题

> [!QUESTION] 控制器的输入与输出分别是什么？
> 输入是操作码、节拍、状态标志与中断请求；输出是各类控制信号。

> [!QUESTION] 硬布线控制器的优缺点是什么？
> 速度快，但设计与修改困难，适合指令规整的 RISC。

> [!QUESTION] 微程序控制器的优点是什么？
> 规整、易扩展、易修改；一条机器指令由多条微指令解释执行。

> [!QUESTION] 微指令对程序员可见吗？
> 不可见。微指令属于硬件控制层，机器指令才是程序员接口。
