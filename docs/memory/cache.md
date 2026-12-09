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
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：主存地址切成 Tag、Index 与 Offset 三段，以及各段位宽的推算">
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
<figcaption>图 2：先算 Offset，再算 Index，Tag 是剩下的——顺序别反</figcaption>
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
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：Cache 访问流程，命中走快速路径，缺失触发调块">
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
<figcaption>图 1：Cache 访问流程，命中走快速路径，缺失触发调块</figcaption>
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

```text
Cache 容量 16 KB，块大小 64 B，4 路组相联
块数 = 16KB / 64B = 256
组数 = 256 / 4 = 64 → Index 需 6 位
Offset = log2(64) = 6 位
Tag 位数 = 32 - 6 - 6 = 20 位
```

## 深化：三种缺失

- 强制缺失：第一次访问，无法避免；
- 容量缺失：工作集大于 Cache；
- 冲突缺失：映射冲突，组相联可缓解。

> [!TIP] LRU 实现成本
> 组相联度越高，完整 LRU 硬件越贵；实际常用近似 LRU。

## 进阶：多级 Cache 与包含性

现代 CPU 有 L1/L2/L3 多级 Cache：

- L1 最小最快，常分指令与数据；
- L2/L3 更大但更慢；
- 包含性策略决定上层 Cache 内容是否也在下层。

平均访问时间要逐层展开：

```text
T = T_L1 + Miss_L1 × (T_L2 + Miss_L2 × T_mem)
```

局部命中率很高时，下层缺失率要乘以上层缺失率才是全局缺失率。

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
