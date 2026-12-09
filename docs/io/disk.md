---
level: 基础
tags: [磁盘, 寻道时间, 旋转延迟, RAID, 固态硬盘]
summary: 磁盘访问时间组成、调度思想、SSD 与 HDD 差异，以及 RAID 的基本级别。
---

# 存储外设与磁盘

> [!ABSTRACT] 一句话版本
> - 机械磁盘访问时间 = 寻道时间 + 旋转延迟 + 传输时间。
> - SSD 没有机械部件，随机访问快，但有写入放大与寿命问题。
> - RAID 用多块磁盘换取容量、性能或可靠性。

## 一、磁盘访问时间

```text
T访问 = T寻道 + T旋转 + T传输
```

平均旋转延迟约为磁盘转半圈的时间。转速 7200 RPM：
一圈 60/7200 ≈ 8.33 ms，平均旋转延迟 ≈ 4.17 ms。

<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：磁盘访问时间由寻道、旋转延迟与传输三段组成">
<text class="th" x="380" y="34" text-anchor="middle">磁盘访问时间：三段，量级完全不同</text>
<text class="ts" x="40" y="76" dominant-baseline="middle">寻道</text>
<rect class="b4" x="160" y="60" width="280" height="32" rx="7"/>
<text class="tm" x="300" y="76" text-anchor="middle" dominant-baseline="middle">约 5~10 ms</text>
<text class="ts" x="460" y="76" dominant-baseline="middle">机械臂移动，最慢</text>
<text class="ts" x="40" y="116" dominant-baseline="middle">旋转延迟</text>
<rect class="b3" x="160" y="100" width="180" height="32" rx="7"/>
<text class="tm" x="250" y="116" text-anchor="middle" dominant-baseline="middle">约 4.17 ms</text>
<text class="ts" x="360" y="116" dominant-baseline="middle">7200 RPM 转半圈</text>
<text class="ts" x="40" y="156" dominant-baseline="middle">传输</text>
<rect class="b2" x="160" y="140" width="60" height="32" rx="7"/>
<text class="tm" x="190" y="156" text-anchor="middle" dominant-baseline="middle">&lt;1 ms</text>
<text class="ts" x="240" y="156" dominant-baseline="middle">真正读数据的时间</text>
<rect class="bg" x="40" y="176" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="194" text-anchor="middle" dominant-baseline="middle">优化磁盘性能 = 减少寻道，这就是调度算法和顺序读写的意义</text>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">SSD 没有寻道和旋转，所以随机读写比 HDD 快几个数量级</text>
</svg>
<figcaption>图 2：真正读数据的时间反而最短，大头全在"把磁头挪过去"</figcaption>
</figure>

**三段的量级完全不同**：寻道 5~10 ms、旋转 4.17 ms、传输不到 1 ms。也就是说真正读数据的时间最短，绝大部分开销花在「把磁头挪到正确位置」上。

这解释了两件事：为什么**磁盘调度算法**（减少寻道）值得专门设计；以及为什么**顺序读写远快于随机读写**——顺序访问大概率落在同一磁道，寻道次数趋近于零。

> [!TIP] SSD 为什么能快几个数量级
> 它没有机械结构，寻道和旋转这两段直接消失，剩下的只有电子访问延迟。所以 SSD 的随机读写性能和顺序读写差距远小于 HDD。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：磁盘访问时间分解与优化方向">
<text class="ts" x="380" y="24" text-anchor="middle">机械盘慢在寻道与旋转</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">寻道</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">磁头移动</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">旋转</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">等待扇区</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">传输</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">读/写数据</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">调度</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">减少寻道</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">RAID</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">并行/冗余</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">SSD 改变了瓶颈，但带来写入放大</text>
</svg>
<figcaption>图 1：磁盘访问时间分解与优化方向</figcaption>
</figure>

## 二、调度算法

| 算法 | 特点 |
| --- | --- |
| FCFS | 公平但寻道长 |
| SSTF | 就近服务，可能饥饿 |
| SCAN（电梯） | 双向扫描，较均衡 |
| C-SCAN | 单向循环，等待更均匀 |

## 三、SSD 特点

- 无寻道与旋转，随机访问快；
- 以页为单位读写、以块为单位擦除；
- 写入放大与磨损均衡影响寿命；
- 接口多为 NVMe/PCIe，队列深度大。

## 四、RAID 基础

| 级别 | 特点 |
| --- | --- |
| RAID 0 | 条带化，性能高，无冗余 |
| RAID 1 | 镜像，可靠性高，容量减半 |
| RAID 5 | 分布式校验，允许坏一块 |
| RAID 6 | 双校验，允许坏两块 |
| RAID 10 | 镜像+条带，兼顾性能与可靠 |

## 例子：计算访问时间

```text
7200 RPM 磁盘，平均寻道 9 ms，传输 0.1 ms
平均旋转 = (60/7200)/2 ≈ 4.17 ms
T访问 ≈ 9 + 4.17 + 0.1 ≈ 13.27 ms

SSD 随机读约 0.1 ms，差距主要来自机械部件。
```

## 深化：SSD 不等于没有优化问题

- 顺序写仍比随机写快。
- 对齐到页边界能减少写放大。
- TRIM 帮助 SSD 提前回收无效页。

> [!TIP] RAID 不是备份
> RAID 提高可用性，但不能替代备份；误删除和勒索加密仍会丢失数据。

## 进阶：NVMe 队列

NVMe 针对 SSD 重新设计：

- 深队列（可达 64K 条命令）；
- 多队列与 CPU 核心亲和性绑定；
- 精简协议栈，减少锁与中断开销。

这解释了为什么 SSD 在深度并发下吞吐远高于 SATA/AHCI 接口。

## 常见坑

1. 把平均旋转延迟算成整圈时间
2. 认为 SSD 完全随机无差别
3. 把 RAID 当备份
4. 忽略写入放大
5. SSTF 不顾饥饿问题

## 自测题

> [!QUESTION] 机械磁盘访问时间由哪几部分组成？
> 寻道时间、旋转延迟与传输时间。

> [!QUESTION] 7200 RPM 磁盘平均旋转延迟约多少？
> 约 4.17 ms（转半圈时间）。

> [!QUESTION] SSD 为什么有写入放大？
> 以页写、以块擦；修改少量数据可能要搬移并重写整块。

> [!QUESTION] RAID 5 的特点是什么？
> 条带化加分布式校验，允许坏一块盘，容量利用率为 (N-1)/N。
