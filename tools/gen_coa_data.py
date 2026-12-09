#!/usr/bin/env python3
"""组成原理：课程地图 2 篇 + 数据表示 4 篇。"""
from pagegen import write, fig

# 页内第二张图：手写 SVG（pagegen.fig 只支持单行方块流程图）。
# 注意 <figure> 内部不能有空行，check.py 会校验。
FIG_ROADMAP = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：四个学习阶段及其依赖关系">
<text class="th" x="380" y="34" text-anchor="middle">四个阶段，后面的都依赖前面</text>
<rect class="b1" x="30" y="70" width="160" height="50" rx="9"/>
<text class="tb" x="110" y="86" text-anchor="middle" dominant-baseline="middle">① 数据表示</text>
<text class="ts" x="110" y="106" text-anchor="middle" dominant-baseline="middle">补码·浮点·校验</text>
<line class="l" x1="190" y1="95" x2="210" y2="95" marker-end="url(#arr)"/>
<rect class="b2" x="210" y="70" width="170" height="50" rx="9"/>
<text class="tb" x="295" y="86" text-anchor="middle" dominant-baseline="middle">② 存储与指令</text>
<text class="ts" x="295" y="106" text-anchor="middle" dominant-baseline="middle">层次·Cache·ISA</text>
<line class="l" x1="380" y1="95" x2="400" y2="95" marker-end="url(#arr)"/>
<rect class="b3" x="400" y="70" width="160" height="50" rx="9"/>
<text class="tb" x="480" y="86" text-anchor="middle" dominant-baseline="middle">③ CPU</text>
<text class="ts" x="480" y="106" text-anchor="middle" dominant-baseline="middle">数据通路·流水线</text>
<line class="l" x1="560" y1="95" x2="580" y2="95" marker-end="url(#arr)"/>
<rect class="b5" x="580" y="70" width="150" height="50" rx="9"/>
<text class="tb" x="655" y="86" text-anchor="middle" dominant-baseline="middle">④ 总线与 I/O</text>
<text class="ts" x="655" y="106" text-anchor="middle" dominant-baseline="middle">中断·DMA</text>
<text class="ta" x="380" y="152" text-anchor="middle">跳过 ① 直接学 ③，会卡在「这个数到底怎么存的」</text>
<rect class="bg" x="40" y="168" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="186" text-anchor="middle" dominant-baseline="middle">① 和 ② 是地基：不会算补码就看不懂 ALU，不懂 Cache 就看不懂流水线停顿</text>
<text class="ts" x="380" y="206" text-anchor="middle" dominant-baseline="middle">④ 相对独立，可以最后补</text>
</svg>
<figcaption>图 2：顺序不是随便排的，前两阶段是后两阶段的前提</figcaption>
</figure>'''

FIG_VON_NEUMANN = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：五大部件，实线为数据流，虚线为控制流">
<text class="th" x="380" y="34" text-anchor="middle">五大部件：数据流与控制流</text>
<rect class="b1" x="40" y="110" width="120" height="46" rx="9"/>
<text class="tb" x="100" y="133" text-anchor="middle" dominant-baseline="middle">输入设备</text>
<line class="l" x1="160" y1="133" x2="210" y2="133" marker-end="url(#arr)"/>
<rect class="b2" x="210" y="110" width="150" height="46" rx="9"/>
<text class="tb" x="285" y="126" text-anchor="middle" dominant-baseline="middle">存储器</text>
<text class="ts" x="285" y="146" text-anchor="middle" dominant-baseline="middle">指令 + 数据</text>
<rect class="b3" x="410" y="66" width="150" height="40" rx="8"/>
<text class="ts" x="485" y="86" text-anchor="middle" dominant-baseline="middle">控制器 · 发信号</text>
<rect class="b3" x="410" y="130" width="150" height="40" rx="8"/>
<text class="ts" x="485" y="150" text-anchor="middle" dominant-baseline="middle">运算器 ALU</text>
<line class="l" x1="360" y1="140" x2="410" y2="150" marker-end="url(#arr)"/>
<line class="ld" x1="430" y1="106" x2="370" y2="124"/>
<line class="ld" x1="485" y1="106" x2="485" y2="130"/>
<line class="l" x1="560" y1="145" x2="610" y2="133" marker-end="url(#arr)"/>
<rect class="b1" x="610" y="110" width="120" height="46" rx="9"/>
<text class="tb" x="670" y="133" text-anchor="middle" dominant-baseline="middle">输出设备</text>
<line class="l" x1="60" y1="196" x2="100" y2="196"/>
<text class="ts" x="110" y="200" dominant-baseline="middle">数据流</text>
<line class="ld" x1="210" y1="196" x2="250" y2="196"/>
<text class="ts" x="260" y="200" dominant-baseline="middle">控制流</text>
<rect class="bg" x="40" y="212" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="228" text-anchor="middle" dominant-baseline="middle">指令和数据同存于存储器，靠 PC 决定取哪条——这就是存储程序</text>
</svg>
<figcaption>图 2：控制器不搬数据，它只发信号指挥别人搬</figcaption>
</figure>'''

