---
level: 进阶
tags: [浮点数, IEEE754, 阶码, 尾数, 规格化]
summary: 浮点数的科学计数法表示、IEEE 754 单双精度格式、规格化、范围与精度以及舍入误差。
---

# 浮点数与 IEEE 754

> [!ABSTRACT] 一句话版本
> - 浮点数把数表示为 `N = M × 2^E`，M 是尾数，E 是阶码；类似十进制科学计数法。
> - IEEE 754 单精度 32 位：1 符号位 + 8 阶码位 + 23 尾数位；阶码用移码，尾数隐含最高位 1。
> - 浮点能表示很大范围，但精度有限且运算不满足结合律。

## 一、浮点格式

```text
单精度：| S(1) | E(8) | M(23) |
双精度：| S(1) | E(11) | M(52) |
```

规格化数真值：`(-1)^S × 1.M × 2^(E - bias)`

单精度 bias=127，双精度 bias=1023。

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：IEEE 754 单精度的位布局与一个具体数值的拆解">
<text class="th" x="380" y="34" text-anchor="middle">IEEE 754 单精度：1 + 8 + 23</text>
<rect class="b4" x="60" y="70" width="60" height="40" rx="8"/>
<text class="tb" x="90" y="90" text-anchor="middle" dominant-baseline="middle">S</text>
<text class="ts" x="90" y="124" text-anchor="middle">1 位</text>
<rect class="b3" x="125" y="70" width="180" height="40" rx="8"/>
<text class="tb" x="215" y="90" text-anchor="middle" dominant-baseline="middle">E 阶码</text>
<text class="ts" x="215" y="124" text-anchor="middle">8 位 · 偏移 127</text>
<rect class="b2" x="310" y="70" width="390" height="40" rx="8"/>
<text class="tb" x="505" y="90" text-anchor="middle" dominant-baseline="middle">M 尾数</text>
<text class="ts" x="505" y="124" text-anchor="middle">23 位 · 隐含前导 1</text>
<text class="tm" x="380" y="156" text-anchor="middle">(-1)^S × 1.M × 2^(E-127)</text>
<rect class="bg" x="60" y="172" width="640" height="56" rx="9"/>
<text class="tm" x="380" y="192" text-anchor="middle" dominant-baseline="middle">-6.5 = -1.101 × 2^2</text>
<text class="tm" x="380" y="214" text-anchor="middle" dominant-baseline="middle">S=1  E=2+127=129=10000001  M=1010...0</text>
</svg>
<figcaption>图 2：阶码存的是加了偏移的值，不是真实指数</figcaption>
</figure>

**阶码存的是"加了偏移之后"的值，不是真实指数。** 用偏移而不是补码，是为了让浮点数可以直接按无符号整数比较大小——这对硬件排序和比较电路是实打实的简化。

所以看到阶码字段是 `10000001`（129）时，真实指数是 `129 - 127 = 2`。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：IEEE 754 三段字段共同决定浮点数值">
<text class="ts" x="380" y="24" text-anchor="middle">阶码管范围，尾数管精度</text>
<rect class="b1" x="25" y="68" width="150" height="46" rx="9"/>
<rect class="b2" x="205" y="68" width="150" height="46" rx="9"/>
<rect class="b3" x="385" y="68" width="150" height="46" rx="9"/>
<rect class="b5" x="565" y="68" width="170" height="46" rx="9"/>
<line class="l" x1="175" y1="91" x2="205" y2="91" marker-end="url(#arr)"/>
<line class="l" x1="355" y1="91" x2="385" y2="91" marker-end="url(#arr)"/>
<line class="l" x1="535" y1="91" x2="565" y2="91" marker-end="url(#arr)"/>
<text class="ts" x="100" y="82" text-anchor="middle" dominant-baseline="middle">符号位 S</text>
<text class="ts" x="100" y="101" text-anchor="middle" dominant-baseline="middle">正负</text>
<text class="ts" x="280" y="82" text-anchor="middle" dominant-baseline="middle">阶码 E</text>
<text class="ts" x="280" y="101" text-anchor="middle" dominant-baseline="middle">移码表示范围</text>
<text class="ts" x="460" y="82" text-anchor="middle" dominant-baseline="middle">尾数 M</text>
<text class="ts" x="460" y="101" text-anchor="middle" dominant-baseline="middle">隐含最高 1</text>
<text class="ts" x="650" y="82" text-anchor="middle" dominant-baseline="middle">真值</text>
<text class="ts" x="650" y="101" text-anchor="middle" dominant-baseline="middle">(-1)^S×1.M×2^(E-bias)</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">单精度 bias=127 · 尾数隐含 1 · 浮点不满足结合律</text>
</svg>
<figcaption>图 1：IEEE 754 三段字段共同决定浮点数值</figcaption>
</figure>

## 二、规格化

尾数最高有效位必须是 1，且被隐含不存储。例：`1.01₂ × 2^3` 只存尾数 `01...0`。

> [!NOTE] 为什么隐含 1
> 规格化二进制尾数整数位恒为 1，省下一位等于多一位精度。

## 三、范围与精度

- 单精度最大阶码 127，最小 -126（非规格数另算）；
- 有效十进制精度约 7 位（23 位尾数）；
- 双精度约 15～16 位。

阶码决定范围，尾数决定精度。

## 四、特殊值与误差

| E 全 0 | M 全 0 → ±0；否则非规格数 |
| E 全 1 | M 全 0 → ±∞；否则 NaN |

舍入方式：就近舍入（默认）、向 0、向 +∞、向 -∞。

由于精度有限：`(0.1 + 0.2) != 0.3` 在二进制浮点里是正常现象。

## 例子：手算一个单精度数

```text
已知 bits = 0x40400000 = 0100 0000 0100 0000 0000 0000 0000 0000
S = 0
E = 1000 0000₂ = 128 → e = 128 - 127 = 1
M = 1000000...₂ → 1.M = 1.1₂ = 1.5

真值 = (-1)^0 × 1.5 × 2^1 = 3.0
```

## 深化：浮点比较要小心

- 不要用相等直接比较两个浮点计算结果，应设置误差阈值。
- 大数加小数可能被舍入掉，导致「加了等于没加」。
- 累加顺序不同结果可能不同，并行规约尤其明显。

> [!TIP] 精度需求决定类型
> 金融计算用十进制或定点；科学计算用浮点并分析误差。

## 进阶：浮点运算的流水线代价

浮点加减法要比定点复杂得多：对阶 → 尾数运算 → 规格化 → 舍入。

- 对阶时小阶向大阶对齐，尾数右移可能丢失低位；
- 结果可能需要左规或右规；
- 现代 CPU 用独立 FPU 流水线，延迟与吞吐不同于整数部件。

理解这些步骤能解释为什么浮点指令 CPI 通常更高。

## 常见坑

1. 把阶码当原码直接算
2. 忘记隐含的 1
3. 用浮点做精确金额比较
4. 认为尾数位数决定范围
5. 忽略非规格数和 NaN

## 自测题

> [!QUESTION] IEEE 754 单精度格式是什么？
> 1 位符号、8 位阶码、23 位尾数；阶码偏置 127，尾数隐含最高位 1。

> [!QUESTION] 规格化浮点真值公式是什么？
> (-1)^S × 1.M × 2^(E-bias)。

> [!QUESTION] 阶码与尾数分别决定什么？
> 阶码决定表示范围，尾数决定精度。

> [!QUESTION] 为什么 0.1+0.2 不等于 0.3？
> 十进制小数无法精确表示为有限二进制浮点，运算会发生舍入误差。
