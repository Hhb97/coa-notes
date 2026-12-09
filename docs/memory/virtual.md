---
level: 进阶
tags: [虚拟存储, 页表, TLB, 地址转换, 缺页]
summary: 虚拟存储器与分页机制：逻辑地址到物理地址的转换、页表项、TLB 与缺页处理流程。
---

# 虚拟存储与地址转换

> [!ABSTRACT] 一句话版本
> - 虚拟存储让每个进程拥有独立的地址空间，并由 OS 映射到物理内存。
> - 分页把地址空间切成固定大小的页，页表记录逻辑页到物理页框的映射。
> - TLB 缓存近期页表项，避免每次访存都查多级页表。

## 一、分页地址转换

```text
逻辑地址 = 页号 p + 页内偏移 d
物理地址 = 页框号 f + 页内偏移 d
```

页表按 p 查到 f，**偏移 d 原样不变**。页大小通常是 4 KB。

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：虚拟地址转换先查 TLB，缺失才查页表，页表项无效则缺页">
<text class="th" x="380" y="34" text-anchor="middle">地址转换：先查 TLB，缺失才查页表</text>
<rect class="b1" x="30" y="95" width="130" height="46" rx="9"/>
<text class="tb" x="95" y="111" text-anchor="middle" dominant-baseline="middle">虚拟地址</text>
<text class="ts" x="95" y="131" text-anchor="middle" dominant-baseline="middle">页号 | 偏移</text>
<line class="l" x1="160" y1="118" x2="200" y2="118" marker-end="url(#arr)"/>
<rect class="b3" x="200" y="95" width="140" height="46" rx="9"/>
<text class="tb" x="270" y="118" text-anchor="middle" dominant-baseline="middle">查 TLB</text>
<line class="la" x1="340" y1="105" x2="390" y2="76" marker-end="url(#arr-a)"/>
<rect class="b2" x="390" y="56" width="170" height="40" rx="8"/>
<text class="ts" x="475" y="76" text-anchor="middle" dominant-baseline="middle">命中：直接得帧号</text>
<line class="l" x1="340" y1="131" x2="390" y2="160" marker-end="url(#arr)"/>
<rect class="b4" x="390" y="140" width="170" height="40" rx="8"/>
<text class="ts" x="475" y="160" text-anchor="middle" dominant-baseline="middle">缺失：再查页表</text>
<line class="la" x1="560" y1="76" x2="600" y2="105" marker-end="url(#arr-a)"/>
<line class="l" x1="560" y1="160" x2="600" y2="131" marker-end="url(#arr)"/>
<rect class="b2" x="600" y="95" width="140" height="46" rx="9"/>
<text class="tb" x="670" y="118" text-anchor="middle" dominant-baseline="middle">物理地址</text>
<text class="ta" x="475" y="198" text-anchor="middle">页表项无效 → 缺页中断</text>
<rect class="bg" x="40" y="210" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="226" text-anchor="middle" dominant-baseline="middle">TLB 是页表的 Cache，命中率通常 99% 以上</text>
</svg>
<figcaption>图 2：TLB 命中是常态，查页表已经是慢路径，缺页更是</figcaption>
</figure>