FIG_RADIX = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：二进制按位分组直接转换为十六进制和八进制">
<text class="th" x="380" y="34" text-anchor="middle">二进制 ↔ 八进制 ↔ 十六进制：按位分组即可</text>
<text class="ts" x="40" y="88" dominant-baseline="middle">每 4 位 → 1 位十六</text>
<rect class="b1" x="170" y="70" width="150" height="36" rx="7"/>
<text class="tm" x="245" y="88" text-anchor="middle" dominant-baseline="middle">1011</text>
<text class="ta" x="245" y="124" text-anchor="middle">= B</text>
<rect class="b1" x="340" y="70" width="150" height="36" rx="7"/>
<text class="tm" x="415" y="88" text-anchor="middle" dominant-baseline="middle">0101</text>
<text class="ta" x="415" y="124" text-anchor="middle">= 5</text>
<rect class="b1" x="510" y="70" width="150" height="36" rx="7"/>
<text class="tm" x="585" y="88" text-anchor="middle" dominant-baseline="middle">1100</text>
<text class="ta" x="585" y="124" text-anchor="middle">= C</text>
<text class="ts" x="40" y="164" dominant-baseline="middle">每 3 位 → 1 位八进制</text>
<rect class="b2" x="230" y="146" width="100" height="36" rx="7"/>
<text class="tm" x="280" y="164" text-anchor="middle" dominant-baseline="middle">101</text>
<text class="ta" x="280" y="200" text-anchor="middle">= 5</text>
<rect class="b2" x="340" y="146" width="100" height="36" rx="7"/>
<text class="tm" x="390" y="164" text-anchor="middle" dominant-baseline="middle">101</text>
<text class="ta" x="390" y="200" text-anchor="middle">= 5</text>
<rect class="b2" x="450" y="146" width="100" height="36" rx="7"/>
<text class="tm" x="500" y="164" text-anchor="middle" dominant-baseline="middle">011</text>
<text class="ta" x="500" y="200" text-anchor="middle">= 3</text>
<rect class="b2" x="560" y="146" width="100" height="36" rx="7"/>
<text class="tm" x="610" y="164" text-anchor="middle" dominant-baseline="middle">100</text>
<text class="ta" x="610" y="200" text-anchor="middle">= 4</text>
<rect class="bg" x="40" y="212" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="227" text-anchor="middle" dominant-baseline="middle">不用过十进制中转，因为 8 和 16 都是 2 的幂</text>
</svg>
<figcaption>图 2：分组从低位开始，不够位数在高位补 0</figcaption>
</figure>'''

FIG_TWOS_COMP = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：8 位补码数轴，负数比正数多一个">
<text class="th" x="380" y="34" text-anchor="middle">8 位补码数轴：为什么是 -128 ~ +127</text>
<text class="ts" x="150" y="100" text-anchor="middle">负数区 128 个</text>
<text class="ts" x="500" y="100" text-anchor="middle">正数区 127 个 + 零</text>
<line class="l" x1="60" y1="120" x2="720" y2="120"/>
<line class="ld" x1="60" y1="110" x2="60" y2="130"/>
<text class="tm" x="60" y="148" text-anchor="middle">-128</text>
<line class="ld" x1="240" y1="110" x2="240" y2="130"/>
<text class="tm" x="240" y="148" text-anchor="middle">-1</text>
<line class="ld" x1="300" y1="110" x2="300" y2="130"/>
<text class="tm" x="300" y="148" text-anchor="middle">0</text>
<line class="ld" x1="700" y1="110" x2="700" y2="130"/>
<text class="tm" x="700" y="148" text-anchor="middle">+127</text>
<text class="ta" x="380" y="180" text-anchor="middle">-128 没有对应的 +128，对它取反加一还是它自己</text>
<rect class="bg" x="40" y="194" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="209" text-anchor="middle" dominant-baseline="middle">补码的零只有一个，省下的那个编码给了 -128</text>
</svg>
<figcaption>图 2：原码和反码各有两个零，补码没有——多出来的编码就是这么来的</figcaption>
</figure>'''

