---
level: 基础
tags: [易混概念, 对比, 复习]
summary: 组成原理常见易混概念对比：CF/OF、原码/补码、Cache/虚存、中断/DMA、CISC/RISC 等。
---

# 易混概念对比

> [!ABSTRACT] 一句话版本
> - 易混点通常不是定义不会，而是场景变了就分不清。
> - 复习时用「判断标准 + 典型例子」两层记忆，比单背定义牢靠。
> - 本页把最容易丢分的几组概念集中对比。

## 一、运算类

| 对比 | 判断标准 |
| --- | --- |
| CF vs OF | 无符号看进位，有符号看溢出 |
| 原码 vs 补码 | 补码加减统一，原码便于人读 |
| 算术右移 vs 逻辑右移 | 前者补符号位，后者补 0 |

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：易混概念的五个板块">
<text class="ts" x="380" y="24" text-anchor="middle">对比记忆比孤立记忆更有效</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="185" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="345" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="505" y="66" width="110" height="44" rx="9"/>
<rect class="b1" x="640" y="66" width="95" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="185" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="315" y1="88" x2="345" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="475" y1="88" x2="505" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="615" y1="88" x2="640" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">运算</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">CF/OF 补码</text>
<text class="ts" x="250" y="79" text-anchor="middle" dominant-baseline="middle">存储</text>
<text class="ts" x="250" y="98" text-anchor="middle" dominant-baseline="middle">Cache/TLB</text>
<text class="ts" x="410" y="79" text-anchor="middle" dominant-baseline="middle">CPU</text>
<text class="ts" x="410" y="98" text-anchor="middle" dominant-baseline="middle">周期/流水</text>
<text class="ts" x="560" y="79" text-anchor="middle" dominant-baseline="middle">I/O</text>
<text class="ts" x="560" y="98" text-anchor="middle" dominant-baseline="middle">中断/DMA</text>
<text class="ts" x="687" y="79" text-anchor="middle" dominant-baseline="middle">复习</text>
<text class="ts" x="687" y="98" text-anchor="middle" dominant-baseline="middle">判断标准</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">每组都要有判断标准和例子</text>
</svg>
<figcaption>图 1：易混概念的五个板块</figcaption>
</figure>

## 二、存储类

| 对比 | 判断标准 |
| --- | --- |
| Cache vs 虚存 | Cache 缓解 CPU-主存速度差；虚存提供大地址空间与保护 |
| TLB vs Cache | TLB 缓存地址映射；Cache 缓存数据 |
| SRAM vs DRAM | SRAM 快无需刷新；DRAM 密度高需刷新 |

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：几组易混概念各自解决的问题">
<text class="th" x="380" y="34" text-anchor="middle">易混概念：先问「它解决什么问题」</text>
<rect class="b1" x="40" y="60" width="160" height="70" rx="9"/>
<text class="tb" x="120" y="80" text-anchor="middle" dominant-baseline="middle">Cache</text>
<text class="ts" x="120" y="102" text-anchor="middle" dominant-baseline="middle">缓解 CPU 与</text>
<text class="ts" x="120" y="118" text-anchor="middle" dominant-baseline="middle">主存速度差</text>
<rect class="b2" x="215" y="60" width="160" height="70" rx="9"/>
<text class="tb" x="295" y="80" text-anchor="middle" dominant-baseline="middle">虚拟存储</text>
<text class="ts" x="295" y="102" text-anchor="middle" dominant-baseline="middle">提供大地址空间</text>
<text class="ts" x="295" y="118" text-anchor="middle" dominant-baseline="middle">与进程隔离</text>
<rect class="b3" x="390" y="60" width="160" height="70" rx="9"/>
<text class="tb" x="470" y="80" text-anchor="middle" dominant-baseline="middle">TLB</text>
<text class="ts" x="470" y="102" text-anchor="middle" dominant-baseline="middle">缓存地址映射</text>
<text class="ts" x="470" y="118" text-anchor="middle" dominant-baseline="middle">不是缓存数据</text>
<rect class="b5" x="565" y="60" width="165" height="70" rx="9"/>
<text class="tb" x="647" y="80" text-anchor="middle" dominant-baseline="middle">中断 / DMA</text>
<text class="ts" x="647" y="102" text-anchor="middle" dominant-baseline="middle">降低 CPU 参与</text>
<text class="ts" x="647" y="118" text-anchor="middle" dominant-baseline="middle">不是加快设备</text>
<text class="ta" x="380" y="158" text-anchor="middle">问「解决什么问题」，比背「有什么区别」管用</text>
<rect class="bg" x="40" y="176" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="194" text-anchor="middle" dominant-baseline="middle">Cache 和虚存都做「映射」，但一个为速度，一个为空间和保护</text>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">TLB 是虚存那条链路上的 Cache，别和数据 Cache 混为一谈</text>
</svg>
<figcaption>图 2：按"解决什么问题"归位，比按"有什么区别"记忆更不容易混</figcaption>
</figure>

