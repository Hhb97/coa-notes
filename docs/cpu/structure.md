---
level: 进阶
tags: [CPU结构, 寄存器, 数据通路, ALU, 控制器]
summary: CPU 的运算器、控制器与寄存器组织，理解用户可见寄存器与控制状态寄存器的区别。
---

# CPU 结构与寄存器组织

> [!ABSTRACT] 一句话版本
> - CPU = 运算器 + 控制器 + 寄存器组 + 内部总线。
> - 寄存器分用户可见（通用寄存器、PC、PSW）与控制状态寄存器（IR、MAR、MDR）。
> - 数据通路决定数据怎么流动，控制器决定何时流动。

## 一、主要功能

- **指令控制**：取指、译码、决定下一条指令；
- **操作控制**：产生控制信号；
- **时间控制**：时序与节拍；
- **数据加工**：ALU 执行算术逻辑运算；
- **中断处理**：异常与外部事件响应。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：CPU 主要组成，控制器与数据通路协同工作">
<text class="ts" x="380" y="24" text-anchor="middle">CPU 不只做计算，还要控制时序</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="180" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="335" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="490" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="635" y="66" width="100" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="180" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="310" y1="88" x2="335" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="465" y1="88" x2="490" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="610" y1="88" x2="635" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">PC/IR</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">取指控制</text>
<text class="ts" x="245" y="79" text-anchor="middle" dominant-baseline="middle">控制器</text>
<text class="ts" x="245" y="98" text-anchor="middle" dominant-baseline="middle">译码/时序</text>
<text class="ts" x="400" y="79" text-anchor="middle" dominant-baseline="middle">寄存器组</text>
<text class="ts" x="400" y="98" text-anchor="middle" dominant-baseline="middle">通用/状态</text>
<text class="ts" x="550" y="79" text-anchor="middle" dominant-baseline="middle">ALU</text>
<text class="ts" x="550" y="98" text-anchor="middle" dominant-baseline="middle">算术逻辑</text>
<text class="ts" x="685" y="79" text-anchor="middle" dominant-baseline="middle">内部总线</text>
<text class="ts" x="685" y="98" text-anchor="middle" dominant-baseline="middle">数据传送</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">PC/IR/MAR/MDR 各司其职 · PSW 记录状态</text>
</svg>
<figcaption>图 1：CPU 主要组成，控制器与数据通路协同工作</figcaption>
</figure>

## 二、关键寄存器

| 寄存器 | 作用 |
| --- | --- |
| PC | 下一条指令地址 |
| IR | 当前指令 |
| MAR | 主存地址 |
| MDR | 主存数据缓冲 |
| ACC | 累加器 |
| PSW | 状态标志（Z/C/V/N） |

> [!NOTE] 可见与不可见
> 通用寄存器与 PC 对程序员可见；MAR/MDR/IR 属于微架构内部。

## 三、ALU 与状态位

ALU 完成加减与逻辑运算，并输出标志：零 Z、进位 C、溢出 V、符号 N。

标志位供条件跳转使用，也用于多精度运算。

## 四、单总线与多总线

单总线结构简单但同一时刻只能传一路数据；多总线可并行传输不同数据，提高吞吐但硬件复杂。

## 例子：一次加法中的寄存器

```text
ADD R1, R2, R3
1. PC → MAR，访存取指 → MDR → IR，PC+1
2. IR 译码，选 R2/R3 → ALU
3. ALU 结果 → R1，同时更新 PSW
```

## 深化：状态位的用途

- C 用于无符号溢出与多字长加法；
- V 用于有符号溢出；
- Z/N 用于条件分支；
- 中断返回时要恢复 PSW。

> [!TIP] 不要死记寄存器数量
> 不同 ISA 寄存器数量不同，理解每类寄存器的职责更重要。

## 进阶：用户可见状态的切换

中断或函数调用时，需要保存用户可见寄存器（上下文）。操作系统把上下文保存在进程控制块或栈中。

寄存器窗口（SPARC）与 Caller/Callee saved 约定（ARM/RISC-V）都是减少保存开销的设计。理解这一点能把组成原理与操作系统中的上下文切换联系起来。

## 常见坑

1. 把 MAR/MDR 当成程序员可见寄存器
2. 混淆 C 与 V 的含义
3. 认为 ALU 只做算术
4. 忽略控制器时序作用
5. 单总线当多总线分析并行

## 自测题

> [!QUESTION] CPU 的主要功能有哪些？
> 指令控制、操作控制、时间控制、数据加工与中断处理。

> [!QUESTION] PC 与 IR 分别保存什么？
> PC 保存下一条指令地址；IR 保存当前正在执行的指令。

> [!QUESTION] PSW 中的 C 与 V 有何区别？
> C 表示无符号运算进位/借位，V 表示有符号运算溢出。

> [!QUESTION] MAR 与 MDR 的作用是什么？
> MAR 保存要访问的主存地址，MDR 暂存从主存读出或写入主存的数据。
