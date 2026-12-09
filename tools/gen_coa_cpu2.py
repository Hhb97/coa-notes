#!/usr/bin/env python3
"""组成原理：流水线 2 篇 + 总线 2 篇。"""
from pagegen import write, fig

# 页内第二张图：手写 SVG（pagegen.fig 只支持单行方块流程图）。
# 注意 <figure> 内部不能有空行，check.py 会校验。
FIG_PIPELINE_CHART = '''<figure class="fig">
<svg viewBox="0 0 760 274" class="dg" role="img" aria-label="图 2：五条指令在五段流水线上的时空图">
<text class="th" x="380" y="34" text-anchor="middle">时空图：5 条指令，9 个周期跑完</text>
<text class="ts" x="160" y="62" text-anchor="middle">1</text>
<text class="ts" x="220" y="62" text-anchor="middle">2</text>
<text class="ts" x="280" y="62" text-anchor="middle">3</text>
<text class="ts" x="340" y="62" text-anchor="middle">4</text>
<text class="ts" x="400" y="62" text-anchor="middle">5</text>
<text class="ts" x="460" y="62" text-anchor="middle">6</text>
<text class="ts" x="520" y="62" text-anchor="middle">7</text>
<text class="ts" x="580" y="62" text-anchor="middle">8</text>
<text class="ts" x="640" y="62" text-anchor="middle">9</text>
<text class="ts" x="40" y="84" dominant-baseline="middle">I1</text>
<rect class="b1" x="130" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="160" y="84" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="190" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="220" y="84" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="250" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="280" y="84" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="310" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="340" y="84" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="370" y="70" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="84" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="40" y="116" dominant-baseline="middle">I2</text>
<rect class="b1" x="190" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="220" y="116" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="250" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="280" y="116" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="310" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="340" y="116" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="370" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="116" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="430" y="102" width="60" height="28" rx="5"/>
<text class="tm" x="460" y="116" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="40" y="148" dominant-baseline="middle">I3</text>
<rect class="b1" x="250" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="280" y="148" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="310" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="340" y="148" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="370" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="148" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="430" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="460" y="148" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="490" y="134" width="60" height="28" rx="5"/>
<text class="tm" x="520" y="148" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="40" y="180" dominant-baseline="middle">I4</text>
<rect class="b1" x="310" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="340" y="180" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="370" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="180" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="430" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="460" y="180" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="490" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="520" y="180" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="550" y="166" width="60" height="28" rx="5"/>
<text class="tm" x="580" y="180" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="40" y="212" dominant-baseline="middle">I5</text>
<rect class="b1" x="370" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="400" y="212" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b2" x="430" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="460" y="212" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="490" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="520" y="212" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b5" x="550" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="580" y="212" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b4" x="610" y="198" width="60" height="28" rx="5"/>
<text class="tm" x="640" y="212" text-anchor="middle" dominant-baseline="middle">WB</text>
<rect class="bg" x="40" y="236" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="250" text-anchor="middle" dominant-baseline="middle">前 4 个周期在填充，后 4 个在排空，中间才是满负荷</text>
</svg>
<figcaption>图 2：总周期数 = k + (n-1)，图里就是 5 + 4 = 9</figcaption>
</figure>'''