**记这些对比有个更省力的办法：不要背"有什么区别"，而是问"它解决什么问题"。**

Cache 和虚拟存储表面上都在做「映射」，所以容易混；但一个是为了**速度**（缓解 CPU 与主存的速度差），一个是为了**空间和保护**（给每个进程一个大而独立的地址空间）。目的不同，设计自然就不同。

TLB 同理——它是**虚存那条链路上的 Cache**，缓存的是地址映射而不是数据，和数据 Cache 处在完全不同的位置上。

## 三、CPU 与 I/O

| 对比 | 判断标准 |
| --- | --- |
| 指令周期 vs 机器周期 vs 时钟周期 | 包含关系：指令 > 机器 > 时钟 |
| 中断 vs DMA | 中断处理事件，DMA 搬运数据 |
| CISC vs RISC | 指令复杂度与规整程度，不是性能高低 |
| 吞吐率 vs 延迟 | 单位时间完成量 vs 单次耗时 |

## 四、复习提示

- 每组概念写一句「什么时候用哪个」；
- 结合一道题验证判断标准；
- 考前只看这张表，不再通读教材。

## 例子：快速判断练习

```text
题目：程序从磁盘读 1 MB 数据到内存，用哪种方式？
答：DMA 负责搬运，传输完成后中断通知 CPU。

题目：有符号 127+1 结果异常，看哪个标志？
答：OF（同时 CF 可能为 0）。
```

## 深化：别只记定义

- 能说出区别还不够，要能在题目情境中选择。
- 把错题对应的易混组标出来，复习优先级更高。

> [!TIP] 主动回忆
> 合上书自问「TLB 和 Cache 有什么区别」，能说清才算掌握。

## 进阶：建立概念地图

把易混点放进一张「层次图」：

- 运算层：编码 → 溢出 → 移位；
- 存储层：层次 → 映射 → 转换；
- 执行层：指令 → 周期 → 流水线；
- 系统层：总线 → 中断 → DMA。

复习时从任一点出发，能说出它与上下层的关系，说明真正理解了。

## 常见坑

1. 把 CF 当 OF
2. 认为 Cache 与虚存是同一层机制
3. 把中断和 DMA 二选一理解
4. 认为 RISC 一定比 CISC 快
5. 忽略吞吐与延迟的区别

## 自测题

> [!QUESTION] CF 与 OF 的区别是什么？
> CF 用于无符号运算进位/借位；OF 用于有符号运算溢出。

> [!QUESTION] Cache 与虚拟存储的区别是什么？
> Cache 缓解 CPU 与主存速度差，由硬件管理；虚存提供大地址空间与保护，由 OS 与硬件共同管理。

> [!QUESTION] TLB 与 Cache 分别缓存什么？
> TLB 缓存页表项（地址映射），Cache 缓存数据或指令。

> [!QUESTION] 中断与 DMA 如何选择？
> 少量随机事件用中断；大块连续数据用 DMA，通常两者配合。