FIG_IEEE754 = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：IEEE 754 单精度的位布局与一个具体数值的拆解">
<text class="th" x="380" y="34" text-anchor="middle">IEEE 754 单精度：1 + 8 + 23</text>
<rect class="b4" x="60" y="70" width="60" height="40" rx="8"/>
<text class="tb" x="90" y="90" text-anchor="middle" dominant-baseline="middle">S</text>
<text class="ts" x="90" y="124" text-anchor="middle">1 位</text>
<rect class="b3" x="125" y="70" width="180" height="40" rx="8"/>
<text class="tb" x="215" y="90" text-anchor="middle" dominant-baseline="middle">E 阶码</text>
<text class="ts" x="215" y="124" text-anchor="middle">8 位 · 偏移 127</text>
<rect class="b2" x="310" y="70" width="390" height="40" rx="8"/>
<text class="tb" x="505" y="90" text-anchor="middle" dominant-baseline="middle">M 尾数</text>
<text class="ts" x="505" y="124" text-anchor="middle">23 位 · 隐含前导 1</text>
<text class="tm" x="380" y="156" text-anchor="middle">(-1)^S × 1.M × 2^(E-127)</text>
<rect class="bg" x="60" y="172" width="640" height="56" rx="9"/>
<text class="tm" x="380" y="192" text-anchor="middle" dominant-baseline="middle">-6.5 = -1.101 × 2^2</text>
<text class="tm" x="380" y="214" text-anchor="middle" dominant-baseline="middle">S=1  E=2+127=129=10000001  M=1010...0</text>
</svg>
<figcaption>图 2：阶码存的是加了偏移的值，不是真实指数</figcaption>
</figure>'''

FIG_HAMMING = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：海明码把校验位放在 2 的幂次位置上">
<text class="th" x="380" y="34" text-anchor="middle">海明码：校验位放在 2 的幂次位置</text>
<rect class="b4" x="50" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="77" y="88" text-anchor="middle" dominant-baseline="middle">P1</text>
<text class="ts" x="77" y="122" text-anchor="middle">1</text>
<rect class="b4" x="110" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="137" y="88" text-anchor="middle" dominant-baseline="middle">P2</text>
<text class="ts" x="137" y="122" text-anchor="middle">2</text>
<rect class="b2" x="170" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="197" y="88" text-anchor="middle" dominant-baseline="middle">D1</text>
<text class="ts" x="197" y="122" text-anchor="middle">3</text>
<rect class="b4" x="230" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="257" y="88" text-anchor="middle" dominant-baseline="middle">P4</text>
<text class="ts" x="257" y="122" text-anchor="middle">4</text>
<rect class="b2" x="290" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="317" y="88" text-anchor="middle" dominant-baseline="middle">D2</text>
<text class="ts" x="317" y="122" text-anchor="middle">5</text>
<rect class="b2" x="350" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="377" y="88" text-anchor="middle" dominant-baseline="middle">D3</text>
<text class="ts" x="377" y="122" text-anchor="middle">6</text>
<rect class="b2" x="410" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="437" y="88" text-anchor="middle" dominant-baseline="middle">D4</text>
<text class="ts" x="437" y="122" text-anchor="middle">7</text>
<rect class="b4" x="470" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="497" y="88" text-anchor="middle" dominant-baseline="middle">P8</text>
<text class="ts" x="497" y="122" text-anchor="middle">8</text>
<rect class="b2" x="530" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="557" y="88" text-anchor="middle" dominant-baseline="middle">D5</text>
<text class="ts" x="557" y="122" text-anchor="middle">9</text>
<rect class="b2" x="590" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="617" y="88" text-anchor="middle" dominant-baseline="middle">D6</text>
<text class="ts" x="617" y="122" text-anchor="middle">10</text>
<rect class="b2" x="650" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="677" y="88" text-anchor="middle" dominant-baseline="middle">D7</text>
<text class="ts" x="677" y="122" text-anchor="middle">11</text>
<text class="ts" x="380" y="152" text-anchor="middle">P1 管 1,3,5,7,9,11　P2 管 2,3,6,7,10,11　P4 管 4,5,6,7　P8 管 8,9,10,11</text>
<rect class="bg" x="40" y="168" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="186" text-anchor="middle" dominant-baseline="middle">校验位 P_k 负责：位置编号的二进制里第 k 位为 1 的那些位</text>
<text class="ts" x="380" y="206" text-anchor="middle" dominant-baseline="middle">所以出错时，把报错的校验位编号加起来，就是出错的位置</text>
</svg>
<figcaption>图 2：校验位的位置不是随便选的，它让"错在哪"能被直接算出来</figcaption>
</figure>'''

write(
 'overview/roadmap','基础',['组成原理','学习路线','课程地图','考点'],
 '计算机组成原理学习路线：从数据表示到存储、指令、CPU、总线与 I/O，明确各章之间的依赖与高频考点。',
 '学习路线与课程地图',
 ['组成原理回答的是「程序怎样在硬件上跑起来」：数据怎么表示、指令怎么执行、存储器怎么配合、CPU 怎么控制。',
  '学习顺序应按「数据 → 存储 → 指令 → CPU → 总线/I/O」，而不是跳着看。',
  '考试重点集中在补码运算、Cache 计算、流水线冒险、中断/DMA 与 virtuel 地址转换。'],
 [
  ('## 一、课程主线',
   '一台计算机可以拆成三条相互交织的线：\n\n'
   '- **数据流**：数的表示 → 运算 → 存储 → 传送；\n'
   '- **控制流**：取指 → 译码 → 执行 → 访存 → 写回；\n'
   '- **软硬件界面**：指令系统（ISA）与操作系统看到的硬件抽象。\n\n'
   '所有章节都围绕这三条线展开。\n\n'
   + FIG_ROADMAP + '\n\n'
   '**顺序不是随便排的。** 不会算补码就看不懂 ALU 在干什么；不懂 Cache 的命中与缺失，'
   '就理解不了流水线为什么会停顿。跳过前面直接啃 CPU，多半会卡在「这个数到底是怎么存的」上。'),
  ('## 二、四阶段路线',
   '| 阶段 | 章节 | 核心问题 |\n| --- | --- | --- |\n'
   '| ① 基础 | 数据表示 | 数怎么存、怎么算、怎么校验 |\n'
   '| ② 存储与指令 | 存储系统、指令系统 | 数据放哪、怎么找到、怎么被 CPU 理解 |\n'
   '| ③ 处理与互连 | CPU、总线 | 指令怎么执行、部件怎么连接 |\n'
   '| ④ 系统与考点 | I/O、复习 | 外设怎么接入、公式怎么算 |'),
  ('## 三、怎么学才有效',
   '- 每章都画一张「数据从哪来、到哪去」的图；\n'
   '- 计算题必须写单位与公式，不要只背结论；\n'
   '- 对比类概念（如 Cache/虚存、中断/DMA）用表格整理；\n'
   '- 做完题回头看机制，而不是只刷题。'),
 ],
 fig([(25,62,130,44,'① 数据','补码/浮点','b1'),(185,62,130,44,'② 存储/指令','Cache/寻址','b2'),
      (345,62,130,44,'③ CPU/总线','流水线/仲裁','b3'),(505,62,110,44,'④ I/O','中断/DMA','b5'),
      (640,62,95,44,'复习','公式/易混','b1')],
     [(155,84,185,84,'l'),(315,84,345,84,'l'),(475,84,505,84,'l'),(615,84,640,84,'l')],
     '图 1：四阶段学习路线',
     head='先搭骨架，再填细节',foot='核心公式 · 对比表 · 流程图，是复习三件套'),
 ('高频考点要早知道',
  ['补码范围与溢出判断；',
   'Cache 命中率与平均访问时间；',
   '流水线时空图与冒险处理；',
   '中断响应过程与 DMA 传输周期。'],
 ('按机制记忆', '把公式和机制绑定：比如 Cache 公式来自「命中走 Cache、缺失走主存」这个流程。')),
 ['跳过数据表示直接学 CPU', '只背公式不理解机制', '不画时空图硬算流水线',
  '忽略单位换算导致数量级错误', '到考前才开始整理易混点'],
 [('组成原理的课程主线是什么？',
   '数据流、控制流与软硬件界面（ISA）；所有章节都围绕它们展开。'),
  ('推荐学习顺序是什么？',
   '数据表示 → 存储系统 → 指令系统 → CPU → 总线/I/O → 复习。'),
  ('高频考点有哪些？',
   '补码运算与溢出、Cache 性能计算、流水线冒险、中断与 DMA、虚拟地址转换。'),
  ('为什么计算题要写单位与公式？',
   '组成原理计算常涉及数量级换算；写单位能避免位/字节、ns/μs 混淆。')],
 example=('一章一张图', '''学 Cache 时先画：

```text
CPU 给地址 → 查 Cache（命中？）
   ├─ 命中 → 直接取数据
   └─ 缺失 → 访主存 → 调块 → 再取数据
```

所有公式（命中率、平均访问时间、块大小影响）都从这张图推出来。'''),
 advanced=('与体系结构的分工', '''组成原理关注「硬件怎么实现」，体系结构关注「程序员看到什么」。

例如 RISC-V 规定有 32 个通用寄存器，这是体系结构；用转发还是暂停解决数据冒险，是组成原理。复习时要能区分题目要求的是哪一层。''')
)

