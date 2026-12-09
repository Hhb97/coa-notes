---
level: 基础
tags: [数制, 二进制, 十六进制, BCD, 机器数]
summary: 二进制、八进制与十六进制转换，BCD 码与机器数表示，理解「真值」与「机器数」的区别。
---

# 数制与数据表示

> [!ABSTRACT] 一句话版本
> - 计算机内部用二进制，是因为物理器件容易实现两种稳定状态。
> - 机器数是带编码规则二进制串；真值是它代表的数值。同一真值可有不同机器数（原码/反码/补码）。
> - 十六进制是二进制的简写，一位十六进制对应 4 位二进制。

## 一、进位计数制

任意 R 进制数的值：`N = Σ dᵢ × Rⁱ`。

二进制 → 十六进制：从小数点向两侧每 4 位分组。

```text
1011 0110 1110 . 1010₂ = B6E.A₁₆
```

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：二进制按位分组直接转换为十六进制和八进制">
<text class="th" x="380" y="34" text-anchor="middle">二进制 ↔ 八进制 ↔ 十六进制：按位分组即可</text>
<text class="ts" x="40" y="88" dominant-baseline="middle">每 4 位 → 1 位十六</text>
<rect class="b1" x="170" y="70" width="150" height="36" rx="7"/>
<text class="tm" x="245" y="88" text-anchor="middle" dominant-baseline="middle">1011</text>
<text class="ta" x="245" y="124" text-anchor="middle">= B</text>
<rect class="b1" x="340" y="70" width="150" height="36" rx="7"/>
<text class="tm" x="415" y="88" text-anchor="middle" dominant-baseline="middle">0101</text>
<text class="ta" x="415" y="124" text-anchor="middle">= 5</text>
<rect class="b1" x="510" y="70" width="150" height="36" rx="7"/>
<text class="tm" x="585" y="88" text-anchor="middle" dominant-baseline="middle">1100</text>
<text class="ta" x="585" y="124" text-anchor="middle">= C</text>
<text class="ts" x="40" y="164" dominant-baseline="middle">每 3 位 → 1 位八进制</text>
<rect class="b2" x="230" y="146" width="100" height="36" rx="7"/>
<text class="tm" x="280" y="164" text-anchor="middle" dominant-baseline="middle">101</text>
<text class="ta" x="280" y="200" text-anchor="middle">= 5</text>
<rect class="b2" x="340" y="146" width="100" height="36" rx="7"/>
<text class="tm" x="390" y="164" text-anchor="middle" dominant-baseline="middle">101</text>
<text class="ta" x="390" y="200" text-anchor="middle">= 5</text>
<rect class="b2" x="450" y="146" width="100" height="36" rx="7"/>
<text class="tm" x="500" y="164" text-anchor="middle" dominant-baseline="middle">011</text>
<text class="ta" x="500" y="200" text-anchor="middle">= 3</text>
<rect class="b2" x="560" y="146" width="100" height="36" rx="7"/>
<text class="tm" x="610" y="164" text-anchor="middle" dominant-baseline="middle">100</text>
<text class="ta" x="610" y="200" text-anchor="middle">= 4</text>
<rect class="bg" x="40" y="212" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="227" text-anchor="middle" dominant-baseline="middle">不用过十进制中转，因为 8 和 16 都是 2 的幂</text>
</svg>
<figcaption>图 2：分组从低位开始，不够位数在高位补 0</figcaption>
</figure>

**能直接分组，是因为 8 = 2³、16 = 2⁴ 都是 2 的幂**：每 3 位恰好对应 1 位八进制，每 4 位恰好对应 1 位十六进制，完全不用过十进制中转。

