---
level: 基础
tags: [冯诺依曼, 性能指标, 吞吐量, CPI, Amdahl]
summary: 冯诺依曼结构的五大部件与存储程序思想，以及 MIPS、CPI、吞吐量、加速比等性能指标的计算。
---

# 冯诺依曼结构与性能指标

> [!ABSTRACT] 一句话版本
> - 冯诺依曼结构的核心是**存储程序**：指令和数据都以二进制存放在存储器中，按顺序自动执行。
> - 五大部件：运算器、控制器、存储器、输入设备、输出设备；现代 CPU 把运算器与控制器集成。
> - 性能指标要区分「速度」与「能力」：延迟看单次，吞吐看单位时间总量。

## 一、五大部件与信息流

```text
输入设备 → 存储器 ←→ CPU（运算器+控制器） → 输出设备
```

指令与数据同存于存储器，CPU 按程序计数器（PC）取指执行。这就是存储程序原理。

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 1：五大部件，实线为数据流，虚线为控制流">
<text class="th" x="380" y="34" text-anchor="middle">五大部件：数据流与控制流</text>
<rect class="b1" x="40" y="110" width="120" height="46" rx="9"/>
<text class="tb" x="100" y="133" text-anchor="middle" dominant-baseline="middle">输入设备</text>
<line class="l" x1="160" y1="133" x2="210" y2="133" marker-end="url(#arr)"/>
<rect class="b2" x="210" y="110" width="150" height="46" rx="9"/>
<text class="tb" x="285" y="126" text-anchor="middle" dominant-baseline="middle">存储器</text>
<text class="ts" x="285" y="146" text-anchor="middle" dominant-baseline="middle">指令 + 数据</text>
<rect class="b3" x="410" y="66" width="150" height="40" rx="8"/>
<text class="ts" x="485" y="86" text-anchor="middle" dominant-baseline="middle">控制器 · 发信号</text>
<rect class="b3" x="410" y="130" width="150" height="40" rx="8"/>
<text class="ts" x="485" y="150" text-anchor="middle" dominant-baseline="middle">运算器 ALU</text>
<line class="l" x1="360" y1="140" x2="410" y2="150" marker-end="url(#arr)"/>
<line class="ld" x1="430" y1="106" x2="370" y2="124"/>
<line class="ld" x1="485" y1="106" x2="485" y2="130"/>
<line class="l" x1="560" y1="145" x2="610" y2="133" marker-end="url(#arr)"/>
<rect class="b1" x="610" y="110" width="120" height="46" rx="9"/>
<text class="tb" x="670" y="133" text-anchor="middle" dominant-baseline="middle">输出设备</text>
<line class="l" x1="60" y1="196" x2="100" y2="196"/>
<text class="ts" x="110" y="200" dominant-baseline="middle">数据流</text>
<line class="ld" x1="210" y1="196" x2="250" y2="196"/>
<text class="ts" x="260" y="200" dominant-baseline="middle">控制流</text>
<rect class="bg" x="40" y="212" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="228" text-anchor="middle" dominant-baseline="middle">指令和数据同存于存储器，靠 PC 决定取哪条——这就是存储程序</text>
</svg>
<figcaption>图 1：控制器不搬数据，它只发信号指挥别人搬</figcaption>
</figure>

图里的实线是**数据流**，虚线是**控制流**——这两条线分开看，很多疑惑会自然消失：控制器自己不搬数据，它只发信号指挥运算器和存储器动作。

