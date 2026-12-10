#!/usr/bin/env python3
"""组成原理：存储系统 4 篇。"""
from pagegen import write, fig

# 页内第二张图：手写 SVG（pagegen.fig 只支持单行方块流程图）。
# 注意 <figure> 内部不能有空行，check.py 会校验。
FIG_HIERARCHY = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：存储层次金字塔，每下一层容量变大、速度变慢">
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
<figcaption>图 2：层次结构能成立，靠的是局部性让大部分访问不往下走</figcaption>
</figure>'''

FIG_DRAM_ROW = '''<figure class="fig">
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
</figure>'''

FIG_CACHE_ADDR = '''<figure class="fig">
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
</figure>'''

FIG_VIRTUAL_ADDR = '''<figure class="fig">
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
</figure>'''

write(
 'memory/hierarchy','基础',['存储层次','局部性','命中率','平均访问时间'],
 '寄存器—Cache—主存—辅存的层次结构，时间局部性与空间局部性，以及层次化设计为什么可行。',
 '存储层次与局部性原理',
 ['不同存储器在速度、容量、成本上无法同时最优，因此用层次结构组合。',
  '程序具有局部性：最近访问的数据很可能再次访问（时间局部性），相邻数据很可能被访问（空间局部性）。',
  '层次结构把「经常用的放快的、不常用的放便宜的」，在成本约束下逼近理想速度。'],
 [
  ('## 一、典型层次',
   '```text\n寄存器 → L1 Cache → L2 Cache → L3 Cache → 主存 →  SSD → 磁盘/网络\n   快、小、贵                                    慢、大、便宜\n```\n\n'
   '越靠近 CPU：速度越快、容量越小、每字节成本越高。\n\n'
   + FIG_HIERARCHY + '\n\n'
   '**相邻两层通常差 10～100 倍**，这正是层次结构能成立的前提：只要绝大多数访问都停在上层，'
   '整体表现就接近最快那一层，而成本接近最便宜那一层。\n\n'
   '为什么"绝大多数访问能停在上层"？靠的是下一节的**局部性原理**——这是整个存储层次的理论基石，'
   '不是经验性的观察。'),
  ('## 二、局部性原理',
   '- **时间局部性**：刚访问过的数据很快会再访问（循环变量）；\n'
   '- **空间局部性**：访问某地址后，附近地址很可能被访问（数组遍历）。\n\n'
   'Cache 利用空间局部性一次调入一整块；虚拟存储利用局部性只把部分页面放内存。'),
  ('## 三、评价指标',
   '```text\n命中率 H = 命中次数 / 总访问次数\n平均访问时间 Tavg = H × T快 + (1-H) × T慢\n```\n\n'
   '若命中 95% 的 L1（1 ns），未命中访问主存（100 ns）：\n\n'
   '`Tavg = 0.95×1 + 0.05×100 = 5.95 ns`\n\n'
   '> [!TIP] 命中率的杠杆\n> 慢速层与快速层速度差越大，命中率的小幅提升收益越明显。'),
  ('## 四、设计权衡',
   '| 参数 | 增大后 | 代价 |\n| --- | --- | --- |\n'
   '| Cache 容量 | 命中率上升 | 成本与查找延迟上升 |\n'
   '| 块大小 | 空间局部性利用更好 | 缺失惩罚增大 |\n'
   '| 相联度 | 冲突缺失减少 | 硬件复杂度上升 |'),
 ],
 fig([(25,66,120,44,'寄存器','<1 ns','b1'),(170,66,120,44,'L1 Cache','~1 ns','b2'),
      (315,66,120,44,'L2/L3','几 ns','b3'),(460,66,120,44,'主存','~100 ns','b5'),
      (605,66,130,44,'SSD/磁盘','μs~ms','b1')],
     [(145,88,170,88,'l'),(290,88,315,88,'l'),(435,88,460,88,'l'),(580,88,605,88,'l')],
     '图 1：存储层次，越往上越快越小越贵',
     head='局部性是层次结构成立的前提',foot='Tavg = H×T快 + (1-H)×T慢'),
 ('命中率不是唯一指标',
  ['缺失惩罚（miss penalty）同样重要；大块虽然提高命中率，但一次缺失更慢。',
   '平均访问时间要区分「命中时间」与「缺失损失」。',
   '真实程序的工作集大小决定哪一层最有效。'],
 ('写程序也要考虑局部性', '按行遍历二维数组比按列遍历快，正是因为空间局部性。')),
 ['认为容量越大一定越快', '忽略缺失惩罚', '把命中率当唯一优化目标',
  '混淆时间局部性与空间局部性', '平均访问时间忘乘命中率'],
 [('存储层次结构为什么有效？',
   '程序具有时间局部性与空间局部性，把常用数据放在快速层可在合理成本下获得接近快速层的速度。'),
  ('平均访问时间公式是什么？',
   'Tavg = H×T快 + (1-H)×T慢，其中 H 是在快速层的命中率。'),
  ('增大 Cache 块大小的影响是什么？',
   '更好利用空间局部性、提高命中率，但一次缺失的传输时间变长，缺失惩罚增大。'),
  ('时间局部性与空间局部性区别是什么？',
   '时间局部性是同一数据近期可能再访问；空间局部性是相邻地址近期可能被访问。')],
 example=('局部性对程序的影响', '''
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
'''),
 advanced=('层次结构的两条假设', '''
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
''')
)

write(
 'memory/dram','进阶',['DRAM','SRAM','刷新','主存','DDR'],
 'SRAM 与 DRAM 的差异、DRAM 刷新与行列地址复用、主存组织与带宽计算。',
 '主存与 DRAM',
 ['SRAM 速度快、无需刷新、成本高，适合 Cache；DRAM 密度高、便宜、需要刷新，适合主存。',
  'DRAM 用电容存电荷表示 bit，电荷会泄漏，必须周期性刷新。',
  'DRAM 地址分行列复用，行缓冲命中能显著降低延迟。'],
 [
  ('## 一、SRAM vs DRAM',
   '| 特性 | SRAM | DRAM |\n| --- | --- | --- |\n'
   '| 存储单元 | 触发器（6 管） | 电容+晶体管（1T1C） |\n'
   '| 刷新 | 不需要 | 必须周期刷新 |\n'
   '| 速度 | 快 | 较慢 |\n'
   '| 密度/成本 | 低密度高成本 | 高密度低成本 |\n'
   '| 用途 | Cache | 主存 |\n\n'
   + FIG_DRAM_ROW + '\n\n'
   'DRAM 的地址是**行列复用**的：先用 RAS 激活一整行读进行缓冲（慢，几十 ns），'
   '再用 CAS 从行缓冲里取某一列（快得多）。\n\n'
   '这解释了一个常被当成"玄学"的现象：**顺序访问比随机访问快很多**。'
   '顺序访问大概率落在同一行，只需要一次行激活；随机访问几乎每次都要换行，'
   '每次都付那笔昂贵的激活开销。数组按行遍历比按列遍历快，根源就在这里。'),
  ('## 二、DRAM 刷新',
   '电容电荷随时间泄漏，必须每隔一段时间读取并重写。常见刷新方式：\n\n'
   '- **集中刷新**：集中完成，产生死时间；\n'
   '- **分散刷新**：每周期刷新一行，无死时间但周期长；\n'
   '- **异步刷新**：按最大间隔分散插入，最常用。\n\n'
   '> [!NOTE] 刷新与访问冲突\n> 刷新期间不能正常读写，刷新策略会影响有效带宽。'),
  ('## 三、行列地址复用',
   'DRAM 地址分为行地址与列地址，共用一组地址线分两次送入。\n\n'
   '选中一行后整行数据进入行缓冲；后续访问同一行的其他列称为**行命中**，延迟更低。'),
  ('## 四、主存带宽',
   '```text\n带宽 = 数据总线宽度 × 时钟频率 × 每周期传输次数\n```\n\n'
   'DDR 在时钟上升沿和下降沿都传数据，等效翻倍。64 位 DDR4-3200：\n\n'
   '`8 B × 3200 MT/s ≈ 25.6 GB/s`\n\n'
   '多通道（双通道/四通道）进一步线性提升带宽。'),
 ],
 fig([(25,66,130,44,'行地址','RAS','b1'),(180,66,130,44,'列地址','CAS','b2'),
      (335,66,130,44,'行缓冲','命中更快','b3'),(490,66,120,44,'数据输出','64 bit','b5'),
      (635,66,100,44,'内存控制器','调度刷新','b1')],
     [(155,88,180,88,'l'),(310,88,335,88,'l'),(465,88,490,88,'l'),(610,88,635,88,'l')],
     '图 1：DRAM 访问流程，行缓冲命中是关键优化点',
     head='DRAM 密度高，但需要刷新与行列复用',foot='SRAM 做 Cache · DRAM 做主存 · 带宽看位宽×频率'),
 ('带宽不等于实际吞吐',
  ['理论带宽假设连续传输；随机访问受行命中率与刷新影响。',
   'CPU 与内存频率不匹配时会插入等待周期。',
   'NUMA 架构下访问远端内存延迟更高。'],
 ('单位别写错', 'DDR4-3200 的 3200 是 MT/s，不是 MHz；计算时注意 64 位 = 8 字节。')),
 ['认为 DRAM 不需要刷新', '把 SRAM 当主存', '忽略行缓冲命中',
  '带宽计算忘乘每周期传输次数', '混淆 MT/s 与 MHz'],
 [('SRAM 与 DRAM 的主要区别是什么？',
   'SRAM 用触发器、不需刷新、快且贵，适合 Cache；DRAM 用电容器、需刷新、密度高，适合主存。'),
  ('为什么 DRAM 需要刷新？',
   '电容电荷会泄漏，必须周期性读取并重写以维持数据。'),
  ('行缓冲命中为什么更快？',
   '同一行已激活，无需重新发送行地址与等待行激活，直接按列读取。'),
  ('64 位 DDR4-3200 理论带宽约多少？',
   '8 B × 3200 MT/s ≈ 25.6 GB/s；双通道约 51.2 GB/s。')],
 example=('带宽计算', '''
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
'''),
 advanced=('时序分解与行缓冲', '''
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
''')
)

write(
 'memory/cache','进阶',['Cache','映射','替换算法','写策略','命中率'],
 'Cache 的直接映射、全相联与组相联，替换算法与写策略，以及平均访问时间计算。',
 'Cache 映射与替换',
 ['Cache 把主存块复制到快速小容量存储器中，利用局部性减少访存时间。',
  '映射方式决定主存块能放到 Cache 的哪些位置：直接映射最简单，全相联最灵活，组相联折中。',
  '写策略分写直达（write-through）与写回（write-back），影响一致性与带宽。'],
 [
  ('## 一、三种映射',
   '| 方式 | 块放置位置 | 优点 | 缺点 |\n| --- | --- | --- | --- |\n'
   '| 直接映射 | 唯一 | 硬件简单、查找快 | 冲突缺失高 |\n'
   '| 全相联 | 任意 | 冲突最少 | 比较器复杂 |\n'
   '| 组相联 | 组内任意 | 折中 | 需要组索引与多路比较 |\n\n'
   '地址划分：标记 Tag | 组索引 Index | 块内偏移 Offset。\n\n'
   + FIG_CACHE_ADDR + '\n\n'
   '**算位宽的顺序是固定的，别搞反**：先由块大小算 Offset，再由组数算 Index，Tag 是地址剩下的位。\n\n'
   '```text\n'
   'Offset 位数 = log2(块大小)\n'
   'Index  位数 = log2(组数)，组数 = 总块数 / 相联度\n'
   'Tag    位数 = 地址总位数 - Index - Offset\n'
   '```\n\n'
   '> [!NOTE] 直接映射和全相联只是组相联的两个极端\n'
   '> 相联度 = 1 就是直接映射（组数 = 块数，Index 最长）；相联度 = 块数就是全相联'
   '（组数 = 1，Index 为 0 位，全靠 Tag 比较）。记住这一点，三种映射只需要记一个公式。'),
  ('## 二、替换算法',
   '- **LRU**：替换最近最少使用；效果好但硬件复杂；\n'
   '- **FIFO**：替换最早进入；简单但可能替换常用块；\n'
   '- **随机**：实现简单，效果通常接近 FIFO。\n\n'
   '直接映射无需替换算法（位置唯一）。'),
  ('## 三、写策略',
   '**写直达**：写 Cache 同时写主存，一致性好但写带宽高。\n\n'
   '**写回**：只写 Cache，块被替换时才写回主存，带宽低但需要脏位。\n\n'
   '写缺失时还有两种策略：写分配（调入块后写）与不写分配（直接写主存）。'),
  ('## 四、性能计算',
   '```text\nTavg = 命中时间 + 缺失率 × 缺失惩罚\n```\n\n'
   '例：命中 1 ns，缺失率 5%，缺失惩罚 100 ns：\n\n'
   '`Tavg = 1 + 0.05×100 = 6 ns`\n\n'
   '> [!TIP] 区分指令 Cache 与数据 Cache\n> 分离式 Cache 可并行取指与取数，统一 Cache 容量利用率更高。'),
 ],
 fig([(25,66,130,44,'主存地址','Tag|Index|Offset','b1'),(180,66,130,44,'查 Cache','比较 Tag','b2'),
      (335,66,130,44,'命中？','取数据','b3'),(490,66,120,44,'缺失','调块/替换','b5'),
      (635,66,100,44,'写策略','写回/直达','b1')],
     [(155,88,180,88,'l'),(310,88,335,88,'l'),(465,88,490,88,'l'),(610,88,635,88,'l')],
     '图 1：Cache 访问流程，命中走快速路径，缺失触发调块',
     head='映射决定放哪，替换决定挤谁，写策略决定何时写回',
     foot='Tavg = 命中时间 + 缺失率×缺失惩罚'),
 ('三种缺失',
  ['强制缺失：第一次访问，无法避免；',
   '容量缺失：工作集大于 Cache；',
   '冲突缺失：映射冲突，组相联可缓解。'],
 ('LRU 实现成本', '组相联度越高，完整 LRU 硬件越贵；实际常用近似 LRU。')),
 ['直接映射却讨论替换算法', '写回策略忘记脏位', '把缺失率当命中率',
  '平均访问时间漏掉命中时间', '认为全相联一定最快'],
 [('三种 Cache 映射方式的区别是什么？',
   '直接映射每个块只有唯一位置；全相联可放任意位置；组相联先选组再在组内任意放。'),
  ('写直达与写回的区别是什么？',
   '写直达同时写主存，一致性好但带宽高；写回只写 Cache，替换时才写回，需要脏位。'),
  ('平均访问时间公式是什么？',
   'Tavg = 命中时间 + 缺失率 × 缺失惩罚。'),
  ('Cache 缺失有哪三类？',
   '强制缺失（首次访问）、容量缺失（工作集过大）、冲突缺失（映射冲突）。')],
 example=('Cache 参数计算', '''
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
'''),
 advanced=('三种映射方式的真实差别', '''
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
''')
)

write(
 'memory/virtual','进阶',['虚拟存储','页表','TLB','地址转换','缺页'],
 '虚拟存储器与分页机制：逻辑地址到物理地址的转换、页表项、TLB 与缺页处理流程。',
 '虚拟存储与地址转换',
 ['虚拟存储让每个进程拥有独立的地址空间，并由 OS 映射到物理内存。',
  '分页把地址空间切成固定大小的页，页表记录逻辑页到物理页框的映射。',
  'TLB 缓存近期页表项，避免每次访存都查多级页表。'],
 [
  ('## 一、分页地址转换',
   '```text\n逻辑地址 = 页号 p + 页内偏移 d\n物理地址 = 页框号 f + 页内偏移 d\n```\n\n'
   '页表按 p 查到 f，**偏移 d 原样不变**。页大小通常是 4 KB。\n\n'
   + FIG_VIRTUAL_ADDR + '\n\n'
   '偏移不变这一点很关键：它意味着地址转换**只换高位**，低 12 位（4 KB 页）直接透传。'
   '所以虚拟地址和物理地址的页内位置永远相同，这也是为什么页大小必须是 2 的幂。'),
  ('## 二、页表项内容',
   '| 位 | 含义 |\n| --- | --- |\n'
   '| 有效位 | 页面是否在内存 |\n'
   '| 物理页框号 | 映射目标 |\n'
   '| 保护位 | 读/写/执行权限 |\n'
   '| 脏位 | 页面是否被修改 |\n'
   '| 访问位 | 最近是否被访问，用于置换算法 |'),
  ('## 三、TLB',
   'TLB 是页表项的 Cache。命中时直接得到页框号；缺失时查页表并更新 TLB。\n\n'
   '> [!TIP] 有效访存时间\n> `EMAT = 命中率×(TLB时间+访存) + 缺失率×(TLB时间+页表访问+访存)`\n\n'
   'TLB 命中率通常很高，因为程序局部性同样作用于页号。'),
  ('## 四、缺页处理流程',
   '1. 页表有效位为 0，触发缺页异常；\n'
   '2. OS 检查地址合法性；\n'
   '3. 找空闲页框，没有则按置换算法淘汰；\n'
   '4. 从磁盘读入页面，更新页表；\n'
   '5. 重新执行被中断的指令。'),
 ],
 fig([(25,66,130,44,'逻辑地址','页号+偏移','b1'),(180,66,130,44,'TLB','快查页表项','b2'),
      (335,66,130,44,'页表','在内存','b3'),(490,66,120,44,'缺页？','磁盘调入','b5'),
      (635,66,100,44,'物理地址','页框+偏移','b1')],
     [(155,88,180,88,'l'),(310,88,335,88,'l'),(465,88,490,88,'l'),(610,88,635,88,'l')],
     '图 1：地址转换链路，TLB 命中时跳过内存中的页表查询',
     head='虚拟存储 = 映射 + 按需调页 + 保护',foot='TLB 缓存页表项 · 缺页重新执行指令'),
 ('TLB 与 Cache 的区别',
  ['TLB 缓存地址映射，Cache 缓存数据。',
   '先查 TLB 得到物理地址，再查 Cache；两者命中率独立统计。',
   '上下文切换时 TLB 可能需要刷新，带来性能损失。'],
 ('页大小的影响', '页越大，页表越小、TLB 命中率越高，但内部碎片和缺页传输量增大。')),
 ['认为每次访存都要查页表', 'TLB 缺失等于缺页', '缺页后从下一条指令继续',
  '混淆页表项有效位与保护位', '忽略上下文切换的 TLB 成本'],
 [('分页地址转换公式是什么？',
   '逻辑地址 = 页号 + 页内偏移；物理地址 = 页框号 + 同一偏移。'),
  ('TLB 的作用是什么？',
   '缓存近期使用的页表项，减少查内存页表的次数，降低地址转换延迟。'),
  ('TLB 缺失等于缺页吗？',
   '不等于。TLB 缺失只是页表项不在快表，查内存页表即可；缺页是页面不在物理内存。'),
  ('缺页处理最后为什么要重新执行指令？',
   '因为触发缺页的访存尚未完成，重新执行才能正确读写数据。')],
 example=('有效访存时间', '''
