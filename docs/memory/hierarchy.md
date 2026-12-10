---
level: 基础
tags: [存储层次, 局部性, 命中率, 平均访问时间]
summary: 寄存器—Cache—主存—辅存的层次结构，时间局部性与空间局部性，以及层次化设计为什么可行。
---

# 存储层次与局部性原理

> [!ABSTRACT] 一句话版本
> - 不同存储器在速度、容量、成本上无法同时最优，因此用层次结构组合。
> - 程序具有局部性：最近访问的数据很可能再次访问（时间局部性），相邻数据很可能被访问（空间局部性）。
> - 层次结构把「经常用的放快的、不常用的放便宜的」，在成本约束下逼近理想速度。

## 一、典型层次

```text
寄存器 → L1 Cache → L2 Cache → L3 Cache → 主存 →  SSD → 磁盘/网络
   快、小、贵                                    慢、大、便宜
```

越靠近 CPU：速度越快、容量越小、每字节成本越高。

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 1：存储层次金字塔，每下一层容量变大、速度变慢">
<text class="th" x="380" y="34" text-anchor="middle">每下一层：容量涨一两个数量级，速度降一个数量级</text>
<rect class="b4" x="280" y="56" width="200" height="32" rx="7"/>
<text class="ts" x="380" y="72" text-anchor="middle" dominant-baseline="middle">寄存器 · 约 1 KB · 不到 1 ns</text>
<rect class="b3" x="240" y="94" width="280" height="32" rx="7"/>
<text class="ts" x="380" y="110" text-anchor="middle" dominant-baseline="middle">Cache · 几十 KB ~ 几十 MB · 1~20 ns</text>
<rect class="b2" x="180" y="132" width="400" height="32" rx="7"/>
<text class="ts" x="380" y="148" text-anchor="middle" dominant-baseline="middle">主存 DRAM · 几 GB ~ 几百 GB · 50~100 ns</text>
<rect class="b1" x="100" y="170" width="560" height="32" rx="7"/>
<text class="ts" x="380" y="186" text-anchor="middle" dominant-baseline="middle">辅存 SSD / HDD · TB 级 · 微秒 ~ 毫秒</text>
<rect class="bg" x="40" y="214" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="229" text-anchor="middle" dominant-baseline="middle">相邻两层差 10~100 倍，靠局部性让绝大多数访问停在上层</text>
</svg>
<figcaption>图 1：层次结构能成立，靠的是局部性让大部分访问不往下走</figcaption>
</figure>

**相邻两层通常差 10～100 倍**，这正是层次结构能成立的前提：只要绝大多数访问都停在上层，整体表现就接近最快那一层，而成本接近最便宜那一层。

为什么"绝大多数访问能停在上层"？靠的是下一节的**局部性原理**——这是整个存储层次的理论基石，不是经验性的观察。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：存储层次，越往上越快越小越贵">
<text class="ts" x="380" y="24" text-anchor="middle">局部性是层次结构成立的前提</text>
<rect class="b1" x="25" y="66" width="120" height="44" rx="9"/>
<rect class="b2" x="170" y="66" width="120" height="44" rx="9"/>
<rect class="b3" x="315" y="66" width="120" height="44" rx="9"/>
<rect class="b5" x="460" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="605" y="66" width="130" height="44" rx="9"/>
<line class="l" x1="145" y1="88" x2="170" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="290" y1="88" x2="315" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="435" y1="88" x2="460" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="580" y1="88" x2="605" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="85" y="79" text-anchor="middle" dominant-baseline="middle">寄存器</text>
<text class="ts" x="85" y="98" text-anchor="middle" dominant-baseline="middle"><1 ns</text>
<text class="ts" x="230" y="79" text-anchor="middle" dominant-baseline="middle">L1 Cache</text>
<text class="ts" x="230" y="98" text-anchor="middle" dominant-baseline="middle">~1 ns</text>
<text class="ts" x="375" y="79" text-anchor="middle" dominant-baseline="middle">L2/L3</text>
<text class="ts" x="375" y="98" text-anchor="middle" dominant-baseline="middle">几 ns</text>
<text class="ts" x="520" y="79" text-anchor="middle" dominant-baseline="middle">主存</text>
<text class="ts" x="520" y="98" text-anchor="middle" dominant-baseline="middle">~100 ns</text>
<text class="ts" x="670" y="79" text-anchor="middle" dominant-baseline="middle">SSD/磁盘</text>
<text class="ts" x="670" y="98" text-anchor="middle" dominant-baseline="middle">μs~ms</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">Tavg = H×T快 + (1-H)×T慢</text>
</svg>
<figcaption>图 2：存储层次，越往上越快越小越贵</figcaption>
</figure>

## 二、局部性原理

- **时间局部性**：刚访问过的数据很快会再访问（循环变量）；
- **空间局部性**：访问某地址后，附近地址很可能被访问（数组遍历）。

Cache 利用空间局部性一次调入一整块；虚拟存储利用局部性只把部分页面放内存。

## 三、评价指标

```text
命中率 H = 命中次数 / 总访问次数
平均访问时间 Tavg = H × T快 + (1-H) × T慢
```

若命中 95% 的 L1（1 ns），未命中访问主存（100 ns）：

`Tavg = 0.95×1 + 0.05×100 = 5.95 ns`

