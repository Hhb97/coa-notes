---
level: 进阶
tags: [DRAM, SRAM, 刷新, 主存, DDR]
summary: SRAM 与 DRAM 的差异、DRAM 刷新与行列地址复用、主存组织与带宽计算。
---

# 主存与 DRAM

> [!ABSTRACT] 一句话版本
> - SRAM 速度快、无需刷新、成本高，适合 Cache；DRAM 密度高、便宜、需要刷新，适合主存。
> - DRAM 用电容存电荷表示 bit，电荷会泄漏，必须周期性刷新。
> - DRAM 地址分行列复用，行缓冲命中能显著降低延迟。

## 一、SRAM vs DRAM

| 特性 | SRAM | DRAM |
| --- | --- | --- |
| 存储单元 | 触发器（6 管） | 电容+晶体管（1T1C） |
| 刷新 | 不需要 | 必须周期刷新 |
| 速度 | 快 | 较慢 |
| 密度/成本 | 低密度高成本 | 高密度低成本 |
| 用途 | Cache | 主存 |

<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 1：DRAM 行列地址复用，行缓冲命中时访问快得多">
<text class="th" x="380" y="34" text-anchor="middle">DRAM 的行缓冲：同一行的后续访问快得多</text>
<rect class="b1" x="40" y="70" width="140" height="46" rx="9"/>
<text class="tb" x="110" y="86" text-anchor="middle" dominant-baseline="middle">地址</text>
<text class="ts" x="110" y="106" text-anchor="middle" dominant-baseline="middle">行号 + 列号</text>
<line class="l" x1="180" y1="93" x2="210" y2="93" marker-end="url(#arr)"/>
<rect class="b3" x="210" y="70" width="170" height="46" rx="9"/>
<text class="tb" x="295" y="86" text-anchor="middle" dominant-baseline="middle">行激活 RAS</text>
<text class="ts" x="295" y="106" text-anchor="middle" dominant-baseline="middle">整行读进行缓冲</text>
<line class="l" x1="380" y1="93" x2="410" y2="93" marker-end="url(#arr)"/>
<rect class="b2" x="410" y="70" width="170" height="46" rx="9"/>
<text class="tb" x="495" y="86" text-anchor="middle" dominant-baseline="middle">列选择 CAS</text>
<text class="ts" x="495" y="106" text-anchor="middle" dominant-baseline="middle">从行缓冲取</text>
<line class="la" x1="580" y1="93" x2="610" y2="93" marker-end="url(#arr-a)"/>
<rect class="b2" x="610" y="70" width="120" height="46" rx="9"/>
<text class="tb" x="670" y="93" text-anchor="middle" dominant-baseline="middle">数据</text>
<line class="l" x1="295" y1="116" x2="295" y2="140" marker-end="url(#arr)"/>
<text class="ta" x="295" y="156" text-anchor="middle">慢：几十 ns</text>
<line class="la" x1="495" y1="116" x2="495" y2="140" marker-end="url(#arr-a)"/>
<text class="ta" x="495" y="156" text-anchor="middle">快：命中行缓冲</text>
<rect class="bg" x="40" y="176" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="194" text-anchor="middle" dominant-baseline="middle">所以顺序访问比随机访问快——顺序大概率落在同一行</text>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">另外 DRAM 要定期刷新（电容会漏电），刷新期间不能访问</text>
</svg>
<figcaption>图 1：行激活是大头，列选择很便宜——这是访存局部性的硬件根源</figcaption>
</figure>

DRAM 的地址是**行列复用**的：先用 RAS 激活一整行读进行缓冲（慢，几十 ns），再用 CAS 从行缓冲里取某一列（快得多）。

