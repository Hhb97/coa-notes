---
level: 进阶
tags: [计算题, 公式, 复习, 组成原理]
summary: 组成原理高频计算题公式汇总：补码、Cache、主存带宽、流水线与磁盘访问时间。
---

# 组成原理计算题汇总

> [!ABSTRACT] 一句话版本
> - 计算题得分靠三件事：选对公式、统一单位、写清步骤。
> - 本页把高频公式集中起来，并标出最容易错的地方。
> - 复习时先默写公式，再用典型数据验算。

## 一、数据表示

```text
n 位补码范围：[-2^(n-1), 2^(n-1)-1]
海明码：2^r ≥ k + r + 1
浮点真值：(-1)^S × 1.M × 2^(E-bias)
```

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：计算题的五个板块">
<text class="ts" x="380" y="24" text-anchor="middle">公式是工具，单位才是门槛</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="185" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="345" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="505" y="66" width="110" height="44" rx="9"/>
<rect class="b1" x="640" y="66" width="95" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="185" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="315" y1="88" x2="345" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="475" y1="88" x2="505" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="615" y1="88" x2="640" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">数据表示</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">补码/浮点</text>
<text class="ts" x="250" y="79" text-anchor="middle" dominant-baseline="middle">存储</text>
<text class="ts" x="250" y="98" text-anchor="middle" dominant-baseline="middle">Cache/带宽</text>
<text class="ts" x="410" y="79" text-anchor="middle" dominant-baseline="middle">CPU</text>
<text class="ts" x="410" y="98" text-anchor="middle" dominant-baseline="middle">CPI/流水线</text>
<text class="ts" x="560" y="79" text-anchor="middle" dominant-baseline="middle">I/O</text>
<text class="ts" x="560" y="98" text-anchor="middle" dominant-baseline="middle">中断/DMA</text>
<text class="ts" x="687" y="79" text-anchor="middle" dominant-baseline="middle">检查</text>
<text class="ts" x="687" y="98" text-anchor="middle" dominant-baseline="middle">单位/步骤</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">写步骤 · 标单位 · 最后检查数量级</text>
</svg>
<figcaption>图 1：计算题的五个板块</figcaption>
</figure>

## 二、存储系统

```text
Cache 平均时间 = 命中时间 + 缺失率 × 缺失惩罚
存储平均时间 = H×T快 + (1-H)×T慢
主存带宽 = 位宽 × 频率 × 每周期传输次数
磁盘访问 = 寻道 + 旋转 + 传输
```

## 三、CPU 与流水线

```text
MIPS = 主频 / (CPI × 10^6)
CPU时间 = 指令数 × CPI / 主频
流水周期数 = k + n - 1
加速比 = n×k / (k+n-1)
Amdahl = 1 / [(1-Fe) + Fe/Se]
```

## 四、易错单位

| 场景 | 易错点 |
| --- | --- |
| 主存带宽 | bit 与 Byte 换算（÷8） |
| DDR | MT/s 与 MHz 的区别 |
| 磁盘 | 平均旋转延迟是半圈，不是一圈 |
| 浮点 | bias 与阶码偏移 |
| 流水线 | 是否计入填充/排空 |

<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：计算题里三个最常见的单位陷阱">
<text class="th" x="380" y="34" text-anchor="middle">三个最常丢分的单位陷阱</text>
<rect class="b4" x="40" y="58" width="230" height="36" rx="7"/>
<text class="ts" x="155" y="76" text-anchor="middle" dominant-baseline="middle">bit vs Byte</text>
<text class="ta" x="290" y="76" dominant-baseline="middle">带宽常以 bit/s 给，算容量要 ÷ 8</text>
<rect class="b4" x="40" y="102" width="230" height="36" rx="7"/>
<text class="ts" x="155" y="120" text-anchor="middle" dominant-baseline="middle">MT/s vs MHz</text>
<text class="ta" x="290" y="120" dominant-baseline="middle">DDR 一个周期传两次</text>
<rect class="b4" x="40" y="146" width="230" height="36" rx="7"/>
<text class="ts" x="155" y="164" text-anchor="middle" dominant-baseline="middle">平均旋转延迟</text>
<text class="ta" x="290" y="164" dominant-baseline="middle">是转半圈，不是一圈</text>
<rect class="bg" x="40" y="190" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="205" text-anchor="middle" dominant-baseline="middle">这三处几乎每次计算题都会考，动笔前先把单位统一</text>
</svg>
<figcaption>图 2：公式背得再熟，单位错了结果也是错的</figcaption>
</figure>

前三个最常丢分：**带宽通常以 bit/s 给出**，换算成容量要除以 8；**DDR 一个时钟周期传两次数据**，所以 DDR4-3200 的实际时钟是 1600 MHz；**平均旋转延迟是转半圈**，不是一圈。

公式本身都不难，丢分几乎全在单位上——动笔之前先把题目给的所有量换成统一单位，比算完再回头检查省事得多。

## 例子：综合题示例

一道把多章串起来的题，按顺序拆：