偏移不变这一点很关键：它意味着地址转换**只换高位**，低 12 位（4 KB 页）直接透传。所以虚拟地址和物理地址的页内位置永远相同，这也是为什么页大小必须是 2 的幂。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：地址转换链路，TLB 命中时跳过内存中的页表查询">
<text class="ts" x="380" y="24" text-anchor="middle">虚拟存储 = 映射 + 按需调页 + 保护</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="180" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="335" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="490" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="635" y="66" width="100" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="180" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="310" y1="88" x2="335" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="465" y1="88" x2="490" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="610" y1="88" x2="635" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">逻辑地址</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">页号+偏移</text>
<text class="ts" x="245" y="79" text-anchor="middle" dominant-baseline="middle">TLB</text>
<text class="ts" x="245" y="98" text-anchor="middle" dominant-baseline="middle">快查页表项</text>
<text class="ts" x="400" y="79" text-anchor="middle" dominant-baseline="middle">页表</text>
<text class="ts" x="400" y="98" text-anchor="middle" dominant-baseline="middle">在内存</text>
<text class="ts" x="550" y="79" text-anchor="middle" dominant-baseline="middle">缺页？</text>
<text class="ts" x="550" y="98" text-anchor="middle" dominant-baseline="middle">磁盘调入</text>
<text class="ts" x="685" y="79" text-anchor="middle" dominant-baseline="middle">物理地址</text>
<text class="ts" x="685" y="98" text-anchor="middle" dominant-baseline="middle">页框+偏移</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">TLB 缓存页表项 · 缺页重新执行指令</text>
</svg>
<figcaption>图 1：地址转换链路，TLB 命中时跳过内存中的页表查询</figcaption>
</figure>

## 二、页表项内容

| 位 | 含义 |
| --- | --- |
| 有效位 | 页面是否在内存 |
| 物理页框号 | 映射目标 |
| 保护位 | 读/写/执行权限 |
| 脏位 | 页面是否被修改 |
| 访问位 | 最近是否被访问，用于置换算法 |

## 三、TLB

TLB 是页表项的 Cache。命中时直接得到页框号；缺失时查页表并更新 TLB。

> [!TIP] 有效访存时间
> `EMAT = 命中率×(TLB时间+访存) + 缺失率×(TLB时间+页表访问+访存)`

TLB 命中率通常很高，因为程序局部性同样作用于页号。

## 四、缺页处理流程

1. 页表有效位为 0，触发缺页异常；
2. OS 检查地址合法性；
3. 找空闲页框，没有则按置换算法淘汰；
4. 从磁盘读入页面，更新页表；
5. 重新执行被中断的指令。

## 例子：有效访存时间

```text
TLB 命中率 98%，TLB 查询 1 ns，内存访问 100 ns，
页表访问也算一次内存访问（100 ns）

EMAT ≈ 0.98×(1+100) + 0.02×(1+100+100)
     ≈ 99.02 + 4.02 ≈ 103 ns
```

## 深化：TLB 与 Cache 的区别

- TLB 缓存地址映射，Cache 缓存数据。
- 先查 TLB 得到物理地址，再查 Cache；两者命中率独立统计。
- 上下文切换时 TLB 可能需要刷新，带来性能损失。

> [!TIP] 页大小的影响
> 页越大，页表越小、TLB 命中率越高，但内部碎片和缺页传输量增大。

## 进阶：多级页表与大页

32 位地址、4 KB 页时单级页表有 2^20 项，占用 4 MB；64 位地址必须用多级页表按需分配。

大页（2 MB / 1 GB）减少页表层级与 TLB 压力，适合数据库与虚拟化场景，代价是内部碎片。组成原理考试通常考单级/二级页表计算，但要理解「多级是为了省空间」这一动机。

## 常见坑

1. 认为每次访存都要查页表
2. TLB 缺失等于缺页
3. 缺页后从下一条指令继续
4. 混淆页表项有效位与保护位
5. 忽略上下文切换的 TLB 成本

## 自测题

> [!QUESTION] 分页地址转换公式是什么？
> 逻辑地址 = 页号 + 页内偏移；物理地址 = 页框号 + 同一偏移。

> [!QUESTION] TLB 的作用是什么？
> 缓存近期使用的页表项，减少查内存页表的次数，降低地址转换延迟。

> [!QUESTION] TLB 缺失等于缺页吗？
> 不等于。TLB 缺失只是页表项不在快表，查内存页表即可；缺页是页面不在物理内存。

> [!QUESTION] 缺页处理最后为什么要重新执行指令？
> 因为触发缺页的访存尚未完成，重新执行才能正确读写数据。