一个典型配置：TLB 命中率 98%、TLB 查询 1 ns、两级页表各 100 ns、访存 100 ns、缺页率万分之一、缺页处理 5 ms。

三条路径各自的耗时：

```text
TLB 命中        : 1 + 100                 = 101 ns     概率 98%
TLB 未命中、页在内存: 1 + 100×2 + 100      = 301 ns     概率 1.99%
缺页            : 约 5 ms = 5,000,000 ns             概率 0.01%
```

有效访存时间：

```text
0.98   × 101       =  98.98 ns
0.0199 × 301       =   5.99 ns
0.0001 × 5,000,000 = 500.00 ns
                     ─────────
                      604.97 ns
```

**万分之一的缺页率，贡献了 83% 的时间。**

这个数字把优先级摆得很清楚：TLB 命中率从 98% 提到 99.5%，只能省下约 4.5 ns；而把缺页率从万分之一降到十万分之一，能省 450 ns。

所以虚拟存储的调优顺序是：**先保证工作集装得下物理内存**（别缺页），再谈 TLB 和页表。顺序反了的话，TLB 优化得再好，一次缺页就把收益全吃掉。
'''),
 advanced=('一次访存最坏要走几步', '''
上面那三条路径画出来，量级差异更直观：

<figure class="fig">
<svg viewBox="0 0 760 268" class="dg" role="img" aria-label="图 3：一次访存从 TLB 命中到缺页读盘的四级路径与量级">
<text class="th" x="380" y="28" text-anchor="middle">一次访存，最坏要走四步</text>
<rect class="b2" x="20" y="66" width="165" height="52" rx="8"/>
<text class="ts" x="102" y="84" text-anchor="middle" dominant-baseline="middle">① 查 TLB</text>
<text class="ts" x="102" y="104" text-anchor="middle" dominant-baseline="middle">命中约 1 ns</text>
<line class="l" x1="185" y1="92" x2="203" y2="92" marker-end="url(#arr)"/>
<rect class="b3" x="205" y="66" width="165" height="52" rx="8"/>
<text class="ts" x="287" y="84" text-anchor="middle" dominant-baseline="middle">② 查页表</text>
<text class="ts" x="287" y="104" text-anchor="middle" dominant-baseline="middle">多级，约 200 ns</text>
<line class="l" x1="370" y1="92" x2="388" y2="92" marker-end="url(#arr)"/>
<rect class="b4" x="390" y="66" width="165" height="52" rx="8"/>
<text class="ts" x="472" y="84" text-anchor="middle" dominant-baseline="middle">③ 缺页中断</text>
<text class="ts" x="472" y="104" text-anchor="middle" dominant-baseline="middle">进内核，约 5 微秒</text>
<line class="l" x1="555" y1="92" x2="573" y2="92" marker-end="url(#arr)"/>
<rect class="b4" x="575" y="66" width="165" height="52" rx="8"/>
<text class="ts" x="657" y="84" text-anchor="middle" dominant-baseline="middle">④ 读磁盘</text>
<text class="ts" x="657" y="104" text-anchor="middle" dominant-baseline="middle">约 5 毫秒</text>
<text class="ta" x="380" y="146" text-anchor="middle">四步之间差了六个数量级：1 ns 到 5 ms</text>
<rect class="bg" x="40" y="162" width="680" height="98" rx="9"/>
<text class="th" x="380" y="182" text-anchor="middle">所以优化顺序是固定的</text>
<text class="ts" x="380" y="206" text-anchor="middle">先保证不缺页：控制工作集，别让它超过物理内存</text>
<text class="ts" x="380" y="228" text-anchor="middle">再保证 TLB 命中：用大页、减少活跃页数</text>
<text class="ts" x="380" y="250" text-anchor="middle">最后才看页表层级，它只在 TLB 未命中时才生效</text>
</svg>
<figcaption>图 3：顺序反了的话，前两项优化会被一次缺页全部吃掉</figcaption>
</figure>

**大页（huge page）是 TLB 这一层性价比最高的手段。** 4 KB 页时，1 GB 的工作集需要 26 万个页表项，TLB 根本装不下；换成 2 MB 的大页，只要 512 个表项，TLB 命中率能从百分之几十升到接近 100%。

代价有两个：内部碎片变大（一个 2 MB 页里只用 4 KB 也要占满），以及换页粒度变粗（换出一个大页要写 2 MB）。所以它适合**工作集大且连续**的场景——数据库缓冲池、大数组计算；不适合小对象零散分配的场景。
''')
)

print('coa memory done')