write(
 'overview/von-neumann','基础',['冯诺依曼','性能指标','吞吐量','CPI','Amdahl'],
 '冯诺依曼结构的五大部件与存储程序思想，以及 MIPS、CPI、吞吐量、加速比等性能指标的计算。',
 '冯诺依曼结构与性能指标',
 ['冯诺依曼结构的核心是**存储程序**：指令和数据都以二进制存放在存储器中，按顺序自动执行。',
  '五大部件：运算器、控制器、存储器、输入设备、输出设备；现代 CPU 把运算器与控制器集成。',
  '性能指标要区分「速度」与「能力」：延迟看单次，吞吐看单位时间总量。'],
 [
  ('## 一、五大部件与信息流',
   '```text\n输入设备 → 存储器 ←→ CPU（运算器+控制器） → 输出设备\n```\n\n'
   '指令与数据同存于存储器，CPU 按程序计数器（PC）取指执行。这就是存储程序原理。\n\n'
   + FIG_VON_NEUMANN + '\n\n'
   '图里的实线是**数据流**，虚线是**控制流**——这两条线分开看，很多疑惑会自然消失：'
   '控制器自己不搬数据，它只发信号指挥运算器和存储器动作。\n\n'
   '「指令和数据同存」带来的直接后果是：**计算机无法从内容上区分指令和数据**，'
   '靠的是 PC 指向哪里就把哪里当指令。这既是通用性的来源，也是缓冲区溢出攻击能成立的根源。'),
  ('## 二、基本性能指标',
   '| 指标 | 公式 | 含义 |\n| --- | --- | --- |\n'
   '| 时钟周期 T | 1/f | 一个时钟周期时长 |\n'
   '| 主频 f | 1/T | 每秒时钟周期数 |\n'
   '| CPI | 时钟周期数 / 指令数 | 每条指令平均周期数 |\n'
   '| MIPS | f / (CPI × 10⁶) | 每秒百万条指令 |\n'
   '| 吞吐率 | 任务数 / 总时间 | 单位时间完成任务数 |'),
  ('## 三、Amdahl 定律',
   '```text\n加速比 = 1 / [(1 - Fe) + Fe / Se]\n```\n\n'
   'Fe 是可改进部分占比，Se 是该部分加速倍数。\n\n'
   '> [!TIP] 结论比计算更重要\n> 即使某部分加速 100 倍，整体加速也受不可改进部分限制。优化要抓占比大的瓶颈。'),
  ('## 四、常见误区',
   '- 主频高不等于性能好：CPI 与指令数同样重要；\n'
   '- MIPS 不能跨 ISA 直接比较；\n'
   '- 吞吐率提升可能以延迟增加为代价（流水线批处理）。'),
 ],
 fig([(25,66,120,44,'输入设备','送入数据','b1'),(170,66,120,44,'存储器','指令+数据','b2'),
      (315,66,120,44,'运算器','算术逻辑','b3'),(460,66,120,44,'控制器','取指译码','b5'),
      (605,66,130,44,'输出设备','结果呈现','b1')],
     [(145,88,170,88,'l'),(290,88,315,88,'l'),(435,88,460,88,'l'),(580,88,605,88,'l')],
     '图 1：冯诺依曼五大部件，指令与数据同存于存储器',
     head='存储程序 + 程序控制',foot='性能 = f / CPI × 指令数，不能只看主频'),
 ('主频不是唯一指标',
  ['相同程序在不同 ISA 上指令数不同，MIPS 不可直接比。',
   '流水线提高吞吐但可能增加单条指令延迟。',
   'Amdahl 提醒我们：优化占比小的部分收益有限。'],
 ('背公式前先理解含义', 'CPI 是平均值，受指令 mix、Cache 命中率与流水线停顿影响。')),
 ['认为主频越高性能越好', '跨架构比较 MIPS', '忽略不可加速部分',
  '把吞吐率与延迟混用', '混淆时钟周期与主频'],
 [('冯诺依曼结构的核心思想是什么？',
   '存储程序：指令和数据都以二进制存入存储器，CPU 按 PC 顺序取指执行。'),
  ('CPI 的含义是什么？',
   '每条指令平均消耗的时钟周期数，等于总时钟周期数除以指令数。'),
  ('Amdahl 定律说明什么？',
   '整体加速受不可改进部分限制；应优先优化占比大的瓶颈。'),
  ('为什么 MIPS 不能跨 ISA 直接比较？',
   '不同 ISA 的指令功能与数量不同，同样任务需要的指令数差异很大。')],
 example=('算一次性能', '''```text
程序含 2×10⁸ 条指令，CPI=1.25，主频 2 GHz

CPU 时间 = 指令数 × CPI / 主频
         = 2e8 × 1.25 / 2e9 = 0.125 s

MIPS = 2e9 / (1.25 × 1e6) = 1600 MIPS
```'''),
 advanced=('性能评价的层次', '''性能可以在三个层次讨论：

- **指令级**：CPI、IPC、流水线停顿；
- **程序级**：执行时间、MIPS、MFLOPS；
- **系统级**：吞吐率、响应时间、加速比。

题目问「性能」时先看上下文。组成原理考试常在前两层，系统结构讨论更多在第三层。''')
)

