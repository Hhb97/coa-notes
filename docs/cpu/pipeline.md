---
level: 进阶
tags: [流水线, 吞吐率, 加速比, 时空图]
summary: 指令流水线的并行思想、时空图、吞吐率与加速比计算，以及理想流水线的性能上限。
---

# 指令流水线

> [!ABSTRACT] 一句话版本
> - 流水线把指令执行拆成多个阶段，让多条指令在不同阶段重叠执行。
> - 流水线不缩短单条指令延迟，但显著提高单位时间吞吐率。
> - 理想情况下，k 段流水线处理 n 条指令需 `k + n - 1` 个时钟周期。

## 一、基本公式

```text
总周期数 = k + (n - 1)      （k 段，n 条指令）
吞吐率 TP = n / [ (k + n - 1) × T ]
加速比 S = 非流水时间 / 流水时间 = n×k / (k+n-1)
效率 E = S / k
```

当 n 很大时，加速比趋近 k，吞吐率趋近 `1/T`。

<figure class="fig">
<svg viewBox="0 0 760 274" class="dg" role="img" aria-label="图 2：五条指令在五段流水线上的时空图">
<text class="th" x="380" y="34" text-anchor="middle">时空图：5 条指令，9 个周期跑完</text>
<text class="ts" x="160" y="62" text-anchor="middle">1</text>
<text class="ts" x="220" y="62" text-anchor="middle">2</text>
<text class="ts" x="280" y="62" text-anchor="middle">3</text>
<text class="ts" x="340" y="62" text-anchor="middle">4</text>
<text class="ts" x="400" y="62" text-anchor="middle">5</text>
<text class="ts" x="460" y="62" text-anchor="middle">6</text>
<text class="ts" x="520" y="62" text-anchor="middle">7</text>
<text class="ts" x="580" y="62" text-anchor="middle">8</text>
<text class="ts" x="640" y="62" text-anchor="middle">9</text>
<text class="ts" x="40" y="84" dominant-baseline="middle">I1</text>
<rect class="b1" x="130" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="160" y="84" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="190" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="220" y="84" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="250" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="280" y="84" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="310" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="340" y="84" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="370" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="84" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="40" y="116" dominant-baseline="middle">I2</text>
<rect class="b1" x="190" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="220" y="116" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="250" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="280" y="116" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="310" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="340" y="116" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="370" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="116" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="430" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="460" y="116" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="40" y="148" dominant-baseline="middle">I3</text>
<rect class="b1" x="250" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="280" y="148" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="310" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="340" y="148" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="370" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="148" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="430" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="460" y="148" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="490" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="520" y="148" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="40" y="180" dominant-baseline="middle">I4</text>
<rect class="b1" x="310" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="340" y="180" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="370" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="180" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="430" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="460" y="180" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="490" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="520" y="180" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="550" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="580" y="180" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="40" y="212" dominant-baseline="middle">I5</text>
<rect class="b1" x="370" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="212" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="430" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="460" y="212" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="490" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="520" y="212" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="550" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="580" y="212" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="610" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="640" y="212" text-anchor="middle" dominant-baseline="middle">WB</text>
<rect class="bg" x="40" y="236" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="250" text-anchor="middle" dominant-baseline="middle">前 4 个周期在填充，后 4 个在排空，中间才是满负荷</text>
</svg>
<figcaption>图 2：总周期数 = k + (n-1)，图里就是 5 + 4 = 9</figcaption>
</figure>

时空图把公式里的 `k + (n-1)` 变得一目了然：图中 5 段流水线跑 5 条指令，总共 `5 + 4 = 9` 个周期。