「指令和数据同存」带来的直接后果是：**计算机无法从内容上区分指令和数据**，靠的是 PC 指向哪里就把哪里当指令。这既是通用性的来源，也是缓冲区溢出攻击能成立的根源。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：冯诺依曼五大部件，指令与数据同存于存储器">
<text class="ts" x="380" y="24" text-anchor="middle">存储程序 + 程序控制</text>
<rect class="b1" x="25" y="66" width="120" height="44" rx="9"/>
<rect class="b2" x="170" y="66" width="120" height="44" rx="9"/>
<rect class="b3" x="315" y="66" width="120" height="44" rx="9"/>
<rect class="b5" x="460" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="605" y="66" width="130" height="44" rx="9"/>
<line class="l" x1="145" y1="88" x2="170" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="290" y1="88" x2="315" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="435" y1="88" x2="460" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="580" y1="88" x2="605" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="85" y="79" text-anchor="middle" dominant-baseline="middle">输入设备</text>
<text class="ts" x="85" y="98" text-anchor="middle" dominant-baseline="middle">送入数据</text>
<text class="ts" x="230" y="79" text-anchor="middle" dominant-baseline="middle">存储器</text>
<text class="ts" x="230" y="98" text-anchor="middle" dominant-baseline="middle">指令+数据</text>
<text class="ts" x="375" y="79" text-anchor="middle" dominant-baseline="middle">运算器</text>
<text class="ts" x="375" y="98" text-anchor="middle" dominant-baseline="middle">算术逻辑</text>
<text class="ts" x="520" y="79" text-anchor="middle" dominant-baseline="middle">控制器</text>
<text class="ts" x="520" y="98" text-anchor="middle" dominant-baseline="middle">取指译码</text>
<text class="ts" x="670" y="79" text-anchor="middle" dominant-baseline="middle">输出设备</text>
<text class="ts" x="670" y="98" text-anchor="middle" dominant-baseline="middle">结果呈现</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">性能 = f / CPI × 指令数，不能只看主频</text>
</svg>
<figcaption>图 2：冯诺依曼五大部件，指令与数据同存于存储器</figcaption>
</figure>

## 二、基本性能指标

| 指标 | 公式 | 含义 |
| --- | --- | --- |
| 时钟周期 T | 1/f | 一个时钟周期时长 |
| 主频 f | 1/T | 每秒时钟周期数 |
| CPI | 时钟周期数 / 指令数 | 每条指令平均周期数 |
| MIPS | f / (CPI × 10⁶) | 每秒百万条指令 |
| 吞吐率 | 任务数 / 总时间 | 单位时间完成任务数 |

## 三、Amdahl 定律

```text
加速比 = 1 / [(1 - Fe) + Fe / Se]
```

Fe 是可改进部分占比，Se 是该部分加速倍数。

> [!TIP] 结论比计算更重要
> 即使某部分加速 100 倍，整体加速也受不可改进部分限制。优化要抓占比大的瓶颈。

## 四、常见误区

- 主频高不等于性能好：CPI 与指令数同样重要；
- MIPS 不能跨 ISA 直接比较；
- 吞吐率提升可能以延迟增加为代价（流水线批处理）。

## 例子：算一次性能

一个程序 10 亿条指令，CPI 1.5，主频 3 GHz：

```text
CPU 时间 = 指令数 × CPI ÷ 主频
         = 1e9 × 1.5 ÷ 3e9
         = 0.5 秒
```

三个因子分别由谁决定，这才是公式真正有用的地方：

| 因子 | 谁决定 | 怎么改 |
| --- | --- | --- |
| 指令数 | 算法、编译器、指令集 | 换算法、开优化、用更强的指令 |
| CPI | 微架构 | 流水线、Cache、分支预测 |
| 主频 | 工艺、电路设计 | 换工艺、加深流水线 |

**关键是它们互相制约**，所以不能只盯一个：

```text
RISC：指令简单 → CPI 降到接近 1，但指令数上升三成
深流水：主频能提一倍，但分支惩罚变大 → CPI 上升
编译器优化：指令数降两成，但可能让 Cache 局部性变差 → CPI 上升
```

举个具体的：把流水线从 10 段加深到 20 段，主频从 2 GHz 提到 3.5 GHz（涨 75%），但 CPI 从 1.2 升到 1.5（涨 25%）。

```text
原来 = 1e9 × 1.2 ÷ 2.0e9 = 0.60 秒
现在 = 1e9 × 1.5 ÷ 3.5e9 = 0.43 秒    快了 28%
```