write(
 'data/number-system','基础',['数制','二进制','十六进制','BCD','机器数'],
 '二进制、八进制与十六进制转换，BCD 码与机器数表示，理解「真值」与「机器数」的区别。',
 '数制与数据表示',
 ['计算机内部用二进制，是因为物理器件容易实现两种稳定状态。',
  '机器数是带编码规则二进制串；真值是它代表的数值。同一真值可有不同机器数（原码/反码/补码）。',
  '十六进制是二进制的简写，一位十六进制对应 4 位二进制。'],
 [
  ('## 一、进位计数制',
   '任意 R 进制数的值：`N = Σ dᵢ × Rⁱ`。\n\n'
   '二进制 → 十六进制：从小数点向两侧每 4 位分组。\n\n'
   '```text\n1011 0110 1110 . 1010₂ = B6E.A₁₆\n```\n\n'
   + FIG_RADIX + '\n\n'
   '**能直接分组，是因为 8 = 2³、16 = 2⁴ 都是 2 的幂**：每 3 位恰好对应 1 位八进制，'
   '每 4 位恰好对应 1 位十六进制，完全不用过十进制中转。\n\n'
   '> [!TIP] 分组要从小数点开始向两侧数\n'
   '> 整数部分从右往左分，小数部分从左往右分，不够位数在**外侧**补 0。'
   '从左往右一路分下去是最常见的错法。'),
  ('## 二、二进制与十进制转换',
   '- 整数部分：除 2 取余，逆序排列；\n'
   '- 小数部分：乘 2 取整，顺序排列；\n'
   '- 十进制小数常无法精确表示为有限二进制（如 0.1）。'),
  ('## 三、BCD 码',
   '8421 BCD 用 4 位二进制表示一位十进制：\n\n'
   '```text\n十进制 59 → 0101 1001 (BCD)\n注意：不是 59 的二进制 0011 1011\n```\n\n'
   'BCD 便于十进制显示与运算，但存储效率低，运算需要修正。'),
  ('## 四、机器数与真值',
   '| 概念 | 例子 |\n| --- | --- |\n'
   '| 真值 | -5 |\n'
   '| 原码 | 1000 0101（8 位） |\n'
   '| 补码 | 1111 1011（8 位） |\n\n'
   '> [!NOTE] 最高位是符号位\n> 机器数中最高位表示符号，其余位是数值编码方式决定。'),
 ],
 fig([(25,68,140,46,'十进制真值','+/- 数值','b1'),(195,68,140,46,'编码规则','原/反/补码','b2'),
      (365,68,140,46,'机器数','二进制串','b3'),(535,68,200,46,'硬件运算','按补码规则','b5')],
     [(165,91,195,91,'l'),(335,91,365,91,'l'),(505,91,535,91,'l')],
     '图 1：真值经编码规则变成机器数，硬件按编码规则运算',
     head='机器数 ≠ 真值',foot='十六进制是简写 · BCD 不是二进制 · 补码统一加减法'),
 ('0.1 为什么无法精确表示',
  ['二进制小数本质是按 1/2、1/4、1/8... 累加，0.1 无法有限表示。',
   '这是浮点误差的根源之一，见 [浮点数](#/data/floating-point)。',
   '金融计算应用十进制或定点数，不直接用二进制浮点。'],
 ('写清位宽', '同样一个数，8 位与 16 位补码完全不同；题目没给位宽时先确认。')),
 ['把 BCD 当成普通二进制', '转换小数时方向搞反', '忽略位宽和符号位',
  '认为机器数就是真值', '用二进制浮点做精确金额计算'],
 [('十六进制与二进制如何转换？',
   '每 4 位二进制对应 1 位十六进制，从小数点向两侧分组。'),
  ('BCD 码 59 是什么？',
   '0101 1001；它不同于 59 的二进制 0011 1011。'),
  ('机器数与真值的区别是什么？',
   '真值是数值本身，机器数是按某种编码规则（原码/补码等）表示的二进制串。'),
  ('为什么 0.1 无法精确用二进制小数表示？',
   '二进制小数按 2 的负幂累加，0.1 不能表示为有限位二进制，会产生循环。')],
 example=('快速换算', '''```text
0.625₁₀ × 2 = 1.25 → 取 1
0.25   × 2 = 0.5  → 取 0
0.5    × 2 = 1.0  → 取 1
⇒ 0.625₁₀ = 0.101₂

101101₂ = 0010 1101₂ = 0x2D
```'''),
 advanced=('定点与浮点编码的取舍', '''数据表示要权衡三件事：

- 表示范围（能表示多大）；
- 精度（最小间隔）；
- 硬件实现成本。

定点数范围小但运算简单，浮点数范围大但电路复杂。后续 [定点数](#/data/fixed-point) 与 [浮点数](#/data/floating-point) 分别展开。''')
)