FIG_FORWARDING = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：转发能消除普通数据冒险，但 load-use 冒险仍需停顿一拍">
<text class="th" x="380" y="34" text-anchor="middle">转发能救普通数据冒险，救不了 load-use</text>
<text class="ts" x="40" y="78" dominant-baseline="middle">普通 RAW</text>
<rect class="b2" x="150" y="60" width="120" height="36" rx="7"/>
<text class="tm" x="210" y="78" text-anchor="middle" dominant-baseline="middle">EX 出结果</text>
<text class="ta" x="295" y="66" text-anchor="middle">转发</text>
<line class="la" x1="270" y1="78" x2="330" y2="78" marker-end="url(#arr-a)"/>
<rect class="b2" x="330" y="60" width="120" height="36" rx="7"/>
<text class="tm" x="390" y="78" text-anchor="middle" dominant-baseline="middle">下条 EX</text>
<text class="ts" x="470" y="78" dominant-baseline="middle">不用停顿</text>
<text class="ts" x="40" y="148" dominant-baseline="middle">load-use</text>
<rect class="b4" x="150" y="130" width="120" height="36" rx="7"/>
<text class="tm" x="210" y="148" text-anchor="middle" dominant-baseline="middle">MEM 才出</text>
<line class="l" x1="270" y1="148" x2="330" y2="148" marker-end="url(#arr)"/>
<rect class="b4" x="330" y="130" width="120" height="36" rx="7"/>
<text class="tm" x="390" y="148" text-anchor="middle" dominant-baseline="middle">下条 EX</text>
<text class="ta" x="470" y="148" dominant-baseline="middle">必须停 1 拍</text>
<rect class="bg" x="40" y="186" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="204" text-anchor="middle" dominant-baseline="middle">转发是把结果从流水线寄存器直接送回 ALU 输入，不等写回</text>
<text class="ts" x="380" y="224" text-anchor="middle" dominant-baseline="middle">但 load 的数据要到 MEM 末尾才有，时间上来不及，只能插气泡</text>
</svg>
<figcaption>图 2：转发解决的是"等写回"，解决不了"数据还没算出来"</figcaption>
</figure>'''

FIG_ARBITRATION = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：三种集中式总线仲裁方式的控制线数量与灵活性对比">
<text class="th" x="380" y="34" text-anchor="middle">三种集中式仲裁：控制线数量 vs 灵活性</text>
<rect class="bg" x="40" y="56" width="220" height="120" rx="10"/>
<text class="th" x="150" y="76" text-anchor="middle">链式查询</text>
<text class="ts" x="150" y="104" text-anchor="middle">一根线依次串下去</text>
<text class="ts" x="150" y="128" text-anchor="middle">控制线最少</text>
<text class="ta" x="150" y="156" text-anchor="middle">靠前的优先级恒高</text>
<rect class="bg" x="270" y="56" width="220" height="120" rx="10"/>
<text class="th" x="380" y="76" text-anchor="middle">计数器定时</text>
<text class="ts" x="380" y="104" text-anchor="middle">计数器轮询设备号</text>
<text class="ts" x="380" y="128" text-anchor="middle">控制线中等</text>
<text class="ta" x="380" y="156" text-anchor="middle">优先级可调</text>
<rect class="bg" x="500" y="56" width="220" height="120" rx="10"/>
<text class="th" x="610" y="76" text-anchor="middle">独立请求</text>
<text class="ts" x="610" y="104" text-anchor="middle">每设备一对请求线</text>
<text class="ts" x="610" y="128" text-anchor="middle">控制线最多</text>
<text class="ta" x="610" y="156" text-anchor="middle">最快最灵活</text>
<rect class="bg" x="40" y="186" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="202" text-anchor="middle" dominant-baseline="middle">本质是在控制线数量和响应速度之间选：设备少用独立请求，多则用链式</text>
</svg>
<figcaption>图 2：三种方式的差别，归根到底是愿意为仲裁拉多少根线</figcaption>
</figure>'''

