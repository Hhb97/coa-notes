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
 example=('一章一张图', '''
整本书可以压成六个问题，每一章回答其中一个：

| 章 | 它回答什么 | 一句话答案 |
| --- | --- | --- |
| 数据表示 | 0 和 1 怎么表示数 | 补码让加减统一，浮点用精度换范围 |
| 存储系统 | 数据放哪、取多快 | 分层 + 局部性，上层小而快、下层大而慢 |
| 指令系统 | CPU 认什么命令 | 指令集是契约，寻址方式决定访存次数 |
| CPU | 一条指令怎么被执行 | 数据通路搬数据，控制器发信号 |
| 流水线 | 怎么提高吞吐 | 重叠执行，冒险是代价 |
| 总线与 I/O | 外设怎么接进来 | 仲裁定秩序，中断与 DMA 定分工 |

**六章之间不是并列的，是有依赖的。** 顺序建议：

```text
数据表示 → 指令系统 → CPU → 流水线
                ↓
            存储系统 → 总线与 I/O
```

先有数据表示才谈得上指令，先懂单周期 CPU 才谈得上流水线。存储系统可以在任何时候插进来，但它和流水线一起看效果最好——**因为流水线的停顿有一大半来自访存**。

复习时反过来用这张表：合上书，对着「它回答什么」那一列自己说出答案，说不出来的那一章就是该重看的。
'''),
 advanced=('与体系结构的分工', '''
「组成原理」和「体系结构」常被混用，它们的分界线其实很清楚：

<figure class="fig">
<svg viewBox="0 0 760 266" class="dg" role="img" aria-label="图 3：以指令集为界划分体系结构、组成与实现三个层次">
<text class="th" x="380" y="28" text-anchor="middle">指令集是分界线，上下两边关心的事不同</text>
<rect class="b1" x="120" y="56" width="520" height="46" rx="9"/>
<text class="ts" x="380" y="72" text-anchor="middle" dominant-baseline="middle">计算机体系结构</text>
<text class="ts" x="380" y="90" text-anchor="middle" dominant-baseline="middle">指令集、寻址方式、数据类型，程序员看得见</text>
<rect class="b4" x="120" y="108" width="520" height="32" rx="8"/>
<text class="ts" x="380" y="124" text-anchor="middle" dominant-baseline="middle">指令集：这条线以上是契约，以下是实现</text>
<rect class="b2" x="120" y="146" width="520" height="46" rx="9"/>
<text class="ts" x="380" y="162" text-anchor="middle" dominant-baseline="middle">计算机组成</text>
<text class="ts" x="380" y="180" text-anchor="middle" dominant-baseline="middle">数据通路、控制器、存储层次，怎么把契约兑现</text>
<rect class="b3" x="120" y="198" width="520" height="40" rx="9"/>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">具体实现：工艺、布局布线、时序收敛</text>
<text class="ta" x="380" y="258" text-anchor="middle">同一个指令集可以有十种组成方式，这就是兼容性的来源</text>
</svg>
<figcaption>图 3：契约与实现分离，是整个计算机工业能分工的前提</figcaption>
</figure>

这条分界线的实际意义，在三个地方能看到：

- **同一份二进制能在十年前和今天的 CPU 上都跑。** 因为契约没变，变的只是下面两层。
- **服务器核和手机核可以用同一个指令集。** 一个做宽发射大缓存，一个做窄发射低功耗，性能差十倍，契约完全一样。
- **这门课为什么叫「组成原理」。** 它讲的是中间那一层：给定一份契约，硬件怎么把它兑现，以及各种兑现方式的代价。

所以做题时如果分不清一个概念属于哪一层，就问：**程序员写汇编时能不能感知到它？** 能，是体系结构；不能，是组成或实现。Cache 大小属于组成（程序员看不见，只能感知到快慢），寄存器个数属于体系结构（汇编里直接写出来）。
''')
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
 example=('算一次性能', '''
一个程序 10 亿条指令，CPI 1.5，主频 3 GHz：

```text
CPU 时间 = 指令数 × CPI ÷ 主频
         = 1e9 × 1.5 ÷ 3e9
         = 0.5 秒
```

三个因子分别由谁决定，这才是公式真正有用的地方：

| 因子 | 谁决定 | 怎么改 |
| --- | --- | --- |
| 指令数 | 算法、编译器、指令集 | 换算法、开优化、用更强的指令 |
| CPI | 微架构 | 流水线、Cache、分支预测 |
| 主频 | 工艺、电路设计 | 换工艺、加深流水线 |

**关键是它们互相制约**，所以不能只盯一个：

```text
RISC：指令简单 → CPI 降到接近 1，但指令数上升三成
深流水：主频能提一倍，但分支惩罚变大 → CPI 上升
编译器优化：指令数降两成，但可能让 Cache 局部性变差 → CPI 上升
```

举个具体的：把流水线从 10 段加深到 20 段，主频从 2 GHz 提到 3.5 GHz（涨 75%），但 CPI 从 1.2 升到 1.5（涨 25%）。

```text
原来 = 1e9 × 1.2 ÷ 2.0e9 = 0.60 秒
现在 = 1e9 × 1.5 ÷ 3.5e9 = 0.43 秒    快了 28%
```

**主频涨 75%，实际只快 28%。** 这就是为什么「主频越高越快」是个很不可靠的判断——它只是三个因子中的一个。
'''),
 advanced=('性能评价的层次', '''
MIPS（每秒百万条指令）看起来是个性能指标，但它有个致命问题：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：MIPS 数值更高的机器实际执行同一程序反而更慢">
<text class="th" x="380" y="28" text-anchor="middle">MIPS 高，不等于跑得快</text>
<rect class="bg" x="30" y="52" width="330" height="140" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">A 机</text>
<text class="ts" x="195" y="102" text-anchor="middle">主频 2 GHz，CPI 1.0</text>
<text class="ts" x="195" y="126" text-anchor="middle">MIPS = 2000</text>
<text class="ts" x="195" y="150" text-anchor="middle">但这段程序要 20 亿条指令</text>
<text class="ta" x="195" y="176" text-anchor="middle">耗时 1.0 秒</text>
<rect class="bg" x="400" y="52" width="330" height="140" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">B 机</text>
<text class="ts" x="565" y="102" text-anchor="middle">主频 2 GHz，CPI 4.0</text>
<text class="ts" x="565" y="126" text-anchor="middle">MIPS = 500</text>
<text class="ts" x="565" y="150" text-anchor="middle">但这段程序只要 2 亿条指令</text>
<text class="ta" x="565" y="176" text-anchor="middle">耗时 0.4 秒</text>
<text class="ta" x="380" y="216" text-anchor="middle">MIPS 差了四倍，实际 B 机快一倍半</text>
<rect class="bg" x="40" y="230" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="247" text-anchor="middle" dominant-baseline="middle">因为「一条指令」在两个指令集里不是同一个工作量</text>
</svg>
<figcaption>图 3：指令数不可比时，每秒多少条指令就没有意义</figcaption>
</figure>

性能指标按可靠性排，从低到高是这样：

| 指标 | 可比性 | 问题 |
| --- | --- | --- |
| 主频 | 最差 | 只是三因子之一 |
| MIPS | 差 | 跨指令集完全不可比 |
| MFLOPS | 中 | 只对浮点密集程序有意义 |
| 基准测试分数 | 较好 | 取决于测试集是否代表你的负载 |
| **跑你自己的程序** | **最好** | 没有可比性问题，但只对你有效 |

**最后一行才是唯一可靠的办法。** 前面几个的价值在于「在没法跑真实程序时提供一个粗略参照」，而不是「用来下结论」。

这和前面讲 Amdahl 定律是同一件事的两面：Amdahl 说「优化不可改进的部分没用」，这里说「指标测不到你关心的部分也没用」——**都在提醒先搞清楚时间实际花在哪**。
''')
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
 example=('快速换算', '''
求 -45 的 8 位补码：

```text
45      = 0010 1101
取反     = 1101 0010
加 1     = 1101 0011 = D3H
```

**更快的办法**：从右往左找到第一个 1，它和它右边的位不变，左边全部取反。

```text
0010 1101
       ↑ 最右的 1 在第 0 位
第 0 位不变，其余取反 → 1101 0011   ✓ 一步到位
```

反过来验算：`1101 0011` 最高位是 1 为负，取反加 1 得 `0010 1101` = 45，所以它是 -45。

进制换算同样有捷径——**二进制与十六进制、八进制之间是整组对应的**：

```text
二进制 → 十六进制：从右往左每 4 位一组
  1101 0011  →  D 3  →  D3H
二进制 → 八进制：从右往左每 3 位一组
  11 010 011  →  3 2 3  →  323Q
```

所以考试里遇到「十进制转八进制」，走二进制中转比直接除 8 取余快得多：先转二进制（熟悉的 128/64/32... 凑数），再三位一组。

一个常错的点：**分组一定从右往左**。`1101 0011` 转八进制，左边那组只剩 2 位要补成 `011`，不是 `110`。
'''),
 advanced=('定点与浮点编码的取舍', '''
同样 32 位，两种编码方式分到的「范围」和「精度」完全不同：

<figure class="fig">
<svg viewBox="0 0 760 264" class="dg" role="img" aria-label="图 3：浮点数在数轴上的分布随数值增大而变稀疏">
<text class="th" x="380" y="28" text-anchor="middle">同样 32 位，浮点用精度换了范围</text>
<line class="l" x1="60" y1="120" x2="700" y2="120" marker-end="url(#arr)"/>
<line class="ld" x1="80" y1="108" x2="80" y2="132"/>
<line class="ld" x1="88" y1="108" x2="88" y2="132"/>
<line class="ld" x1="96" y1="108" x2="96" y2="132"/>
<line class="ld" x1="104" y1="108" x2="104" y2="132"/>
<line class="ld" x1="112" y1="108" x2="112" y2="132"/>
<line class="ld" x1="120" y1="108" x2="120" y2="132"/>
<line class="ld" x1="128" y1="108" x2="128" y2="132"/>
<line class="ld" x1="136" y1="108" x2="136" y2="132"/>
<line class="ld" x1="160" y1="108" x2="160" y2="132"/>
<line class="ld" x1="176" y1="108" x2="176" y2="132"/>
<line class="ld" x1="192" y1="108" x2="192" y2="132"/>
<line class="ld" x1="208" y1="108" x2="208" y2="132"/>
<line class="ld" x1="224" y1="108" x2="224" y2="132"/>
<line class="ld" x1="270" y1="108" x2="270" y2="132"/>
<line class="ld" x1="302" y1="108" x2="302" y2="132"/>
<line class="ld" x1="334" y1="108" x2="334" y2="132"/>
<line class="ld" x1="366" y1="108" x2="366" y2="132"/>
<line class="ld" x1="440" y1="108" x2="440" y2="132"/>
<line class="ld" x1="504" y1="108" x2="504" y2="132"/>
<line class="ld" x1="568" y1="108" x2="568" y2="132"/>
<line class="ld" x1="660" y1="108" x2="660" y2="132"/>
<text class="ts" x="104" y="152" text-anchor="middle">小数附近很密</text>
<text class="ts" x="300" y="152" text-anchor="middle">中间渐疏</text>
<text class="ts" x="600" y="152" text-anchor="middle">大数附近很疏</text>
<text class="ta" x="380" y="186" text-anchor="middle">单精度存不下 16777217，因为那里的间隔已经大于 1</text>
<rect class="bg" x="40" y="200" width="680" height="56" rx="9"/>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">定点：范围约正负 21 亿，间隔恒为 1，分布均匀</text>
<text class="ts" x="380" y="240" text-anchor="middle" dominant-baseline="middle">浮点：范围到 10 的 38 次方，但有效数字只有约 7 位十进制</text>
</svg>
<figcaption>图 3：浮点数在数轴上不是均匀的，越往大处越稀</figcaption>
</figure>

**「有效数字约 7 位」这一句，是绝大多数浮点坑的根源：**

- `16777217`（也就是 2 的 24 次方加 1）存不进 float，会变成 16777216。所以用 float 存订单号、用户 ID 这类大整数是错的。
- `0.1 + 0.2 != 0.3`，因为 0.1 在二进制里是无限循环小数，存进去就已经不精确了。
- 大数加小数时小数会被吃掉：`1e8 + 1.0` 在 float 下还是 `1e8`，因为那个量级的间隔已经是 8 了。

对应的三条实践：

```text
金额  → 用定点整数存「分」，不用浮点
ID    → 用整数或字符串，不用浮点
累加  → 从小到大加，或者用 Kahan 求和补偿误差
```

**定点不是过时的东西**，它在金融、信号处理、嵌入式里仍然是首选——因为那些场景要的是「精度确定」，而不是「范围大」。
''')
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
 example=('溢出判断练习', '''
8 位补码，三道题：

```text
(+100) + (+50)
  0110 0100 + 0011 0010 = 1001 0110
  两个正数相加得到负数            → 溢出
  次高位进位 1，最高位进位 0，异或 = 1 → 溢出  ✓

(-100) + (-50)
  1001 1100 + 1100 1110 = 1 0110 1010（舍去最高进位）
  两个负数相加得到正数            → 溢出
  次高位进位 0，最高位进位 1，异或 = 1 → 溢出  ✓

(+100) + (-50)
  0110 0100 + 1100 1110 = 1 0011 0010 = 50
  异号相加                        → 不可能溢出  ✓
```

第三行是最有用的一条先验：**异号相加永远不会溢出**。因为结果的绝对值一定小于两个加数中较大的那个，不可能跑出范围。

所以判断时可以先看符号：异号直接跳过，同号才需要进一步判断。这能省掉一半的工作量。

顺带一个常错点：**溢出和进位不是一回事**。

```text
(+100) + (-50) = 50
  最高位有进位（CF = 1），但没有溢出（OF = 0）
```

CF 看的是无符号运算有没有超范围，OF 看的是有符号运算有没有超范围。**同一次加法，两个标志各说各的**——用哪个取决于你把这些位当有符号还是无符号看，而硬件并不知道。
'''),
 advanced=('乘法与除法的符号处理', '''
三种溢出判断方法，硬件为什么偏偏选了第二种：

<figure class="fig">
<svg viewBox="0 0 760 264" class="dg" role="img" aria-label="图 3：补码加法溢出判断的三种等价方法">
<text class="th" x="380" y="28" text-anchor="middle">溢出判断的三种方法，结果一定一致</text>
<rect class="b1" x="40" y="62" width="200" height="38" rx="8"/>
<text class="ts" x="140" y="81" text-anchor="middle" dominant-baseline="middle">看符号</text>
<text class="ta" x="260" y="86">同号相加却得到异号，就是溢出</text>
<rect class="b2" x="40" y="108" width="200" height="38" rx="8"/>
<text class="ts" x="140" y="127" text-anchor="middle" dominant-baseline="middle">看两个进位</text>
<text class="ta" x="260" y="132">最高位进位与次高位进位异或</text>
<rect class="b3" x="40" y="154" width="200" height="38" rx="8"/>
<text class="ts" x="140" y="173" text-anchor="middle" dominant-baseline="middle">用双符号位</text>
<text class="ta" x="260" y="178">两个符号位不相同就是溢出</text>
<text class="ta" x="380" y="214" text-anchor="middle">异号相加永远不会溢出，这是最有用的一条先验</text>
<rect class="bg" x="40" y="228" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="242" text-anchor="middle" dominant-baseline="middle">硬件用第二种：两个进位本来就在，不需要额外判断逻辑</text>
</svg>
<figcaption>图 3：三种方法数学上等价，实现代价差很多</figcaption>
</figure>

乘法的符号处理是另一个「补码更省事」的例子。

**原码乘法**要分两步：符号位单独异或，数值位单独相乘，最后拼起来。逻辑上清楚，但要两套通路。

**补码乘法**可以一次算完，办法是 Booth 算法——它把乘数的相邻两位看成一组，按 `00/01/10/11` 四种情况决定加、减还是跳过。符号扩展被自然地包含在规则里，不需要单独处理。

Booth 还有个附带好处：**连续的 1 可以跳过**。乘以 `0111 1110` 这种数时，原本要做 6 次加法，Booth 只要 2 次（一次加一次减）。所以它对「乘以接近 2 的幂的数」特别快。

**除法则相反，补码除法比原码更麻烦**（上商的判断规则不直观），所以很多实现仍然是先取绝对值做无符号除法、最后补符号。这也是为什么在大多数处理器上**除法比乘法慢一个数量级**——它既不能像乘法那样用阵列并行展开，符号处理也更啰嗦。
''')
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
 example=('手算一个单精度数', '''
把 -6.25 编码成 IEEE 754 单精度：

```text
1. 取绝对值转二进制   6.25 = 110.01B
2. 规格化             110.01 = 1.1001 × 2^2
3. 符号位 S           负数 → 1
4. 阶码 E             真实阶 2 + 偏移 127 = 129 = 1000 0001
5. 尾数 M             去掉隐含的「1.」，留 1001，右补 0
                      → 100 1000 0000 0000 0000 0000

结果 = 1 10000001 10010000000000000000000
     = C0C8 0000H
```

反过来，解码 `4120 0000H`：

```text
0100 0001 0010 0000 ...
S = 0                      → 正
E = 1000 0010 = 130        → 真实阶 130 - 127 = 3
M = 010 0000...            → 尾数 1.0100
值 = 1.0100B × 2^3 = 1010.0B = 10.0
```

三个最容易错的地方：

- **偏移量是 127 不是 128。** 单精度 8 位阶码，偏移 127；双精度 11 位，偏移 1023。
- **隐含的那个 1 不存。** 规格化之后尾数一定是 `1.xxx`，所以那个 1 不占位——这等于白赚一位精度。
- **阶码全 0 和全 1 是保留的。** 全 0 表示非规格化数或零，全 1 表示无穷或 NaN。所以真实阶码范围是 -126 到 +127，不是 -127 到 +128。
'''),
 advanced=('浮点运算的流水线代价', '''
浮点加法为什么比乘法还慢？看它的五步就清楚了：

<figure class="fig">
<svg viewBox="0 0 760 238" class="dg" role="img" aria-label="图 3：浮点加法的五个步骤，其中两步需要变长移位">
<text class="th" x="380" y="28" text-anchor="middle">浮点加法比乘法还慢，慢在两次移位</text>
<rect class="b4" x="20" y="66" width="135" height="48" rx="8"/>
<text class="ts" x="87" y="84" text-anchor="middle" dominant-baseline="middle">① 对阶</text>
<text class="ts" x="87" y="102" text-anchor="middle" dominant-baseline="middle">小阶对齐大阶，移位</text>
<rect class="b2" x="167" y="66" width="135" height="48" rx="8"/>
<text class="ts" x="234" y="84" text-anchor="middle" dominant-baseline="middle">② 尾数相加</text>
<text class="ts" x="234" y="102" text-anchor="middle" dominant-baseline="middle">就是定点加法</text>
<rect class="b4" x="314" y="66" width="135" height="48" rx="8"/>
<text class="ts" x="381" y="84" text-anchor="middle" dominant-baseline="middle">③ 规格化</text>
<text class="ts" x="381" y="102" text-anchor="middle" dominant-baseline="middle">结果左移或右移</text>
<rect class="b3" x="461" y="66" width="135" height="48" rx="8"/>
<text class="ts" x="528" y="84" text-anchor="middle" dominant-baseline="middle">④ 舍入</text>
<text class="ts" x="528" y="102" text-anchor="middle" dominant-baseline="middle">可能再次进位</text>
<rect class="b1" x="608" y="66" width="135" height="48" rx="8"/>
<text class="ts" x="675" y="84" text-anchor="middle" dominant-baseline="middle">⑤ 判溢出</text>
<text class="ts" x="675" y="102" text-anchor="middle" dominant-baseline="middle">阶码越界则上溢</text>
<text class="ta" x="380" y="136" text-anchor="middle">第一步和第三步都是变长移位，而乘法根本不需要对阶</text>
<rect class="bg" x="40" y="152" width="680" height="78" rx="9"/>
<text class="th" x="380" y="172" text-anchor="middle">两个很反直觉的后果</text>
<text class="ts" x="380" y="196" text-anchor="middle">浮点加法的延迟通常和乘法相当，有时还更长</text>
<text class="ts" x="380" y="218" text-anchor="middle">浮点加法不满足结合律：先加哪两个，结果可能不同</text>
</svg>
<figcaption>图 3：乘法只要「阶码相加、尾数相乘」，步骤反而比加法少</figcaption>
</figure>

第二条后果在工程上影响很大。

```text
(1e8 + 1.0) - 1e8  = 0.0     小数被大数吃掉了
1e8 + (1.0 - 1e8)  = 1.0     先算小的就没问题
```

所以**并行求和的结果和串行求和可能不同**：多线程把数组分块各自求和再合并，分块方式一变，结果的最后几位就变。这不是 bug，是浮点的固有性质。

对应的两条做法：

- 需要**可复现**时，固定求和顺序（比如规定分块大小），或者用 Kahan 补偿求和。
- 需要**精度**时，从小到大加，让小数有机会累积起来再参与大数的运算。

这也解释了为什么编译器的 `-ffast-math` 很危险：它允许编译器重排浮点运算顺序来提速，而重排之后的结果和原来不一定一样。
''')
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
 example=('海明码校验位数', '''
海明码要满足 `2^r ≥ k + r + 1`，其中 k 是数据位、r 是校验位。

k = 8 时试一下：

```text
r = 3:  2^3 = 8  ≥ 8 + 3 + 1 = 12   ✗
r = 4:  2^4 = 16 ≥ 8 + 4 + 1 = 13   ✓
所以 r = 4，总长 12 位，开销 50%
```

把 k 放大再算：

| 数据位 k | 校验位 r | 总长 | 开销占比 |
| --- | --- | --- | --- |
| 8 | 4 | 12 | 50% |
| 16 | 5 | 21 | 31% |
| 32 | 6 | 38 | 19% |
| 64 | 7 | 71 | **11%** |
| 1024 | 11 | 1035 | 1.1% |

**校验位是按对数增长的，数据位是线性的，所以数据块越大，开销占比越低。**

这解释了一个实际现象：**ECC 内存用 64 位数据配 8 位校验**（不是 7 位，多的那一位用来做 SECDED——纠 1 位错、检 2 位错），开销 12.5%。如果按 8 位数据一组做校验，开销会是 50%，内存条要贵一半，没人会买。

反过来，数据块也不能无限大：块越大，一个块里出现两位错的概率越高，而海明码只能纠一位。**所以 64 位是个权衡点**——既让开销降到可接受，又让双位错的概率足够低。
'''),
 advanced=('检错码与纠错码的取舍', '''
四种常见编码的能力和开销，差距在一个数量级上：

<figure class="fig">
<svg viewBox="0 0 760 270" class="dg" role="img" aria-label="图 3：四种校验编码的开销与纠错能力对比">
<text class="th" x="380" y="28" text-anchor="middle">检错还是纠错，差的是一个数量级的开销</text>
<rect class="b1" x="40" y="62" width="170" height="36" rx="8"/>
<text class="ts" x="125" y="80" text-anchor="middle" dominant-baseline="middle">奇偶校验</text>
<text class="ta" x="230" y="85">1 位开销，检 1 位错，不能纠</text>
<rect class="b2" x="40" y="108" width="170" height="36" rx="8"/>
<text class="ts" x="125" y="126" text-anchor="middle" dominant-baseline="middle">CRC</text>
<text class="ta" x="230" y="131">十几位开销，擅长检突发错，不能纠</text>
<rect class="b3" x="40" y="154" width="170" height="36" rx="8"/>
<text class="ts" x="125" y="172" text-anchor="middle" dominant-baseline="middle">海明码</text>
<text class="ta" x="230" y="177">64 位数据配 7 位，能纠 1 位错</text>
<rect class="b5" x="40" y="200" width="170" height="36" rx="8"/>
<text class="ts" x="125" y="218" text-anchor="middle" dominant-baseline="middle">ECC 内存</text>
<text class="ta" x="230" y="223">64 位数据配 8 位，纠 1 位检 2 位</text>
<text class="ta" x="380" y="258" text-anchor="middle">数据位越多校验位占比越低，所以 ECC 内存用 64 配 8</text>
</svg>
<figcaption>图 3：选哪种取决于「错了之后能不能重传」</figcaption>
</figure>

**判据只有一条：错了之后能不能重传。**

- **网络传输**可以重传，所以用 CRC 就够——只要能发现错误，让对方重发一次即可。CRC 检突发错的能力很强（一个 32 位 CRC 能检出所有长度不超过 32 的突发错），而开销只有几个字节。
- **内存**不能重传，数据已经在那里了，错了就是错了。所以必须能纠，用 ECC。
- **磁盘和固态盘**介于两者之间：内部用更强的纠错码（如 LDPC、BCH），纠不过来才报读错让上层重试。

还有一个常被忽略的维度：**检测到错误之后谁来处理**。ECC 内存纠正一位错时是静默的，但它会记录下来；如果某条内存的纠错次数在上涨，说明它快坏了——**这个计数器比等到宕机再查有用得多**，而很多机器根本没人去读它。
''')
)

print('coa data done')
