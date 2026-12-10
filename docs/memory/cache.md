---
level: 进阶
tags: [Cache, 映射, 替换算法, 写策略, 命中率]
summary: Cache 的直接映射、全相联与组相联，替换算法与写策略，以及平均访问时间计算。
---

# Cache 映射与替换

> [!ABSTRACT] 一句话版本
> - Cache 把主存块复制到快速小容量存储器中，利用局部性减少访存时间。
> - 映射方式决定主存块能放到 Cache 的哪些位置：直接映射最简单，全相联最灵活，组相联折中。
> - 写策略分写直达（write-through）与写回（write-back），影响一致性与带宽。

## 一、三种映射

| 方式 | 块放置位置 | 优点 | 缺点 |
| --- | --- | --- | --- |
| 直接映射 | 唯一 | 硬件简单、查找快 | 冲突缺失高 |
| 全相联 | 任意 | 冲突最少 | 比较器复杂 |
| 组相联 | 组内任意 | 折中 | 需要组索引与多路比较 |

地址划分：标记 Tag | 组索引 Index | 块内偏移 Offset。

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 1：主存地址切成 Tag、Index 与 Offset 三段，以及各段位宽的推算">
<text class="th" x="380" y="34" text-anchor="middle">地址怎么切：Tag | Index | Offset</text>
<rect class="b3" x="60" y="70" width="340" height="40" rx="8"/>
<text class="tb" x="230" y="90" text-anchor="middle" dominant-baseline="middle">Tag</text>
<rect class="b2" x="400" y="70" width="150" height="40" rx="8"/>
<text class="tb" x="475" y="90" text-anchor="middle" dominant-baseline="middle">Index</text>
<rect class="b1" x="550" y="70" width="150" height="40" rx="8"/>
<text class="tb" x="625" y="90" text-anchor="middle" dominant-baseline="middle">Offset</text>
<text class="ts" x="230" y="126" text-anchor="middle">20 位 · 比较用</text>
<text class="ts" x="475" y="126" text-anchor="middle">6 位 · 选组</text>
<text class="ts" x="625" y="126" text-anchor="middle">6 位 · 块内定位</text>
<rect class="bg" x="60" y="146" width="640" height="70" rx="9"/>
<text class="tm" x="380" y="166" text-anchor="middle" dominant-baseline="middle">块大小 64 B → Offset = log2(64) = 6</text>
<text class="tm" x="380" y="188" text-anchor="middle" dominant-baseline="middle">组数 = 16KB / 64B / 4 = 64 → Index = log2(64) = 6</text>
<text class="tm" x="380" y="208" text-anchor="middle" dominant-baseline="middle">Tag = 32 - 6 - 6 = 20</text>
<text class="ts" x="380" y="238" text-anchor="middle">换一个参数，三段位宽都要重算</text>
</svg>
<figcaption>图 1：先算 Offset，再算 Index，Tag 是剩下的——顺序别反</figcaption>
</figure>

**算位宽的顺序是固定的，别搞反**：先由块大小算 Offset，再由组数算 Index，Tag 是地址剩下的位。

```text
Offset 位数 = log2(块大小)
Index  位数 = log2(组数)，组数 = 总块数 / 相联度
Tag    位数 = 地址总位数 - Index - Offset
```

> [!NOTE] 直接映射和全相联只是组相联的两个极端
> 相联度 = 1 就是直接映射（组数 = 块数，Index 最长）；相联度 = 块数就是全相联（组数 = 1，Index 为 0 位，全靠 Tag 比较）。记住这一点，三种映射只需要记一个公式。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：Cache 访问流程，命中走快速路径，缺失触发调块">
<text class="ts" x="380" y="24" text-anchor="middle">映射决定放哪，替换决定挤谁，写策略决定何时写回</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="180" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="335" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="490" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="635" y="66" width="100" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="180" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="310" y1="88" x2="335" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="465" y1="88" x2="490" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="610" y1="88" x2="635" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">主存地址</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">Tag|Index|Offset</text>
<text class="ts" x="245" y="79" text-anchor="middle" dominant-baseline="middle">查 Cache</text>
<text class="ts" x="245" y="98" text-anchor="middle" dominant-baseline="middle">比较 Tag</text>
<text class="ts" x="400" y="79" text-anchor="middle" dominant-baseline="middle">命中？</text>
<text class="ts" x="400" y="98" text-anchor="middle" dominant-baseline="middle">取数据</text>
<text class="ts" x="550" y="79" text-anchor="middle" dominant-baseline="middle">缺失</text>
<text class="ts" x="550" y="98" text-anchor="middle" dominant-baseline="middle">调块/替换</text>
<text class="ts" x="685" y="79" text-anchor="middle" dominant-baseline="middle">写策略</text>
<text class="ts" x="685" y="98" text-anchor="middle" dominant-baseline="middle">写回/直达</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">Tavg = 命中时间 + 缺失率×缺失惩罚</text>
</svg>
<figcaption>图 2：Cache 访问流程，命中走快速路径，缺失触发调块</figcaption>
</figure>

## 二、替换算法

- **LRU**：替换最近最少使用；效果好但硬件复杂；
- **FIFO**：替换最早进入；简单但可能替换常用块；
- **随机**：实现简单，效果通常接近 FIFO。

直接映射无需替换算法（位置唯一）。

## 三、写策略

**写直达**：写 Cache 同时写主存，一致性好但写带宽高。