FIG_PCIE = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：PCIe 的三层协议结构与点对点 lane 连接">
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
<figcaption>图 2：并行转串行不是倒退——少几根线换来的是高得多的频率</figcaption>
</figure>'''

write(
 'cpu/pipeline','进阶',['流水线','吞吐率','加速比','时空图'],
 '指令流水线的并行思想、时空图、吞吐率与加速比计算，以及理想流水线的性能上限。',
 '指令流水线',
 ['流水线把指令执行拆成多个阶段，让多条指令在不同阶段重叠执行。',
  '流水线不缩短单条指令延迟，但显著提高单位时间吞吐率。',
  '理想情况下，k 段流水线处理 n 条指令需 `k + n - 1` 个时钟周期。'],
 [
  ('## 一、基本公式',
   '```text\n总周期数 = k + (n - 1)      （k 段，n 条指令）\n吞吐率 TP = n / [ (k + n - 1) × T ]\n加速比 S = 非流水时间 / 流水时间 = n×k / (k+n-1)\n效率 E = S / k\n```\n\n'
   '当 n 很大时，加速比趋近 k，吞吐率趋近 `1/T`。\n\n'
   + FIG_PIPELINE_CHART + '\n\n'
   '时空图把公式里的 `k + (n-1)` 变得一目了然：图中 5 段流水线跑 5 条指令，'
   '总共 `5 + 4 = 9` 个周期。\n\n'
   '**前 4 个周期在填充、后 4 个在排空**，只有中间几个周期是五个阶段都在干活的满负荷状态。'
   '这正是"n 要足够大加速比才接近 k"的直观原因——指令越少，填充排空的开销占比越高。'),
  ('## 二、时空图',
   '每条指令占一行，每个阶段占一列，右移一行表示晚一个周期进入流水线。\n\n'
   '> [!TIP] 考试画法\n> 横轴为时间，纵轴为指令序号；标出每个周期各阶段处理的指令编号。'),
  ('## 三、性能限制',
   '- 最长阶段决定时钟周期；\n'
   '- 流水线寄存器有额外延迟；\n'
   '- 冒险导致停顿（stall），实际吞吐低于理想值；\n'
   '- 填充与排空开销在小规模任务中明显。'),
  ('## 四、流水线的收益条件',
   '任务量大、各阶段耗时均衡、冒险少时流水线收益最大。\n\n'
   '若阶段划分不均，瓶颈阶段拖慢整个时钟。'),
 ],
 fig([(25,66,120,44,'IF','取指','b1'),(170,66,120,44,'ID','译码','b2'),
      (315,66,120,44,'EX','执行','b3'),(460,66,120,44,'MEM','访存','b5'),
      (605,66,130,44,'WB','写回','b1')],
     [(145,88,170,88,'l'),(290,88,315,88,'l'),(435,88,460,88,'l'),(580,88,605,88,'l')],
     '图 1：五级流水线，多条指令在不同阶段同时推进',
     head='流水线提高吞吐，不缩短单条延迟',foot='周期数 = k + n - 1 · 加速比上限为 k'),
 ('流水线深度不是越深越好',
  ['段数越多，时钟可越短，但流水线寄存器开销与冒险惩罚也越大。',
   '分支预测失败时，深流水线损失更多周期。',
   '功耗随流水线深度上升。'],
 ('区分吞吐与延迟', '“更快”可能指吞吐更高，也可能指延迟更低；题目要分清。')),
 ['认为流水线缩短单条指令延迟', '忽略填充排空开销', '时空图阶段写反',
  '用 k×n 当流水周期数', '忽略冒险造成的停顿'],
 [('k 段流水线处理 n 条指令需要多少周期？',
   '理想情况下 k + n - 1 个周期。'),
  ('流水线加速比上限是多少？',
   '当 n 远大于 k 时趋近段数 k。'),
  ('流水线主要提升什么指标？',
   '吞吐率（单位时间完成指令数），而不是单条指令延迟。'),
  ('为什么流水线深度不能无限增加？',
   '流水线寄存器开销、冒险惩罚、分支预测失败代价与功耗都会上升。')],
 example=('算一次加速比', '''```text
5 段流水线，主频相同，非流水每条 5T，流水每周期 T
处理 100 条指令：

非流水 = 100 × 5T = 500T
流水   = (5 + 100 - 1) × T = 104T
加速比 = 500 / 104 ≈ 4.81（接近上限 5）
```'''),
 advanced=('理想与真实流水线', '''理想公式假设每周期都有一条指令进入且无停顿。真实流水线中：

```text
实际周期数 = 理想周期数 + 冒险停顿数
```

后续 [流水线冒险](#/cpu/hazard) 讨论结构、数据和控制三类冒险，它们正是停顿的主要来源。''')
)