> [!TIP] 分组要从小数点开始向两侧数
> 整数部分从右往左分，小数部分从左往右分，不够位数在**外侧**补 0。从左往右一路分下去是最常见的错法。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：真值经编码规则变成机器数，硬件按编码规则运算">
<text class="ts" x="380" y="24" text-anchor="middle">机器数 ≠ 真值</text>
<rect class="b1" x="25" y="68" width="140" height="46" rx="9"/>
<rect class="b2" x="195" y="68" width="140" height="46" rx="9"/>
<rect class="b3" x="365" y="68" width="140" height="46" rx="9"/>
<rect class="b5" x="535" y="68" width="200" height="46" rx="9"/>
<line class="l" x1="165" y1="91" x2="195" y2="91" marker-end="url(#arr)"/>
<line class="l" x1="335" y1="91" x2="365" y2="91" marker-end="url(#arr)"/>
<line class="l" x1="505" y1="91" x2="535" y2="91" marker-end="url(#arr)"/>
<text class="ts" x="95" y="82" text-anchor="middle" dominant-baseline="middle">十进制真值</text>
<text class="ts" x="95" y="101" text-anchor="middle" dominant-baseline="middle">+/- 数值</text>
<text class="ts" x="265" y="82" text-anchor="middle" dominant-baseline="middle">编码规则</text>
<text class="ts" x="265" y="101" text-anchor="middle" dominant-baseline="middle">原/反/补码</text>
<text class="ts" x="435" y="82" text-anchor="middle" dominant-baseline="middle">机器数</text>
<text class="ts" x="435" y="101" text-anchor="middle" dominant-baseline="middle">二进制串</text>
<text class="ts" x="635" y="82" text-anchor="middle" dominant-baseline="middle">硬件运算</text>
<text class="ts" x="635" y="101" text-anchor="middle" dominant-baseline="middle">按补码规则</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">十六进制是简写 · BCD 不是二进制 · 补码统一加减法</text>
</svg>
<figcaption>图 1：真值经编码规则变成机器数，硬件按编码规则运算</figcaption>
</figure>

## 二、二进制与十进制转换

- 整数部分：除 2 取余，逆序排列；
- 小数部分：乘 2 取整，顺序排列；
- 十进制小数常无法精确表示为有限二进制（如 0.1）。

## 三、BCD 码

8421 BCD 用 4 位二进制表示一位十进制：

```text
十进制 59 → 0101 1001 (BCD)
注意：不是 59 的二进制 0011 1011
```

BCD 便于十进制显示与运算，但存储效率低，运算需要修正。

## 四、机器数与真值

| 概念 | 例子 |
| --- | --- |
| 真值 | -5 |
| 原码 | 1000 0101（8 位） |
| 补码 | 1111 1011（8 位） |

> [!NOTE] 最高位是符号位
> 机器数中最高位表示符号，其余位是数值编码方式决定。

## 例子：快速换算

```text
0.625₁₀ × 2 = 1.25 → 取 1
0.25   × 2 = 0.5  → 取 0
0.5    × 2 = 1.0  → 取 1
⇒ 0.625₁₀ = 0.101₂

101101₂ = 0010 1101₂ = 0x2D
```

## 深化：0.1 为什么无法精确表示

- 二进制小数本质是按 1/2、1/4、1/8... 累加，0.1 无法有限表示。
- 这是浮点误差的根源之一，见 [浮点数](#/data/floating-point)。
- 金融计算应用十进制或定点数，不直接用二进制浮点。

> [!TIP] 写清位宽
> 同样一个数，8 位与 16 位补码完全不同；题目没给位宽时先确认。

## 进阶：定点与浮点编码的取舍

数据表示要权衡三件事：

- 表示范围（能表示多大）；
- 精度（最小间隔）；
- 硬件实现成本。

定点数范围小但运算简单，浮点数范围大但电路复杂。后续 [定点数](#/data/fixed-point) 与 [浮点数](#/data/floating-point) 分别展开。

## 常见坑

1. 把 BCD 当成普通二进制
2. 转换小数时方向搞反
3. 忽略位宽和符号位
4. 认为机器数就是真值
5. 用二进制浮点做精确金额计算

## 自测题

> [!QUESTION] 十六进制与二进制如何转换？
> 每 4 位二进制对应 1 位十六进制，从小数点向两侧分组。

> [!QUESTION] BCD 码 59 是什么？
> 0101 1001；它不同于 59 的二进制 0011 1011。

> [!QUESTION] 机器数与真值的区别是什么？
> 真值是数值本身，机器数是按某种编码规则（原码/补码等）表示的二进制串。

> [!QUESTION] 为什么 0.1 无法精确用二进制小数表示？
> 二进制小数按 2 的负幂累加，0.1 不能表示为有限位二进制，会产生循环。
