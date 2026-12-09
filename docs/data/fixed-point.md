---
level: 进阶
tags: [补码, 原码, 反码, 溢出, 定点运算]
summary: 定点数的原码/反码/补码表示、补码加减法与溢出判断，重点掌握机器运算与手算的对应关系。
---

# 定点数与补码运算

> [!ABSTRACT] 一句话版本
> - 现代计算机整数运算普遍用补码：加法与减法可统一用加法器完成。
> - n 位补码范围：`[-2^(n-1), 2^(n-1)-1]`；负数没有对应的原码对称范围。
> - 溢出判断看符号：同号相加结果异号即溢出；也可用最高位进位与次高位进位异或判断。

## 一、三种编码

| 编码 | 正数 | 负数 |
| --- | --- | --- |
| 原码 | 符号位 0 + 绝对值 | 符号位 1 + 绝对值 |
| 反码 | 同原码 | 原码数值位按位取反 |
| 补码 | 同原码 | 反码末位 +1 |

8 位补码：`+5 = 0000 0101`，`-5 = 1111 1011`。

<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：8 位补码数轴，负数比正数多一个">
<text class="th" x="380" y="34" text-anchor="middle">8 位补码数轴：为什么是 -128 ~ +127</text>
<text class="ts" x="150" y="100" text-anchor="middle">负数区 128 个</text>
<text class="ts" x="500" y="100" text-anchor="middle">正数区 127 个 + 零</text>
<line class="l" x1="60" y1="120" x2="720" y2="120"/>
<line class="ld" x1="60" y1="110" x2="60" y2="130"/>
<text class="tm" x="60" y="148" text-anchor="middle">-128</text>
<line class="ld" x1="240" y1="110" x2="240" y2="130"/>
<text class="tm" x="240" y="148" text-anchor="middle">-1</text>
<line class="ld" x1="300" y1="110" x2="300" y2="130"/>
<text class="tm" x="300" y="148" text-anchor="middle">0</text>
<line class="ld" x1="700" y1="110" x2="700" y2="130"/>
<text class="tm" x="700" y="148" text-anchor="middle">+127</text>
<text class="ta" x="380" y="180" text-anchor="middle">-128 没有对应的 +128，对它取反加一还是它自己</text>
<rect class="bg" x="40" y="194" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="209" text-anchor="middle" dominant-baseline="middle">补码的零只有一个，省下的那个编码给了 -128</text>
</svg>
<figcaption>图 2：原码和反码各有两个零，补码没有——多出来的编码就是这么来的</figcaption>
</figure>

数轴能解释一个经常被问到的问题：**为什么范围是 -128 ~ +127，不对称？**

因为原码和反码都有两个零（`+0` 和 `-0`），而补码只有一个。省下来的那个编码（`1000 0000`）被分给了 -128。所以 -128 是个特例——**它没有对应的正数**，对它取反加一得到的还是它自己，而 `-(-128)` 会溢出。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：从原码到补码，补码让硬件只需加法器">
<text class="ts" x="380" y="24" text-anchor="middle">补码是整数运算的工程选择</text>
<rect class="b1" x="25" y="68" width="135" height="46" rx="9"/>
<rect class="b2" x="195" y="68" width="135" height="46" rx="9"/>
<rect class="b3" x="365" y="68" width="135" height="46" rx="9"/>
<rect class="b5" x="535" y="68" width="200" height="46" rx="9"/>
<line class="l" x1="160" y1="91" x2="195" y2="91" marker-end="url(#arr)"/>
<line class="l" x1="330" y1="91" x2="365" y2="91" marker-end="url(#arr)"/>
<line class="l" x1="500" y1="91" x2="535" y2="91" marker-end="url(#arr)"/>
<text class="ts" x="92" y="82" text-anchor="middle" dominant-baseline="middle">原码</text>
<text class="ts" x="92" y="101" text-anchor="middle" dominant-baseline="middle">符号+绝对值</text>
<text class="ts" x="262" y="82" text-anchor="middle" dominant-baseline="middle">反码</text>
<text class="ts" x="262" y="101" text-anchor="middle" dominant-baseline="middle">负数取反</text>
<text class="ts" x="432" y="82" text-anchor="middle" dominant-baseline="middle">补码</text>
<text class="ts" x="432" y="101" text-anchor="middle" dominant-baseline="middle">反码+1</text>
<text class="ts" x="635" y="82" text-anchor="middle" dominant-baseline="middle">加法器</text>
<text class="ts" x="635" y="101" text-anchor="middle" dominant-baseline="middle">加减统一</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">范围 [-2^(n-1), 2^(n-1)-1] · OF 用进位异或</text>
</svg>
<figcaption>图 1：从原码到补码，补码让硬件只需加法器</figcaption>
</figure>

## 二、补码的妙处

```text
5 + (-5) = 0000 0101 + 1111 1011 = 1 0000 0000
丢弃最高进位 → 0000 0000 = 0
```

减法转换为加法：`A - B = A + (-B)补`。硬件只需要加法器与求补电路。

## 三、溢出判断

**方法一（符号法）**：正数+正数得负数，或负数+负数得正数 → 溢出。

**方法二（进位法）**：最高数值位进位 Cₙ 与符号位进位 Cₛ 不同 → 溢出。

```text
OF = Cₙ ⊕ Cₛ
```

> [!CAUTION] 进位不等于溢出
> 无符号数看进位 CF，有符号数看溢出 OF；同一个加法两者可能不同。

## 四、移位运算

- 算术左移：低位补 0，可能溢出；
- 算术右移：高位补符号位，保持符号；
- 逻辑右移：高位补 0，用于无符号数。

补码右移保留符号位，因此 `-4 >> 1 = -2`。

## 例子：溢出判断练习

```text
8 位补码：  0111 1111 (+127) + 0000 0001 (+1)
结果：     1000 0000 (-128)
符号：正 + 正 = 负 → 溢出

另一种：   1000 0000 (-128) + 1111 1111 (-1)
结果：     0111 1111 (+127)
负 + 负 = 正 → 溢出
```

## 深化：-128 为什么特殊

- 8 位补码 `1000 0000` 表示 -128，它没有对应原码。
- 因此补码范围负数比正数多一个。
- 求 `-128` 的相反数仍得 -128，属于溢出特例。

> [!TIP] 区分 CF 与 OF
> 无符号运算看进位 CF，有符号运算看溢出 OF；题目常同时问两个。

## 进阶：乘法与除法的符号处理

原码乘除：符号位单独异或，数值位按无符号运算。

补码乘除：不能直接按普通补码手算，常用 Booth 算法把连续的 1 转换为加减操作，减少部分积数量。

考试通常不要求完整 Booth 流程，但要理解「补码乘法需要专门算法」这一点。

## 常见坑

1. 把原码当补码直接运算
2. 认为进位就是溢出
3. 算术右移补 0
4. 忽略 8 位补码 -128 的特例
5. 混淆 CF 与 OF

## 自测题

> [!QUESTION] 8 位补码的表示范围是多少？
> -128 到 +127，即 [-2^7, 2^7-1]。

> [!QUESTION] 为什么计算机用补码？
> 加减法可统一用加法器完成，符号位也能参与运算，电路更简单。

> [!QUESTION] 如何判断有符号加法溢出？
> 同号相加结果异号即溢出；或计算最高数值位进位与符号位进位的异或 OF。

> [!QUESTION] 算术右移与逻辑右移的区别是什么？
> 算术右移高位补符号位，保持数值符号；逻辑右移高位补 0，适合无符号数。