这解释了一个常被当成"玄学"的现象：**顺序访问比随机访问快很多**。顺序访问大概率落在同一行，只需要一次行激活；随机访问几乎每次都要换行，每次都付那笔昂贵的激活开销。数组按行遍历比按列遍历快，根源就在这里。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：DRAM 访问流程，行缓冲命中是关键优化点">
<text class="ts" x="380" y="24" text-anchor="middle">DRAM 密度高，但需要刷新与行列复用</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="180" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="335" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="490" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="635" y="66" width="100" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="180" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="310" y1="88" x2="335" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="465" y1="88" x2="490" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="610" y1="88" x2="635" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">行地址</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">RAS</text>
<text class="ts" x="245" y="79" text-anchor="middle" dominant-baseline="middle">列地址</text>
<text class="ts" x="245" y="98" text-anchor="middle" dominant-baseline="middle">CAS</text>
<text class="ts" x="400" y="79" text-anchor="middle" dominant-baseline="middle">行缓冲</text>
<text class="ts" x="400" y="98" text-anchor="middle" dominant-baseline="middle">命中更快</text>
<text class="ts" x="550" y="79" text-anchor="middle" dominant-baseline="middle">数据输出</text>
<text class="ts" x="550" y="98" text-anchor="middle" dominant-baseline="middle">64 bit</text>
<text class="ts" x="685" y="79" text-anchor="middle" dominant-baseline="middle">内存控制器</text>
<text class="ts" x="685" y="98" text-anchor="middle" dominant-baseline="middle">调度刷新</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">SRAM 做 Cache · DRAM 做主存 · 带宽看位宽×频率</text>
</svg>
<figcaption>图 2：DRAM 访问流程，行缓冲命中是关键优化点</figcaption>
</figure>

## 二、DRAM 刷新

电容电荷随时间泄漏，必须每隔一段时间读取并重写。常见刷新方式：

- **集中刷新**：集中完成，产生死时间；
- **分散刷新**：每周期刷新一行，无死时间但周期长；
- **异步刷新**：按最大间隔分散插入，最常用。

> [!NOTE] 刷新与访问冲突
> 刷新期间不能正常读写，刷新策略会影响有效带宽。

## 三、行列地址复用

DRAM 地址分为行地址与列地址，共用一组地址线分两次送入。

选中一行后整行数据进入行缓冲；后续访问同一行的其他列称为**行命中**，延迟更低。

## 四、主存带宽

```text
带宽 = 数据总线宽度 × 时钟频率 × 每周期传输次数
```

DDR 在时钟上升沿和下降沿都传数据，等效翻倍。64 位 DDR4-3200：

`8 B × 3200 MT/s ≈ 25.6 GB/s`

多通道（双通道/四通道）进一步线性提升带宽。

## 例子：带宽计算

DDR4-3200、64 位位宽、双通道，峰值带宽：

```text
3200 MT/s × 64 bit × 2 通道 ÷ 8 = 51.2 GB/s
```

两个容易错的地方：**3200 是 MT/s 不是 MHz**（DDR 一个时钟传两次，实际时钟 1600 MHz）；**位宽给的是 bit，带宽要 Byte，所以除以 8**。

但实测跑不到峰值：

| 访问模式 | 实测带宽 | 占峰值 | 为什么 |
| --- | --- | --- | --- |
| 顺序读 | 约 42 GB/s | 82% | 行缓冲命中率高，多数访问只付 tCAS |
| 跨行随机读 | 约 8 GB/s | 16% | 每次换行要付 tRP + tRCD + tCAS |

**差了五倍多，而内存条和频率完全一样。** 这和上一页「局部性决定一切」是同一件事，只是发生在 DRAM 内部：行缓冲就是 DRAM 这一层的「Cache」。

所以内存带宽这个指标单独看意义不大，要配上访问模式才有意义。跑分软件给的数字通常是顺序读，而真实程序落在哪一档，取决于它的数据布局。

## 深化：带宽不等于实际吞吐

- 理论带宽假设连续传输；随机访问受行命中率与刷新影响。
- CPU 与内存频率不匹配时会插入等待周期。
- NUMA 架构下访问远端内存延迟更高。

