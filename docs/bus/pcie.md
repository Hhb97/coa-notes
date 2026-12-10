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

并行总线在高频下会遇到**时钟偏移（skew）**与串扰：多根数据线的信号到达时间不完全一致，频率越高，这个偏差占一个时钟周期的比例就越大，最终无法再提速。

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 1：PCIe 的三层协议结构与点对点 lane 连接">
<text class="th" x="380" y="34" text-anchor="middle">PCIe：分层协议 + 点对点串行</text>
<rect class="b1" x="60" y="60" width="220" height="36" rx="7"/>
<text class="ts" x="170" y="78" text-anchor="middle" dominant-baseline="middle">事务层 TLP</text>
<rect class="b2" x="60" y="102" width="220" height="36" rx="7"/>
<text class="ts" x="170" y="120" text-anchor="middle" dominant-baseline="middle">数据链路层 DLLP</text>
<rect class="b3" x="60" y="144" width="220" height="36" rx="7"/>
<text class="ts" x="170" y="162" text-anchor="middle" dominant-baseline="middle">物理层 lane</text>
<rect class="b5" x="420" y="60" width="120" height="36" rx="7"/>
<text class="ts" x="480" y="78" text-anchor="middle" dominant-baseline="middle">设备 A</text>
<line class="l" x1="540" y1="70" x2="600" y2="70"/>
<line class="l" x1="540" y1="86" x2="600" y2="86"/>
<rect class="b5" x="600" y="60" width="120" height="36" rx="7"/>
<text class="ts" x="660" y="78" text-anchor="middle" dominant-baseline="middle">设备 B</text>
<text class="tm" x="570" y="112" text-anchor="middle">x1 / x4 / x16</text>
<text class="ts" x="570" y="140" text-anchor="middle">每条 lane 是独立差分对</text>
<text class="ts" x="570" y="164" text-anchor="middle">lane 数决定带宽</text>
<rect class="bg" x="40" y="186" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="204" text-anchor="middle" dominant-baseline="middle">并行总线受时钟偏移（skew）限制，频率提不上去</text>
<text class="ts" x="380" y="224" text-anchor="middle" dominant-baseline="middle">串行点对点每条 lane 自带时钟恢复，所以能跑到很高的速率</text>
</svg>
<figcaption>图 1：并行转串行不是倒退——少几根线换来的是高得多的频率</figcaption>
</figure>

串行差分信号换了个思路：**不再依赖一根公共时钟线**，而是从数据流里恢复时钟，于是没有了偏移问题，单条链路的速率可以做得很高；带宽不够就加 lane（x1 / x4 / x16）。

所以"从并行转串行"不是倒退——用更少的线换来高得多的频率，总带宽反而大幅提升。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：PCIe 分层与多 lane 结构">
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
<figcaption>图 2：PCIe 分层与多 lane 结构</figcaption>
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

PCIe 的带宽要分三步算，每一步都有人算错：

```text
PCIe 4.0 ×16
  单通道原始速率 16 GT/s
  编码 128b/130b，有效率 = 128/130 = 98.5%
  单向带宽 = 16 × 16 × 0.985 ÷ 8 = 31.5 GB/s
```

三个易错点：

- **GT/s 不是 Gbit/s。** GT 是每秒传输次数，要乘编码效率才是有效比特率。
- **PCIe 3.0 及以后用 128b/130b，之前用 8b/10b。** 后者有效率只有 80%，差别很大：PCIe 2.0 ×16 是 8 GB/s，而不是按 98.5% 算出来的 10 GB/s。
- **通常说的是单向。** 双向同时跑才是 63 GB/s，但多数场景不会双向打满。

对照一下常见设备能吃掉多少：

| 设备 | 需要的带宽 | 占 ×16 4.0 的比例 |
| --- | --- | --- |
| NVMe SSD（PCIe 4.0 ×4） | 约 7.9 GB/s | 25% |
| 千兆网卡 | 0.125 GB/s | 0.4% |
| 25G 网卡 | 3.1 GB/s | 10% |
| 显卡（训练时） | 可打满 | 100% |

**所以槽位不够用时，先看设备实际需要多少通道，而不是一律插 ×16。** 一块 25G 网卡插 ×4 槽完全够用，把 ×16 留给真正吃带宽的设备。