**写回**：只写 Cache，块被替换时才写回主存，带宽低但需要脏位。

写缺失时还有两种策略：写分配（调入块后写）与不写分配（直接写主存）。

## 四、性能计算

```text
Tavg = 命中时间 + 缺失率 × 缺失惩罚
```

例：命中 1 ns，缺失率 5%，缺失惩罚 100 ns：

`Tavg = 1 + 0.05×100 = 6 ns`

> [!TIP] 区分指令 Cache 与数据 Cache
> 分离式 Cache 可并行取指与取数，统一 Cache 容量利用率更高。

## 例子：Cache 参数计算

一个 32 KB、4 路组相联、块大小 64 B 的 Cache，32 位地址：

```text
组数 = 32 KB ÷ (64 B × 4) = 128 组
块内偏移 = log2(64)  = 6 位
组索引   = log2(128) = 7 位
标记     = 32 - 6 - 7 = 19 位
```

某程序访存 1000 次、缺失 40 次，命中时间 1 ns、缺失惩罚 100 ns：

```text
缺失率 4%，平均访存 = 1 + 0.04 × 100 = 5 ns
```

现在把命中率从 96% 降到 90%：

```text
缺失率 10%，平均访存 = 1 + 0.10 × 100 = 11 ns
```

**命中率只降了 6 个百分点，平均访存翻了一倍多。**

这就是为什么调优时要看**缺失率**而不是命中率：4% 到 10% 是 2.5 倍的关系，一眼就看得出严重性；而 96% 到 90% 看起来「只差一点」，很容易被忽略。

一条实用的换算：缺失惩罚是命中时间的 100 倍时，**缺失率每增加 1 个百分点，平均访存就增加一个命中时间的量级**。

## 深化：三种缺失

- 强制缺失：第一次访问，无法避免；
- 容量缺失：工作集大于 Cache；
- 冲突缺失：映射冲突，组相联可缓解。

> [!TIP] LRU 实现成本
> 组相联度越高，完整 LRU 硬件越贵；实际常用近似 LRU。

## 进阶：三种映射方式的真实差别

映射方式决定的只有一件事：**同一个组里能放几个块**。它只影响冲突失效，对另外两类失效毫无帮助。

<figure class="fig">
<svg viewBox="0 0 760 294" class="dg" role="img" aria-label="图 3：同一串访问序列在三种映射方式下的命中次数">
<text class="th" x="380" y="28" text-anchor="middle">同一串访问，三种映射的命中情况</text>
<text class="ts" x="380" y="54" text-anchor="middle">访问块号序列：0、8、0、8、2，Cache 共 8 块</text>
<rect class="b4" x="40" y="72" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="91" text-anchor="middle" dominant-baseline="middle">直接映射</text>
<text class="ta" x="250" y="96">0 和 8 落在同一行，反复冲突，命中 1 次</text>
<rect class="b3" x="40" y="118" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="137" text-anchor="middle" dominant-baseline="middle">二路组相联</text>
<text class="ta" x="250" y="142">0 和 8 可以共存，命中 3 次</text>
<rect class="b2" x="40" y="164" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="183" text-anchor="middle" dominant-baseline="middle">全相联</text>
<text class="ta" x="250" y="188">只要没满就不冲突，命中 3 次</text>
<text class="ta" x="380" y="226" text-anchor="middle">差别只在 0 和 8 这一对，而它们恰好是程序里最常见的步长</text>
<rect class="bg" x="40" y="240" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="258" text-anchor="middle" dominant-baseline="middle">组相联买的是「冲突失效」这一类，不是「更高级」</text>
<text class="ts" x="380" y="278" text-anchor="middle" dominant-baseline="middle">容量失效和强制失效，再高的相联度也救不了</text>
</svg>
<figcaption>图 3：相联度只对第三类失效有效，另外两类要靠别的手段</figcaption>
</figure>

三类失效与各自的解法，对应关系是固定的：

| 失效类型 | 原因 | 有效手段 | 无效手段 |
| --- | --- | --- | --- |
| 强制失效 | 第一次访问 | 加大块、预取 | 提高相联度 |
| 容量失效 | 工作集超过容量 | 加大容量、分块算法 | 提高相联度 |
| 冲突失效 | 组满了但别处还空着 | **提高相联度**、改数据布局 | 加大块 |

相联度也不是越高越好：每提高一倍，比较器数量翻倍、命中延迟上升。实际设计里 L1 常用 4 到 8 路（延迟优先），L2、L3 用 8 到 16 路（命中率优先）——**这个梯度本身就说明相联度是在拿延迟换命中率**。

## 常见坑

1. 直接映射却讨论替换算法
2. 写回策略忘记脏位
3. 把缺失率当命中率
4. 平均访问时间漏掉命中时间
5. 认为全相联一定最快

## 自测题

> [!QUESTION] 三种 Cache 映射方式的区别是什么？
> 直接映射每个块只有唯一位置；全相联可放任意位置；组相联先选组再在组内任意放。

> [!QUESTION] 写直达与写回的区别是什么？
> 写直达同时写主存，一致性好但带宽高；写回只写 Cache，替换时才写回，需要脏位。

> [!QUESTION] 平均访问时间公式是什么？
> Tavg = 命中时间 + 缺失率 × 缺失惩罚。

> [!QUESTION] Cache 缺失有哪三类？
> 强制缺失（首次访问）、容量缺失（工作集过大）、冲突缺失（映射冲突）。