write(
 'data/fixed-point','进阶',['补码','原码','反码','溢出','定点运算'],
 '定点数的原码/反码/补码表示、补码加减法与溢出判断，重点掌握机器运算与手算的对应关系。',
 '定点数与补码运算',
 ['现代计算机整数运算普遍用补码：加法与减法可统一用加法器完成。',
  'n 位补码范围：`[-2^(n-1), 2^(n-1)-1]`；负数没有对应的原码对称范围。',
  '溢出判断看符号：同号相加结果异号即溢出；也可用最高位进位与次高位进位异或判断。'],
 [
  ('## 一、三种编码',
   '| 编码 | 正数 | 负数 |\n| --- | --- | --- |\n'
   '| 原码 | 符号位 0 + 绝对值 | 符号位 1 + 绝对值 |\n'
   '| 反码 | 同原码 | 原码数值位按位取反 |\n'
   '| 补码 | 同原码 | 反码末位 +1 |\n\n'
   '8 位补码：`+5 = 0000 0101`，`-5 = 1111 1011`。\n\n'
   + FIG_TWOS_COMP + '\n\n'
   '数轴能解释一个经常被问到的问题：**为什么范围是 -128 ~ +127，不对称？**\n\n'
   '因为原码和反码都有两个零（`+0` 和 `-0`），而补码只有一个。省下来的那个编码'
   '（`1000 0000`）被分给了 -128。所以 -128 是个特例——**它没有对应的正数**，'
   '对它取反加一得到的还是它自己，而 `-(-128)` 会溢出。'),
  ('## 二、补码的妙处',
   '```text\n5 + (-5) = 0000 0101 + 1111 1011 = 1 0000 0000\n丢弃最高进位 → 0000 0000 = 0\n```\n\n'
   '减法转换为加法：`A - B = A + (-B)补`。硬件只需要加法器与求补电路。'),
  ('## 三、溢出判断',
   '**方法一（符号法）**：正数+正数得负数，或负数+负数得正数 → 溢出。\n\n'
   '**方法二（进位法）**：最高数值位进位 Cₙ 与符号位进位 Cₛ 不同 → 溢出。\n\n'
   '```text\nOF = Cₙ ⊕ Cₛ\n```\n\n'
   '> [!CAUTION] 进位不等于溢出\n> 无符号数看进位 CF，有符号数看溢出 OF；同一个加法两者可能不同。'),
  ('## 四、移位运算',
   '- 算术左移：低位补 0，可能溢出；\n'
   '- 算术右移：高位补符号位，保持符号；\n'
   '- 逻辑右移：高位补 0，用于无符号数。\n\n'
   '补码右移保留符号位，因此 `-4 >> 1 = -2`。'),
 ],
 fig([(25,68,135,46,'原码','符号+绝对值','b1'),(195,68,135,46,'反码','负数取反','b2'),
      (365,68,135,46,'补码','反码+1','b3'),(535,68,200,46,'加法器','加减统一','b5')],
     [(160,91,195,91,'l'),(330,91,365,91,'l'),(500,91,535,91,'l')],
     '图 1：从原码到补码，补码让硬件只需加法器',
     head='补码是整数运算的工程选择',foot='范围 [-2^(n-1), 2^(n-1)-1] · OF 用进位异或'),
 ('-128 为什么特殊',
  ['8 位补码 `1000 0000` 表示 -128，它没有对应原码。',
   '因此补码范围负数比正数多一个。',
   '求 `-128` 的相反数仍得 -128，属于溢出特例。'],
 ('区分 CF 与 OF', '无符号运算看进位 CF，有符号运算看溢出 OF；题目常同时问两个。')),
 ['把原码当补码直接运算', '认为进位就是溢出', '算术右移补 0',
  '忽略 8 位补码 -128 的特例', '混淆 CF 与 OF'],
 [('8 位补码的表示范围是多少？',
   '-128 到 +127，即 [-2^7, 2^7-1]。'),
  ('为什么计算机用补码？',
   '加减法可统一用加法器完成，符号位也能参与运算，电路更简单。'),
  ('如何判断有符号加法溢出？',
   '同号相加结果异号即溢出；或计算最高数值位进位与符号位进位的异或 OF。'),
  ('算术右移与逻辑右移的区别是什么？',
   '算术右移高位补符号位，保持数值符号；逻辑右移高位补 0，适合无符号数。')],
 example=('溢出判断练习', '''```text
8 位补码：  0111 1111 (+127) + 0000 0001 (+1)
结果：     1000 0000 (-128)
符号：正 + 正 = 负 → 溢出

另一种：   1000 0000 (-128) + 1111 1111 (-1)
结果：     0111 1111 (+127)
负 + 负 = 正 → 溢出
```'''),
 advanced=('乘法与除法的符号处理', '''原码乘除：符号位单独异或，数值位按无符号运算。

补码乘除：不能直接按普通补码手算，常用 Booth 算法把连续的 1 转换为加减操作，减少部分积数量。

考试通常不要求完整 Booth 流程，但要理解「补码乘法需要专门算法」这一点。''')
)