## 深化：带宽要算双向与编码

- PCIe 速率常讲单向，x16 双向要乘 2。
- 编码效率不同代际不同（8b/10b 与 128b/130b）。
- 实际吞吐还受协议开销与设备能力限制。

> [!TIP] 与网络协议对比
> PCIe 的事务层/链路层/物理层分工与网络分层思想相似，可类比理解。

## 进阶：DMA 与 IOMMU

DMA 让设备绕过 CPU 直接读写内存，这既是它的价值，也是它的风险：

<figure class="fig">
<svg viewBox="0 0 760 266" class="dg" role="img" aria-label="图 3：带 IOMMU 时设备地址到物理地址的翻译路径">
<text class="th" x="380" y="28" text-anchor="middle">设备发出的地址，到内存之前要翻译一次</text>
<rect class="b1" x="20" y="66" width="150" height="48" rx="8"/>
<text class="ts" x="95" y="84" text-anchor="middle" dominant-baseline="middle">设备</text>
<text class="ts" x="95" y="102" text-anchor="middle" dominant-baseline="middle">发出设备地址</text>
<line class="l" x1="170" y1="90" x2="188" y2="90" marker-end="url(#arr)"/>
<rect class="b3" x="190" y="66" width="170" height="48" rx="8"/>
<text class="ts" x="275" y="84" text-anchor="middle" dominant-baseline="middle">IOMMU</text>
<text class="ts" x="275" y="102" text-anchor="middle" dominant-baseline="middle">查 IO 页表</text>
<line class="l" x1="360" y1="90" x2="378" y2="90" marker-end="url(#arr)"/>
<rect class="b2" x="380" y="66" width="170" height="48" rx="8"/>
<text class="ts" x="465" y="84" text-anchor="middle" dominant-baseline="middle">物理地址</text>
<text class="ts" x="465" y="102" text-anchor="middle" dominant-baseline="middle">同时做权限检查</text>
<line class="l" x1="550" y1="90" x2="568" y2="90" marker-end="url(#arr)"/>
<rect class="b5" x="570" y="66" width="170" height="48" rx="8"/>
<text class="ts" x="655" y="84" text-anchor="middle" dominant-baseline="middle">内存</text>
<text class="ts" x="655" y="102" text-anchor="middle" dominant-baseline="middle">真正读写</text>
<text class="ta" x="380" y="144" text-anchor="middle">没有这一层时，设备直接用物理地址，它能访问整个内存</text>
<rect class="bg" x="40" y="160" width="680" height="98" rx="9"/>
<text class="th" x="380" y="180" text-anchor="middle">IOMMU 买到三样东西</text>
<text class="ts" x="380" y="204" text-anchor="middle">隔离：一个设备的错误 DMA 碰不到别的内存区域</text>
<text class="ts" x="380" y="226" text-anchor="middle">虚拟化：虚拟机可以直通设备，各看各的地址空间</text>
<text class="ts" x="380" y="248" text-anchor="middle">代价：多一层页表查询，以及 IOTLB 未命中时的额外延迟</text>
</svg>
<figcaption>图 3：没有 IOMMU 的 DMA，等于给每个外设一把内存的万能钥匙</figcaption>
</figure>

**没有 IOMMU 时，一个驱动的 bug 或一块被改装过的外设，可以读写任意物理内存**——包括内核代码段。这类攻击有个专门的名字叫 DMA 攻击，雷电接口刚普及时出过不少事。

IOMMU 的代价是实打实的：每次 DMA 都要查 IO 页表，虽然有 IOTLB 缓存，但在小包高频的场景（比如高速网卡收包）下命中率不高，会吃掉可观的延迟。所以高性能场景里常见的折中是**用大页建立 IO 映射**，减少 IOTLB 的表项压力——和前面虚拟存储那页用大页的思路完全一样。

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
> 事务层处理请求与完成，数据链路层处理序号与 ACK，物理层处理编码与差分信号。

> [!QUESTION] PCIe 3.0 x16 单向带宽约多少？
> 单 lane 约 0.985 GB/s，x16 约 15.8 GB/s。

> [!QUESTION] GT/s 与有效带宽如何换算？
> GT/s 乘编码效率再除以 8 得有效 GB/s。
