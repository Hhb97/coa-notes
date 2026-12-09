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
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：硬布线控制器用组合逻辑算出信号，微程序控制器查微指令存储器">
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
<figcaption>图 2：一个把控制逻辑固化进电路，一个把它变成可改写的"程序"</figcaption>
</figure>

两种实现的本质差别是**控制信号从哪来**：硬布线用组合逻辑**当场算出来**，微程序从微指令存储器里**查出来**。

这决定了各自的取舍：硬布线快一拍，但指令集一改就得重新设计电路；微程序多一次微指令访存所以慢，但改指令只是改存储内容。所以 RISC（指令少而规整）多用硬布线，CISC（指令多而复杂）多用微程序。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：控制器把指令与时序翻译成控制信号">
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
<figcaption>图 1：控制器把指令与时序翻译成控制信号</figcaption>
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

```text
公共取指微程序：
  PC→MAR, Read → MDR→IR, PC+1
       ↓ 根据 IR 操作码
ADD 微程序：
  读寄存器 → ALU 加 → 写回 → 更新 PSW
       ↓
回到公共取指微程序
```

## 深化：微指令与机器指令

- 微指令是硬件内部概念，对程序员不可见。
- 一条机器指令通常对应多条微指令。
- 微程序放在控制存储器（ROM）中。

> [!TIP] 考试怎么考
> 常考两种控制器对比、微指令格式（水平型/垂直型）与取指微程序的公共性。

## 进阶：水平型与垂直型微指令

水平型微指令一位对应一个控制信号，并行度高、微程序短，但字很长；垂直型类似机器指令编码，字短但需译码、并行度低。

现代设计常采用混合编码，在控制存储容量与执行速度之间折中。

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