write(
 'data/floating-point','进阶',['浮点数','IEEE754','阶码','尾数','规格化'],
 '浮点数的科学计数法表示、IEEE 754 单双精度格式、规格化、范围与精度以及舍入误差。',
 '浮点数与 IEEE 754',
 ['浮点数把数表示为 `N = M × 2^E`，M 是尾数，E 是阶码；类似十进制科学计数法。',
  'IEEE 754 单精度 32 位：1 符号位 + 8 阶码位 + 23 尾数位；阶码用移码，尾数隐含最高位 1。',
  '浮点能表示很大范围，但精度有限且运算不满足结合律。'],
 [
  ('## 一、浮点格式',
   '```text\n单精度：| S(1) | E(8) | M(23) |\n双精度：| S(1) | E(11) | M(52) |\n```\n\n'
   '规格化数真值：`(-1)^S × 1.M × 2^(E - bias)`\n\n'
   '单精度 bias=127，双精度 bias=1023。\n\n'
   + FIG_IEEE754 + '\n\n'
   '**阶码存的是"加了偏移之后"的值，不是真实指数。** 用偏移而不是补码，'
   '是为了让浮点数可以直接按无符号整数比较大小——这对硬件排序和比较电路是实打实的简化。\n\n'
   '所以看到阶码字段是 `10000001`（129）时，真实指数是 `129 - 127 = 2`。'),
  ('## 二、规格化',
   '尾数最高有效位必须是 1，且被隐含不存储。例：`1.01₂ × 2^3` 只存尾数 `01...0`。\n\n'
   '> [!NOTE] 为什么隐含 1\n> 规格化二进制尾数整数位恒为 1，省下一位等于多一位精度。'),
  ('## 三、范围与精度',
   '- 单精度最大阶码 127，最小 -126（非规格数另算）；\n'
   '- 有效十进制精度约 7 位（23 位尾数）；\n'
   '- 双精度约 15～16 位。\n\n'
   '阶码决定范围，尾数决定精度。'),
  ('## 四、特殊值与误差',
   '| E 全 0 | M 全 0 → ±0；否则非规格数 |\n'
   '| E 全 1 | M 全 0 → ±∞；否则 NaN |\n\n'
   '舍入方式：就近舍入（默认）、向 0、向 +∞、向 -∞。\n\n'
   '由于精度有限：`(0.1 + 0.2) != 0.3` 在二进制浮点里是正常现象。'),
 ],
 fig([(25,68,150,46,'符号位 S','正负','b1'),(205,68,150,46,'阶码 E','移码表示范围','b2'),
      (385,68,150,46,'尾数 M','隐含最高 1','b3'),(565,68,170,46,'真值','(-1)^S×1.M×2^(E-bias)','b5')],
     [(175,91,205,91,'l'),(355,91,385,91,'l'),(535,91,565,91,'l')],
     '图 1：IEEE 754 三段字段共同决定浮点数值',
     head='阶码管范围，尾数管精度',foot='单精度 bias=127 · 尾数隐含 1 · 浮点不满足结合律'),
 ('浮点比较要小心',
  ['不要用相等直接比较两个浮点计算结果，应设置误差阈值。',
   '大数加小数可能被舍入掉，导致「加了等于没加」。',
   '累加顺序不同结果可能不同，并行规约尤其明显。'],
 ('精度需求决定类型', '金融计算用十进制或定点；科学计算用浮点并分析误差。')),
 ['把阶码当原码直接算', '忘记隐含的 1', '用浮点做精确金额比较',
  '认为尾数位数决定范围', '忽略非规格数和 NaN'],
 [('IEEE 754 单精度格式是什么？',
   '1 位符号、8 位阶码、23 位尾数；阶码偏置 127，尾数隐含最高位 1。'),
  ('规格化浮点真值公式是什么？',
   '(-1)^S × 1.M × 2^(E-bias)。'),
  ('阶码与尾数分别决定什么？',
   '阶码决定表示范围，尾数决定精度。'),
  ('为什么 0.1+0.2 不等于 0.3？',
   '十进制小数无法精确表示为有限二进制浮点，运算会发生舍入误差。')],
 example=('手算一个单精度数', '''```text
已知 bits = 0x40400000 = 0100 0000 0100 0000 0000 0000 0000 0000
S = 0
E = 1000 0000₂ = 128 → e = 128 - 127 = 1
M = 1000000...₂ → 1.M = 1.1₂ = 1.5

真值 = (-1)^0 × 1.5 × 2^1 = 3.0
```'''),
 advanced=('浮点运算的流水线代价', '''浮点加减法要比定点复杂得多：对阶 → 尾数运算 → 规格化 → 舍入。

- 对阶时小阶向大阶对齐，尾数右移可能丢失低位；
- 结果可能需要左规或右规；
- 现代 CPU 用独立 FPU 流水线，延迟与吞吐不同于整数部件。

理解这些步骤能解释为什么浮点指令 CPI 通常更高。''')
)

