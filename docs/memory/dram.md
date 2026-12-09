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
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：DRAM 行列地址复用，行缓冲命中时访问快得多">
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
<figcaption>图 2：行激活是大头，列选择很便宜——这是访存局部性的硬件根源</figcaption>
</figure>

DRAM 的地址是**行列复用**的：先用 RAS 激活一整行读进行缓冲（慢，几十 ns），再用 CAS 从行缓冲里取某一列（快得多）。

这解释了一个常被当成"玄学"的现象：**顺序访问比随机访问快很多**。顺序访问大概率落在同一行，只需要一次行激活；随机访问几乎每次都要换行，每次都付那笔昂贵的激活开销。数组按行遍历比按列遍历快，根源就在这里。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：DRAM 访问流程，行缓冲命中是关键优化点">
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
<figcaption>图 1：DRAM 访问流程，行缓冲命中是关键优化点</figcaption>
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

```text
总线宽度 64 bit = 8 B
DDR4-3200 有效 3200 MT/s
单通道带宽 = 8 × 3200 = 25600 MB/s = 25.6 GB/s
四通道 ≈ 102.4 GB/s

如果程序随机访问且行命中率低，实际吞吐可能远低于理论值。
```

## 深化：带宽不等于实际吞吐

- 理论带宽假设连续传输；随机访问受行命中率与刷新影响。
- CPU 与内存频率不匹配时会插入等待周期。
- NUMA 架构下访问远端内存延迟更高。

> [!TIP] 单位别写错
> DDR4-3200 的 3200 是 MT/s，不是 MHz；计算时注意 64 位 = 8 字节。

## 进阶：DRAM 的时序参数

常见时序如 `CL=16, tRCD=16, tRP=16, tRAS=36`：

- CL：列地址到数据输出的延迟；
- tRCD：行激活到列访问；
- tRP：预充电时间；
- tRAS：行激活最短保持时间。

这些参数决定随机访问延迟。高频但时序宽松的颗粒，实际延迟未必更低。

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