**前 4 个周期在填充、后 4 个在排空**，只有中间几个周期是五个阶段都在干活的满负荷状态。这正是"n 要足够大加速比才接近 k"的直观原因——指令越少，填充排空的开销占比越高。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：五级流水线，多条指令在不同阶段同时推进">
<text class="ts" x="380" y="24" text-anchor="middle">流水线提高吞吐，不缩短单条延迟</text>
<rect class="b1" x="25" y="66" width="120" height="44" rx="9"/>
<rect class="b2" x="170" y="66" width="120" height="44" rx="9"/>
<rect class="b3" x="315" y="66" width="120" height="44" rx="9"/>
<rect class="b5" x="460" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="605" y="66" width="130" height="44" rx="9"/>
<line class="l" x1="145" y1="88" x2="170" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="290" y1="88" x2="315" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="435" y1="88" x2="460" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="580" y1="88" x2="605" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="85" y="79" text-anchor="middle" dominant-baseline="middle">IF</text>
<text class="ts" x="85" y="98" text-anchor="middle" dominant-baseline="middle">取指</text>
<text class="ts" x="230" y="79" text-anchor="middle" dominant-baseline="middle">ID</text>
<text class="ts" x="230" y="98" text-anchor="middle" dominant-baseline="middle">译码</text>
<text class="ts" x="375" y="79" text-anchor="middle" dominant-baseline="middle">EX</text>
<text class="ts" x="375" y="98" text-anchor="middle" dominant-baseline="middle">执行</text>
<text class="ts" x="520" y="79" text-anchor="middle" dominant-baseline="middle">MEM</text>
<text class="ts" x="520" y="98" text-anchor="middle" dominant-baseline="middle">访存</text>
<text class="ts" x="670" y="79" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="670" y="98" text-anchor="middle" dominant-baseline="middle">写回</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">周期数 = k + n - 1 · 加速比上限为 k</text>
</svg>
<figcaption>图 1：五级流水线，多条指令在不同阶段同时推进</figcaption>
</figure>

## 二、时空图

每条指令占一行，每个阶段占一列，右移一行表示晚一个周期进入流水线。

> [!TIP] 考试画法
> 横轴为时间，纵轴为指令序号；标出每个周期各阶段处理的指令编号。

## 三、性能限制

- 最长阶段决定时钟周期；
- 流水线寄存器有额外延迟；
- 冒险导致停顿（stall），实际吞吐低于理想值；
- 填充与排空开销在小规模任务中明显。

## 四、流水线的收益条件

任务量大、各阶段耗时均衡、冒险少时流水线收益最大。

若阶段划分不均，瓶颈阶段拖慢整个时钟。

## 例子：算一次加速比

```text
5 段流水线，主频相同，非流水每条 5T，流水每周期 T
处理 100 条指令：

非流水 = 100 × 5T = 500T
流水   = (5 + 100 - 1) × T = 104T
加速比 = 500 / 104 ≈ 4.81（接近上限 5）
```

## 深化：流水线深度不是越深越好

- 段数越多，时钟可越短，但流水线寄存器开销与冒险惩罚也越大。
- 分支预测失败时，深流水线损失更多周期。
- 功耗随流水线深度上升。

> [!TIP] 区分吞吐与延迟
> “更快”可能指吞吐更高，也可能指延迟更低；题目要分清。

## 进阶：理想与真实流水线

理想公式假设每周期都有一条指令进入且无停顿。真实流水线中：

```text
实际周期数 = 理想周期数 + 冒险停顿数
```

后续 [流水线冒险](#/cpu/hazard) 讨论结构、数据和控制三类冒险，它们正是停顿的主要来源。

## 常见坑

1. 认为流水线缩短单条指令延迟
2. 忽略填充排空开销
3. 时空图阶段写反
4. 用 k×n 当流水周期数
5. 忽略冒险造成的停顿

## 自测题

> [!QUESTION] k 段流水线处理 n 条指令需要多少周期？
> 理想情况下 k + n - 1 个周期。

> [!QUESTION] 流水线加速比上限是多少？
> 当 n 远大于 k 时趋近段数 k。

> [!QUESTION] 流水线主要提升什么指标？
> 吞吐率（单位时间完成指令数），而不是单条指令延迟。

> [!QUESTION] 为什么流水线深度不能无限增加？
> 流水线寄存器开销、冒险惩罚、分支预测失败代价与功耗都会上升。