**主频涨 75%，实际只快 28%。** 这就是为什么「主频越高越快」是个很不可靠的判断——它只是三个因子中的一个。

## 深化：主频不是唯一指标

- 相同程序在不同 ISA 上指令数不同，MIPS 不可直接比。
- 流水线提高吞吐但可能增加单条指令延迟。
- Amdahl 提醒我们：优化占比小的部分收益有限。

> [!TIP] 背公式前先理解含义
> CPI 是平均值，受指令 mix、Cache 命中率与流水线停顿影响。

## 进阶：性能评价的层次

MIPS（每秒百万条指令）看起来是个性能指标，但它有个致命问题：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：MIPS 数值更高的机器实际执行同一程序反而更慢">
<text class="th" x="380" y="28" text-anchor="middle">MIPS 高，不等于跑得快</text>
<rect class="bg" x="30" y="52" width="330" height="140" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">A 机</text>
<text class="ts" x="195" y="102" text-anchor="middle">主频 2 GHz，CPI 1.0</text>
<text class="ts" x="195" y="126" text-anchor="middle">MIPS = 2000</text>
<text class="ts" x="195" y="150" text-anchor="middle">但这段程序要 20 亿条指令</text>
<text class="ta" x="195" y="176" text-anchor="middle">耗时 1.0 秒</text>
<rect class="bg" x="400" y="52" width="330" height="140" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">B 机</text>
<text class="ts" x="565" y="102" text-anchor="middle">主频 2 GHz，CPI 4.0</text>
<text class="ts" x="565" y="126" text-anchor="middle">MIPS = 500</text>
<text class="ts" x="565" y="150" text-anchor="middle">但这段程序只要 2 亿条指令</text>
<text class="ta" x="565" y="176" text-anchor="middle">耗时 0.4 秒</text>
<text class="ta" x="380" y="216" text-anchor="middle">MIPS 差了四倍，实际 B 机快一倍半</text>
<rect class="bg" x="40" y="230" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="247" text-anchor="middle" dominant-baseline="middle">因为「一条指令」在两个指令集里不是同一个工作量</text>
</svg>
<figcaption>图 3：指令数不可比时，每秒多少条指令就没有意义</figcaption>
</figure>

性能指标按可靠性排，从低到高是这样：

| 指标 | 可比性 | 问题 |
| --- | --- | --- |
| 主频 | 最差 | 只是三因子之一 |
| MIPS | 差 | 跨指令集完全不可比 |
| MFLOPS | 中 | 只对浮点密集程序有意义 |
| 基准测试分数 | 较好 | 取决于测试集是否代表你的负载 |
| **跑你自己的程序** | **最好** | 没有可比性问题，但只对你有效 |

**最后一行才是唯一可靠的办法。** 前面几个的价值在于「在没法跑真实程序时提供一个粗略参照」，而不是「用来下结论」。

这和前面讲 Amdahl 定律是同一件事的两面：Amdahl 说「优化不可改进的部分没用」，这里说「指标测不到你关心的部分也没用」——**都在提醒先搞清楚时间实际花在哪**。

## 常见坑

1. 认为主频越高性能越好
2. 跨架构比较 MIPS
3. 忽略不可加速部分
4. 把吞吐率与延迟混用
5. 混淆时钟周期与主频

## 自测题

> [!QUESTION] 冯诺依曼结构的核心思想是什么？
> 存储程序：指令和数据都以二进制存入存储器，CPU 按 PC 顺序取指执行。

> [!QUESTION] CPI 的含义是什么？
> 每条指令平均消耗的时钟周期数，等于总时钟周期数除以指令数。

> [!QUESTION] Amdahl 定律说明什么？
> 整体加速受不可改进部分限制；应优先优化占比大的瓶颈。

> [!QUESTION] 为什么 MIPS 不能跨 ISA 直接比较？
> 不同 ISA 的指令功能与数量不同，同样任务需要的指令数差异很大。
