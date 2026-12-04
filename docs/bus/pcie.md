---
level: 进阶
tags: [PCIe, 串行总线, 分层协议, DMA, 带宽]
summary: PCIe 的分层结构、链路与带宽计算，以及为什么现代高速总线从并行转向串行点对点。
---

# 现代总线与 PCIe

> [!ABSTRACT] 一句话版本
> - PCIe 是高速串行点对点总线，用差分信号与多通道（lane）扩展带宽。
> - 协议分事务层、数据链路层与物理层，分层类似网络协议栈。
> - 带宽由 lane 数、编码效率与代际速率决定。

## 一、为什么从并行转串行

并行总线在高频下 encounter 时钟偏移与串扰，提升频率困难。串行差分信号抗干扰好，可用更高速率，并通过多 lane 扩展带宽。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：PCIe 分层与多 lane 结构">
<text class="ts" x="380" y="24" text-anchor="middle">串行点对点 + 多 lane，取代共享并行总线</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">事务层</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">读写请求包</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">数据链路层</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">序号/ACK</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">物理层</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">编码/差分</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">Lane</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">x1/x4/x16</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">端点设备</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">GPU/SSD</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">带宽=lane×速率×编码效率 · DMA 减少 CPU 参与</text>
</svg>
<figcaption>图 1：PCIe 分层与多 lane 结构</figcaption>
</figure>

## 二、分层

| 层 | 职责 |
| --- | --- |
| 事务层 | 读写请求、完成包、地址路由 |
| 数据链路层 | 包序号、ACK/NAK、流量控制 |
| 物理层 | 编码、差分信号、时钟恢复 |

## 三、带宽计算

```text
单向带宽 ≈ lane 数 × 单 lane 速率 × 编码效率
```

PCIe 3.0 单 lane 8 GT/s，128b/130b 编码：
`8 Gbps × 128/130 / 8 ≈ 0.985 GB/s`，x16 约 15.8 GB/s。

> [!TIP] GT/s 与 Gbps
> GT/s 是传输速率（含编码开销），有效数据速率要乘编码效率。

## 四、事务流程

CPU 发起 Memory Read → 根复合体转成 PCIe 请求包 → 端点设备返回完成包 → 数据写入内存。

设备主动访问内存用 DMA，减少 CPU 参与。

## 例子：带宽换算

```text
PCIe 3.0: 8 GT/s, 128b/130b
单 lane 有效 = 8e9 × (128/130) / 8 ≈ 0.985 GB/s
x4  ≈ 3.94 GB/s（单向）
x16 ≈ 15.8 GB/s（单向）

SSD 常用 x4，GPU 常用 x16。
```

## 深化：带宽要算双向与编码

- PCIe 速率常讲单向，x16 双向要乘 2。
- 编码效率不同代际不同（8b/10b 与 128b/130b）。
- 实际吞吐还受协议开销与设备能力限制。

> [!TIP] 与网络协议对比
> PCIe 的事务层/链路层/物理层分工与网络分层思想相似，可类比理解。

## 进阶：DMA 与 IOMMU

设备通过 DMA 直接读写内存，绕过 CPU 但带来安全与地址转换问题：

- IOMMU 把设备看到的虚拟地址（IOVA）映射到物理地址；
- 防止设备 DMA 到未授权内存；
- 虚拟化场景中支持设备直通。

这把 [虚拟存储](#/memory/virtual) 的思想扩展到了 I/O 设备。

## 常见坑

1. 把 GT/s 直接当有效带宽
2. 忘记编码效率
3. 认为 x16 带宽等于单 lane×16 双向
4. 混淆事务层与物理层职责
5. 忽略 DMA 的作用

## 自测题

> [!QUESTION] 为什么现代总线用串行差分？
> 并行总线在高频下有时钟偏移与串扰问题；串行差分抗干扰好、速率高，可用多 lane 扩展带宽。

> [!QUESTION] PCIe 三层分别做什么？
> 事务层处理请求与完成，数据链路层处理序号与ACK，物理层处理编码与差分信号。

> [!QUESTION] PCIe 3.0 x16 单向带宽约多少？
> 单 lane 约 0.985 GB/s，x16 约 15.8 GB/s。

> [!QUESTION] GT/s 与有效带宽如何换算？
> GT/s 乘编码效率再除以 8 得有效 GB/s。