write(
 'cpu/hazard','进阶',['流水线冒险','结构冒险','数据冒险','控制冒险','转发'],
 '三类流水线冒险的成因与解决：结构冲突、数据相关与控制冒险，重点掌握转发与分支预测。',
 '流水线冒险与解决',
 ['冒险是流水线中「下一条指令不能按预期进入某阶段」的情况，会导致停顿。',
  '结构冒险：硬件资源不足；数据冒险：后继指令需要前指令结果；控制冒险：分支方向未定。',
  '解决方法包括增加资源、转发、暂停、分支预测与延迟槽。'],
 [
  ('## 一、结构冒险',
   '同一周期两条指令要使用同一硬件资源。例如单端口存储器同时取指与取数据。\n\n'
   '解决：分开指令 Cache 与数据 Cache，或增加功能部件。'),
  ('## 二、数据冒险',
   '经典例子：`ADD R1,R2,R3` 后紧跟 `SUB R4,R1,R5`。\n\n'
   '| 类型 | 含义 |\n| --- | --- |\n'
   '| RAW | 写后读，最常见 |\n'
   '| WAR | 读后写，乱序中需处理 |\n'
   '| WAW | 写后写，乱序中需处理 |\n\n'
   '**转发（旁路）**：把 ALU 结果直接送到下一条指令的输入，不必等写回。\n\n'
   '**Load-use 冒险**：load 的数据在 MEM 阶段末才可用，转发也无法完全消除，通常需暂停一个周期。\n\n'
   + FIG_FORWARDING + '\n\n'
   '两者的区别值得想清楚：**转发解决的是"结果已经算出来了，只是还没写回寄存器"**——'
   '把它从流水线寄存器直接旁路到 ALU 输入即可。\n\n'
   '而 load-use 的问题是**数据压根还没取回来**：load 要到 MEM 阶段末尾才拿到数据，'
   '而下一条指令的 EX 阶段在同一个周期就需要它，时间上根本来不及。'
   '所以只能插一个气泡（或由编译器调度一条无关指令填进去）。'),
  ('## 三、控制冒险',
   '分支结果未确定时不知道下一条取哪条指令。\n\n'
   '解决：\n\n'
   '- 暂停流水线；\n'
   '- 静态预测（总跳/总不跳）；\n'
   '- 动态分支预测（历史表）；\n'
   '- 延迟槽：分支后一条指令总执行。\n\n'
   '> [!WARNING] 预测失败的代价\n> 深流水线中预测失败会冲刷多条已取指令，损失可达十几周期。'),
  ('## 四、性能影响',
   '实际 CPI = 理想 CPI + 冒险停顿周期/指令数。减少停顿是提高流水线效率的关键。'),
 ],
 fig([(25,66,125,44,'结构冒险','资源冲突','b1'),(175,66,125,44,'数据冒险','RAW/WAR/WAW','b2'),
      (325,66,125,44,'控制冒险','分支未定','b3'),(475,66,125,44,'解决','转发/预测/暂停','b5'),
      (625,66,110,44,'结果','减少停顿','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：三类冒险与常见解决手段',
     head='冒险的本质是「还没准备好」',foot='转发解决多数 RAW · 分支预测缓解控制冒险'),
 ('转发不是万能的',
  ['load 后紧跟使用其结果的指令必须暂停。',
   '跨功能部件延迟不同时，转发路径也更复杂。',
   '乱序执行中还要处理 WAR/WAW，通过寄存器重命名消除。'],
 ('考试重点', '画时空图标出停顿周期、判断能否转发、计算含停顿的吞吐率。')),
 ['把转发当成消除所有数据冒险', 'load-use 不插入停顿', '混淆 RAW 与 WAR',
  '认为分支预测失败只损失一个周期', '忽略结构冒险'],
 [('三类流水线冒险是什么？',
   '结构冒险（资源冲突）、数据冒险（操作数未就绪）与控制冒险（分支方向未定）。'),
  ('转发能解决什么？',
   '把 ALU 或前序阶段的结果直接送给后继指令，避免等待写回；但 load-use 仍需停顿。'),
  ('为什么 load-use 冒险不能只靠转发？',
   'load 数据在 MEM 阶段末才从存储器读出，后继 EX 阶段需要时数据尚未到位。'),
  ('动态分支预测的作用是什么？',
   '根据历史行为预测分支方向，提前取指，减少控制冒险造成的流水线停顿。')],
 example=('load-use 停顿', '''```text
LW   R1, 0(R2)     # IF ID EX MEM WB
ADD  R3, R1, R4    #    IF ID EX  ... 需要 R1

ADD 的 EX 比 LW 的 MEM 早，必须插入一个 bubble：
LW   IF ID EX MEM WB
ADD     IF ID -- EX MEM WB
```'''),
 advanced=('从流水线到乱序', '''静态流水线按程序顺序发射指令，遇到冒险就停顿。乱序执行把「发射」与「提交」解耦：

- 发射阶段检查操作数是否就绪，就绪就先执行；
- 重排序缓冲（ROB）保证按程序顺序提交结果；
- 寄存器重命名消除 WAR/WAW 假相关。

这是现代高性能 CPU 的核心，也是 [流水线冒险](#/cpu/hazard) 思想的延伸。''')
)

write(
 'bus/arbitration','基础',['总线仲裁','同步时序','异步时序','总线周期'],
 '总线仲裁的集中式与分布式方式，同步与异步时序差异，以及总线周期的基本组成。',
 '总线仲裁与时序',
 ['总线是多个部件共享的传输通路，必须解决「谁先用」的仲裁问题。',
  '同步总线由统一时钟控制，时序简单；异步总线靠握手信号，适应不同速度设备。',
  '总线周期通常包括申请、寻址、数据传输与结束阶段。'],
 [
  ('## 一、仲裁方式',
   '| 方式 | 特点 |\n| --- | --- |\n'
   '| 链式查询 | 硬件简单，优先级固定，靠近仲裁器优先 |\n'
   '| 计数器查询 | 优先级可调整，速度较慢 |\n'
   '| 独立请求 | 速度快，控制线多 |\n'
   '| 分布式（CSMA/CD 等） | 无中心仲裁，冲突需检测与重传 |\n\n'
   + FIG_ARBITRATION + '\n\n'
   '三种集中式方式的差别，归根到底是**愿意为仲裁拉多少根控制线**：链式查询只要一根链式信号线，'
   '代价是优先级被物理位置写死；独立请求给每个设备一对请求/响应线，最快最灵活，但设备一多线就爆炸。\n\n'
   '> [!NOTE] 公平性与优先级\n> 固定优先级可能让低优先级设备长期饿死，需要轮询或老化机制。'),
  ('## 二、同步与异步时序',
   '同步总线：所有设备按同一时钟，传输在固定时钟周期内完成。优点简单高速；缺点慢设备要插入等待周期。\n\n'
   '异步总线：用请求/应答握手，双方各自按速度推进。优点兼容不同速度设备；缺点控制复杂。'),
  ('## 三、总线周期',
   '```text\n申请总线 → 地址阶段 → 数据阶段 → 释放总线\n```\n\n'
   '突发传输（burst）在一个地址后连续传多个数据，减少地址阶段开销。'),
  ('## 四、总线带宽',
   '```text\n带宽 = 总线位宽 × 总线频率 × 每周期传输次数\n```\n\n'
   '32 位、100 MHz、每周期传一次 → 100 MB/s（注意 bit 与 Byte 换算）。'),
 ],
 fig([(25,66,125,44,'设备请求','BR/BG','b1'),(175,66,125,44,'仲裁','谁获得总线','b2'),
      (325,66,125,44,'地址阶段','送地址','b3'),(475,66,125,44,'数据阶段','传输数据','b5'),
      (625,66,110,44,'释放','交给下一设备','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：一次总线事务的基本阶段',
     head='总线是共享资源，仲裁决定顺序',
     foot='同步看时钟 · 异步看握手 · 突发传多个数据'),
 ('总线不是越快越好',
  ['宽总线提高带宽但增加引脚与成本。',
   '长总线受信号完整性限制，频率上不去。',
   '现代高速接口改用串行点对点，避免共享总线瓶颈。'],
 ('单位换算', '总线频率单位 MHz，位宽是 bit；带宽常用 B/s，要除以 8。')),
 ['把 bit 与 Byte 混算', '认为链式查询最公平', '同步总线不插等待周期',
  '忽略突发传输的作用', '把总线带宽当实际吞吐'],
 [('常见总线仲裁方式有哪些？',
   '链式查询、计数器查询、独立请求与分布式仲裁。'),
  ('同步总线与异步总线的区别是什么？',
   '同步总线由统一时钟控制，简单高速；异步总线用请求/应答握手，兼容不同速度设备。'),
  ('总线带宽如何计算？',
   '总线位宽 × 频率 × 每周期传输次数；注意 bit 与 Byte 换算。'),
  ('突发传输的好处是什么？',
   '一次地址阶段后连续传多个数据，减少地址开销，提高有效带宽。')],
 example=('带宽计算', '''```text
总线位宽 32 bit = 4 B
时钟 100 MHz，1 传输/周期
带宽 = 4 B × 100M = 400 MB/s

若突发长度 4，地址阶段占 1 周期、数据 4 周期：
有效带宽 = 16 B / 5 周期 × 100M = 320 MB/s
```'''),
 advanced=('仲裁与 QoS', '''总线仲裁本质上就是资源调度。高性能 SoC 中会给不同主设备（CPU、GPU、DMA）设置 QoS 优先级与带宽配额：

- 低延迟请求（CPU 取指）优先；
- 大块 DMA 传输可延后但保证带宽；
- 避免某个主设备长期霸占总线。

这与操作系统中的调度问题很像，只是发生在硬件层面。''')
)

write(
 'bus/pcie','进阶',['PCIe','串行总线','分层协议','DMA','带宽'],
 'PCIe 的分层结构、链路与带宽计算，以及为什么现代高速总线从并行转向串行点对点。',
 '现代总线与 PCIe',
 ['PCIe 是高速串行点对点总线，用差分信号与多通道（lane）扩展带宽。',
  '协议分事务层、数据链路层与物理层，分层类似网络协议栈。',
  '带宽由 lane 数、编码效率与代际速率决定。'],
 [
  ('## 一、为什么从并行转串行',
   '并行总线在高频下会遇到**时钟偏移（skew）**与串扰：多根数据线的信号到达时间不完全一致，'
   '频率越高，这个偏差占一个时钟周期的比例就越大，最终无法再提速。\n\n'
   + FIG_PCIE + '\n\n'
   '串行差分信号换了个思路：**不再依赖一根公共时钟线**，而是从数据流里恢复时钟，'
   '于是没有了偏移问题，单条链路的速率可以做得很高；带宽不够就加 lane（x1 / x4 / x16）。\n\n'
   '所以"从并行转串行"不是倒退——用更少的线换来高得多的频率，总带宽反而大幅提升。'),
  ('## 二、分层',
   '| 层 | 职责 |\n| --- | --- |\n'
   '| 事务层 | 读写请求、完成包、地址路由 |\n'
   '| 数据链路层 | 包序号、ACK/NAK、流量控制 |\n'
   '| 物理层 | 编码、差分信号、时钟恢复 |'),
  ('## 三、带宽计算',
   '```text\n单向带宽 ≈ lane 数 × 单 lane 速率 × 编码效率\n```\n\n'
   'PCIe 3.0 单 lane 8 GT/s，128b/130b 编码：\n'
   '`8 Gbps × 128/130 / 8 ≈ 0.985 GB/s`，x16 约 15.8 GB/s。\n\n'
   '> [!TIP] GT/s 与 Gbps\n> GT/s 是传输速率（含编码开销），有效数据速率要乘编码效率。'),
  ('## 四、事务流程',
   'CPU 发起 Memory Read → 根复合体转成 PCIe 请求包 → 端点设备返回完成包 → 数据写入内存。\n\n'
   '设备主动访问内存用 DMA，减少 CPU 参与。'),
 ],
 fig([(25,66,125,44,'事务层','读写请求包','b1'),(175,66,125,44,'数据链路层','序号/ACK','b2'),
      (325,66,125,44,'物理层','编码/差分','b3'),(475,66,125,44,'Lane','x1/x4/x16','b5'),
      (625,66,110,44,'端点设备','GPU/SSD','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：PCIe 分层与多 lane 结构',
     head='串行点对点 + 多 lane，取代共享并行总线',
     foot='带宽=lane×速率×编码效率 · DMA 减少 CPU 参与'),
 ('带宽要算双向与编码',
  ['PCIe 速率常讲单向，x16 双向要乘 2。',
   '编码效率不同代际不同（8b/10b 与 128b/130b）。',
   '实际吞吐还受协议开销与设备能力限制。'],
 ('与网络协议对比', 'PCIe 的事务层/链路层/物理层分工与网络分层思想相似，可类比理解。')),
 ['把 GT/s 直接当有效带宽', '忘记编码效率', '认为 x16 带宽等于单 lane×16 双向',
  '混淆事务层与物理层职责', '忽略 DMA 的作用'],
 [('为什么现代总线用串行差分？',
   '并行总线在高频下有时钟偏移与串扰问题；串行差分抗干扰好、速率高，可用多 lane 扩展带宽。'),
  ('PCIe 三层分别做什么？',
   '事务层处理请求与完成，数据链路层处理序号与ACK，物理层处理编码与差分信号。'),
  ('PCIe 3.0 x16 单向带宽约多少？',
   '单 lane 约 0.985 GB/s，x16 约 15.8 GB/s。'),
  ('GT/s 与有效带宽如何换算？',
   'GT/s 乘编码效率再除以 8 得有效 GB/s。')],
 example=('带宽换算', '''```text
PCIe 3.0: 8 GT/s, 128b/130b
单 lane 有效 = 8e9 × (128/130) / 8 ≈ 0.985 GB/s
x4  ≈ 3.94 GB/s（单向）
x16 ≈ 15.8 GB/s（单向）

SSD 常用 x4，GPU 常用 x16。
```'''),
 advanced=('DMA 与 IOMMU', '''设备通过 DMA 直接读写内存，绕过 CPU 但带来安全与地址转换问题：

- IOMMU 把设备看到的虚拟地址（IOVA）映射到物理地址；
- 防止设备 DMA 到未授权内存；
- 虚拟化场景中支持设备直通。

这把 [虚拟存储](#/memory/virtual) 的思想扩展到了 I/O 设备。''')
)

print('coa cpu2 done')