> [!TIP] 命中率的杠杆
> 慢速层与快速层速度差越大，命中率的小幅提升收益越明显。

## 四、设计权衡

| 参数 | 增大后 | 代价 |
| --- | --- | --- |
| Cache 容量 | 命中率上升 | 成本与查找延迟上升 |
| 块大小 | 空间局部性利用更好 | 缺失惩罚增大 |
| 相联度 | 冲突缺失减少 | 硬件复杂度上升 |

## 例子：局部性对程序的影响

一个 1024 × 1024 的 int 数组（4 MB），只改下标顺序，差别有多大：

```text
行优先  for i: for j: a[i][j] += 1
        一个 64 字节的块装 16 个 int，取一次能用 16 次
        缺失率 ≈ 1/16 = 6.25%

列优先  for j: for i: a[i][j] += 1
        每次跨 4096 字节，取回来的块只用 1 个 int 就被换掉
        缺失率 ≈ 100%
```

代入平均访存公式（命中 1 ns，缺失惩罚 100 ns）：

```text
行优先 = 1 + 0.0625 × 100 = 7.25 ns
列优先 = 1 + 1.0000 × 100 = 101  ns
```

**慢 14 倍，而两段代码只差了两个下标的顺序。** 硬件一模一样、Cache 一样大、频率一样高。

这就是层次存储的前提：它假设程序有局部性。假设不成立时，整套层次结构等于不存在——每次访问都要走最慢的那一层。

所以性能问题先问「访问模式对不对」，再问「Cache 够不够大」。前者常常能改十倍，后者通常只有百分之几。

## 深化：命中率不是唯一指标

- 缺失惩罚（miss penalty）同样重要；大块虽然提高命中率，但一次缺失更慢。
- 平均访问时间要区分「命中时间」与「缺失损失」。
- 真实程序的工作集大小决定哪一层最有效。

> [!TIP] 写程序也要考虑局部性
> 按行遍历二维数组比按列遍历快，正是因为空间局部性。

## 进阶：层次结构的两条假设

局部性不是一条，是两条，它们各自支撑层次结构的一半：

- **时间局部性**：刚访问过的还会再访问。它支撑的是「把数据留在上层」。
- **空间局部性**：访问了某个地址，附近的也会被访问。它支撑的是「一次搬一整块」。

两条都失效时的样子：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：顺序访问与随机访问下层次存储的实际收益对比">
<text class="th" x="380" y="28" text-anchor="middle">同样的层次结构，两种访问模式差一个数量级</text>
<rect class="bg" x="30" y="52" width="330" height="150" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">顺序遍历一个数组</text>
<text class="ts" x="195" y="104" text-anchor="middle">缺失率约 6%</text>
<text class="ts" x="195" y="128" text-anchor="middle">平均访存 7.25 ns</text>
<text class="ts" x="195" y="152" text-anchor="middle">一次缺失带回整块，后面全命中</text>
<text class="ta" x="195" y="180" text-anchor="middle">层次结构在工作</text>
<rect class="bg" x="400" y="52" width="330" height="150" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">随机访问同一个数组</text>
<text class="ts" x="565" y="104" text-anchor="middle">缺失率接近 100%</text>
<text class="ts" x="565" y="128" text-anchor="middle">平均访存 101 ns</text>
<text class="ts" x="565" y="152" text-anchor="middle">每次都要去主存取一个新块</text>
<text class="ta" x="565" y="180" text-anchor="middle">层次结构形同虚设</text>
<text class="ta" x="380" y="226" text-anchor="middle">慢 14 倍，而硬件一模一样，差别只在访问顺序</text>
<rect class="bg" x="40" y="240" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="257" text-anchor="middle" dominant-baseline="middle">所以加大 Cache 常常不如改数据布局有效</text>
</svg>
<figcaption>图 3：层次结构的收益全部建立在局部性上，前提不成立就归零</figcaption>
</figure>

链表遍历是两条同时失效的典型：节点在堆上随机分布（没有空间局部性），每个节点只访问一次（没有时间局部性）。这就是「链表比数组慢得多」的真正原因——不是指针解引用贵，是每一次都要等主存。

反过来，知道了这两条，优化手段也就那几个：**把要一起用的数据放在一起**（结构体拆分、数组代替链表）、**缩小一次处理的数据量**（分块算法，让工作集装进 Cache）、**提高复用次数**（循环交换、循环合并）。

## 常见坑

1. 认为容量越大一定越快
2. 忽略缺失惩罚
3. 把命中率当唯一优化目标
4. 混淆时间局部性与空间局部性
5. 平均访问时间忘乘命中率

## 自测题

> [!QUESTION] 存储层次结构为什么有效？
> 程序具有时间局部性与空间局部性，把常用数据放在快速层可在合理成本下获得接近快速层的速度。

> [!QUESTION] 平均访问时间公式是什么？
> Tavg = H×T快 + (1-H)×T慢，其中 H 是在快速层的命中率。

> [!QUESTION] 增大 Cache 块大小的影响是什么？
> 更好利用空间局部性、提高命中率，但一次缺失的传输时间变长，缺失惩罚增大。

> [!QUESTION] 时间局部性与空间局部性区别是什么？
> 时间局部性是同一数据近期可能再访问；空间局部性是相邻地址近期可能被访问。
