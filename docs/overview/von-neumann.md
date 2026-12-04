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
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：冯诺依曼五大部件，指令与数据同存于存储器">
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
<figcaption>图 1：冯诺依曼五大部件，指令与数据同存于存储器</figcaption>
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

```text
程序含 2×10⁸ 条指令，CPI=1.25，主频 2 GHz

CPU 时间 = 指令数 × CPI / 主频
         = 2e8 × 1.25 / 2e9 = 0.125 s

MIPS = 2e9 / (1.25 × 1e6) = 1600 MIPS
```

## 深化：主频不是唯一指标

- 相同程序在不同 ISA 上指令数不同，MIPS 不可直接比。
- 流水线提高吞吐但可能增加单条指令延迟。
- Amdahl 提醒我们：优化占比小的部分收益有限。

> [!TIP] 背公式前先理解含义
> CPI 是平均值，受指令 mix、Cache 命中率与流水线停顿影响。

## 进阶：性能评价的层次

性能可以在三个层次讨论：

- **指令级**：CPI、IPC、流水线停顿；
- **程序级**：执行时间、MIPS、MFLOPS；
- **系统级**：吞吐率、响应时间、加速比。

题目问「性能」时先看上下文。组成原理考试常在前两层，系统结构讨论更多在第三层。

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