> [!TIP] 单位别写错
> DDR4-3200 的 3200 是 MT/s，不是 MHz；计算时注意 64 位 = 8 字节。

## 进阶：时序分解与行缓冲

一次 DRAM 读要走哪几段，决定了上面那五倍差距从哪来：

<figure class="fig">
<svg viewBox="0 0 760 286" class="dg" role="img" aria-label="图 3：一次 DRAM 访问的三段时序与行命中的差别">
<text class="th" x="380" y="28" text-anchor="middle">一次 DRAM 读，时间花在三段上</text>
<text class="ts" x="24" y="76" dominant-baseline="middle">行激活 tRCD</text>
<rect class="b1" x="150" y="62" width="140" height="28" rx="5"/>
<text class="ts" x="220" y="76" text-anchor="middle" dominant-baseline="middle">14 ns</text>
<text class="ts" x="24" y="112" dominant-baseline="middle">列选通 tCAS</text>
<rect class="b2" x="150" y="98" width="140" height="28" rx="5"/>
<text class="ts" x="220" y="112" text-anchor="middle" dominant-baseline="middle">14 ns</text>
<text class="ts" x="24" y="148" dominant-baseline="middle">数据突发</text>
<rect class="b3" x="150" y="134" width="40" height="28" rx="5"/>
<text class="ts" x="198" y="148" dominant-baseline="middle">4 ns</text>
<text class="ts" x="24" y="184" dominant-baseline="middle">预充电 tRP</text>
<rect class="b4" x="150" y="170" width="140" height="28" rx="5"/>
<text class="ts" x="220" y="184" text-anchor="middle" dominant-baseline="middle">14 ns</text>
<text class="ts" x="380" y="216" text-anchor="middle">行命中只付 tCAS 约 14 ns；行未命中要 tRP 加 tRCD 加 tCAS，约 42 ns</text>
<text class="ta" x="380" y="242" text-anchor="middle">所以连续访问同一行，比跨行访问快三倍</text>
<rect class="bg" x="40" y="252" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="266" text-anchor="middle" dominant-baseline="middle">这就是行缓冲命中率，也是内存控制器要做访问重排的原因</text>
</svg>
<figcaption>图 3：三段里只有「数据突发」那 4 ns 是真正在传数据</figcaption>
</figure>

**一次访问里真正传数据的只有 4 ns，其余 42 ns 都是开销。** 这解释了两件事：

**一、为什么内存控制器要做访问重排。** 收到一批请求后，它会把落在同一行的请求凑到一起连续发出，省掉中间的 tRP 和 tRCD。代价是乱序，所以需要额外的逻辑保证正确性。

**二、为什么刷新会偷走带宽。** DRAM 靠电容存储，必须周期性刷新（典型 64 ms 内刷完所有行）。刷新期间那个 bank 不能访问，大约占掉 2% 到 5% 的时间——容量越大、刷新开销占比越高，这也是大容量内存条时序往往更松的原因之一。

## 常见坑

1. 认为 DRAM 不需要刷新
2. 把 SRAM 当主存
3. 忽略行缓冲命中
4. 带宽计算忘乘每周期传输次数
5. 混淆 MT/s 与 MHz

## 自测题

> [!QUESTION] SRAM 与 DRAM 的主要区别是什么？
> SRAM 用触发器、不需刷新、快且贵，适合 Cache；DRAM 用电容器、需刷新、密度高，适合主存。

> [!QUESTION] 为什么 DRAM 需要刷新？
> 电容电荷会泄漏，必须周期性读取并重写以维持数据。

> [!QUESTION] 行缓冲命中为什么更快？
> 同一行已激活，无需重新发送行地址与等待行激活，直接按列读取。

> [!QUESTION] 64 位 DDR4-3200 理论带宽约多少？
> 8 B × 3200 MT/s ≈ 25.6 GB/s；双通道约 51.2 GB/s。