> 某机主频 2 GHz，某程序 1 亿条指令，基础 CPI 1.2。Cache 命中率 95%，命中 1 ns，缺失惩罚 100 ns，平均每条指令访存 1.3 次。求程序执行时间。

**第一步，算访存带来的额外 CPI：**

```text
每次访存的平均惩罚 = 缺失率 × 缺失惩罚 = 0.05 × 100 ns = 5 ns
时钟周期 = 1 ÷ 2 GHz = 0.5 ns
换算成周期 = 5 ÷ 0.5 = 10 个周期
每条指令访存 1.3 次 → 额外 CPI = 1.3 × 10 = 13
```

**第二步，算实际 CPI：**

```text
实际 CPI = 1.2 + 13 = 14.2
```

**第三步，算时间：**

```text
CPU 时间 = 1e8 × 14.2 × 0.5 ns = 0.71 秒
```

**这道题的价值在那个 14.2。** 基础 CPI 是 1.2，加上访存之后变成 14.2——**访存贡献了 92% 的时间**。

把命中率从 95% 提到 99%：

```text
额外 CPI = 1.3 × (0.01 × 100 ÷ 0.5) = 2.6
实际 CPI = 1.2 + 2.6 = 3.8
时间     = 1e8 × 3.8 × 0.5 ns = 0.19 秒     快了 3.7 倍
```

命中率提 4 个百分点，程序快 3.7 倍。而如果去优化基础 CPI（比如从 1.2 降到 1.0），总时间只从 0.71 降到 0.70——**几乎没有变化**。

**这就是这类综合题真正要考的东西：时间花在哪，优化就该往哪去。**

## 深化：考场策略

- 先写公式再代数，便于检查。
- 把 bit/Byte、ns/μs 在草稿上标注。
- 结果数量级明显不合理时，先回头查单位。

> [!TIP] 复习方法
> 把常错的 3 道题整理成错题卡，考前只看卡。

## 进阶：从公式回到机制

每个公式都该能从机制推出来，推不出来就说明只是背下来了：

<figure class="fig">
<svg viewBox="0 0 760 264" class="dg" role="img" aria-label="图 3：常用公式与它们背后机制的对应关系">
<text class="th" x="380" y="28" text-anchor="middle">公式是机制的记账方式</text>
<rect class="b1" x="40" y="62" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="80" text-anchor="middle" dominant-baseline="middle">命中时间 + 缺失率 × 惩罚</text>
<text class="ta" x="310" y="85">命中走快路，缺失走慢路</text>
<rect class="b2" x="40" y="108" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="126" text-anchor="middle" dominant-baseline="middle">流水周期数 = k + n - 1</text>
<text class="ta" x="310" y="131">先填满 k 段，之后每周期出一条</text>
<rect class="b3" x="40" y="154" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="172" text-anchor="middle" dominant-baseline="middle">Amdahl 加速比</text>
<text class="ta" x="310" y="177">总时间 = 不可改的 + 可改的除以倍数</text>
<rect class="b5" x="40" y="200" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="218" text-anchor="middle" dominant-baseline="middle">磁盘访问 = 寻道 + 旋转 + 传输</text>
<text class="ta" x="310" y="223">磁头移动、盘片转到、读出数据</text>
<text class="ta" x="380" y="256" text-anchor="middle">能从右边推出左边，题目怎么变形都不怕</text>
</svg>
<figcaption>图 3：右边那一列是左边的来源，不是对它的解释</figcaption>
</figure>

检验自己是不是真懂，有个很简单的办法：**把公式里的某一项改掉，看能不能解释结果会怎么变**。

```text
如果 Cache 换成两级，公式变成什么？
  → 命中时间 + L1 缺失率 × (L2 命中时间 + L2 缺失率 × 主存惩罚)
    因为 L1 没命中时走的是「L2 这条路」，而不是直接到主存

如果流水线中间停了 s 个周期，公式变成什么？
  → k + n - 1 + s
    因为停顿只是在中间插了 s 个空周期，不影响填充和流出的结构

如果磁盘用的是固态盘，公式变成什么？
  → 控制器开销 + 传输，寻道和旋转两项消失
```

三道都能答上来，说明公式确实是从机制里长出来的。答不上来的那一个，回去把对应的那一节重看——**比把公式再抄十遍有用得多**。

## 常见坑

1. 只背公式不写单位
2. 把平均旋转当整圈
3. DDR 频率当有效数据率
4. 流水线忽略填充周期
5. 混淆 CPI 与 MIPS

## 自测题

> [!QUESTION] 8 位补码范围是多少？
> -128 到 +127。

> [!QUESTION] Cache 平均访问时间公式是什么？
> 命中时间 + 缺失率 × 缺失惩罚。

> [!QUESTION] 5 段流水线处理 100 条指令的理想周期数是多少？
> 5 + 100 - 1 = 104 个周期。

> [!QUESTION] 主存带宽计算要注意什么？
> 位宽是 bit，带宽常用 Byte/s，需除以 8；DDR 还要考虑双倍数据率。