write(
 'data/check-code','基础',['奇偶校验','海明码','CRC','字符编码'],
 '奇偶校验、海明码与 CRC 的检错纠错能力，以及 ASCII、Unicode 等字符编码的基本思路。',
 '校验码与字符编码',
 ['校验码通过增加冗余位发现（或纠正）传输与存储中的错误。',
  '奇偶校验只能检 1 位错；海明码可纠 1 位错；CRC 检错能力强，广泛用于网络与存储。',
  '字符编码解决「文字如何变成二进制」：ASCII → Unicode → UTF-8。'],
 [
  ('## 一、奇偶校验',
   '在数据后加 1 位，使 1 的个数为奇数（奇校验）或偶数（偶校验）。\n\n'
   '检错能力：能发现奇数位错误；偶数位错误检测不到。实现简单，常用于低要求场景。'),
  ('## 二、海明码',
   '在 k 位数据中插入 r 位校验位，满足：`2^r ≥ k + r + 1`。\n\n'
   '校验位放在 2ⁱ 位置（1、2、4、8…），每个校验位覆盖一组特定位置。\n\n'
   + FIG_HAMMING + '\n\n'
   '**位置为什么这么选，是整个海明码最值得想明白的一点。** 规则是：'
   '校验位 `P_k` 负责所有「位置编号的二进制里第 k 位为 1」的位。比如位置 7 = `0111`，'
   '它同时被 P1、P2、P4 覆盖。\n\n'
   '这样安排之后，**出错位置可以被直接算出来**：把所有报错的校验位编号加起来就是错误位置。'
   '比如 P1 和 P4 报错而 P2 正常，说明出错位置是 `1 + 4 = 5`。不需要逐位比对，'
   '这就是校验位必须放在 2 的幂次位置的原因。\n\n'
   '> [!TIP] 纠错一位，检错两位\n> 常用海明码可纠正 1 位错误；增加一个总校验位可检测 2 位错误。'),
  ('## 三、CRC',
   '循环冗余校验把数据看作多项式，除以生成多项式 G(x)，把余数作为校验码。\n\n'
   '接收端重新计算余数：为 0 则认为无错。\n\n'
   '特点：检错能力强、实现简单（移位寄存器），广泛用于以太网、磁盘与压缩软件。'),
  ('## 四、字符编码',
   '| 编码 | 特点 |\n| --- | --- |\n'
   '| ASCII | 7 位，128 个字符 |\n'
   '| GB2312/GBK | 中文扩展，兼容 ASCII |\n'
   '| Unicode | 统一码点空间 |\n'
   '| UTF-8 | 变长 1～4 字节，兼容 ASCII |'),
 ],
 fig([(25,66,130,44,'原始数据','k 位','b1'),(180,66,130,44,'加冗余','奇偶/海明/CRC','b2'),
      (335,66,130,44,'传输/存储','可能出错','b3'),(490,66,120,44,'校验','检错/纠错','b5'),
      (635,66,100,44,'结果','接受/重传','b1')],
     [(155,88,180,88,'l'),(310,88,335,88,'l'),(465,88,490,88,'l'),(610,88,635,88,'l')],
     '图 1：校验码的基本思路——用冗余换可靠',
     head='冗余位是检错纠错的成本',foot='奇偶检 1 位 · 海明纠 1 位 · CRC 强检错'),
 ('编码兼容很重要',
  ['UTF-8 兼容 ASCII，是互联网主流编码。',
   '乱码通常来自编码与解码方式不一致。',
   '中文在不同编码下一个字符占 2～4 字节，计算长度时要明确编码。'],
 ('CRC 不是加密', 'CRC 能检测随机错误，但不能防止恶意篡改；安全场景需要哈希或签名。')),
 ['认为偶校验能检测所有错误', '海明码校验位随便放', '把 CRC 当加密',
  '混淆 Unicode 与 UTF-8', '默认所有中文占 2 字节'],
 [('奇偶校验能检测什么错误？',
   '能检测奇数位错误，无法检测偶数位错误。'),
  ('海明码校验位数如何确定？',
   '满足 2^r ≥ k + r + 1，其中 k 是数据位数、r 是校验位数。'),
  ('CRC 的原理是什么？',
   '把数据多项式除以生成多项式，余数作为校验码；接收端重算余数为 0 则认为无错。'),
  ('Unicode 与 UTF-8 的关系是什么？',
   'Unicode 定义字符与码点，UTF-8 是码点的一种变长字节编码方式。')],
 example=('海明码校验位数', '''```text
数据 8 位：k = 8
找 r 使 2^r ≥ 8 + r + 1
r=4: 16 ≥ 13 ✔

所以 8 位数据至少需要 4 位校验位，构成 12 位海明码。
```'''),
 advanced=('检错码与纠错码的取舍', '''纠错需要更多冗余与更复杂电路：

- 存储系统常用 ECC 内存，可纠 1 位、检 2 位；
- 网络协议多用 CRC 检测，出错重传而不是就地纠正；
- 深空通信用更强的纠错码，因为重传代价极高。

选择依据是「重传成本」与「冗余成本」的比较。''')
)

print('coa data done')
