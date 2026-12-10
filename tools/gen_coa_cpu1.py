#!/usr/bin/env python3
"""组成原理：指令系统 3 篇 + CPU 结构与控制器 2 篇。"""
from pagegen import write, fig

# 页内第二张图：手写 SVG（pagegen.fig 只支持单行方块流程图）。
# 注意 <figure> 内部不能有空行，check.py 会校验。
FIG_ADDRESSING = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：几种寻址方式取到操作数需要的访存次数">
<text class="th" x="380" y="34" text-anchor="middle">寻址方式的差别，就是「取到操作数要访存几次」</text>
<text class="ts" x="40" y="75" dominant-baseline="middle">立即数</text>
<rect class="b2" x="170" y="60" width="200" height="30" rx="7"/>
<text class="tm" x="270" y="75" text-anchor="middle" dominant-baseline="middle">操作数就在指令里</text>
<text class="ta" x="400" y="75" dominant-baseline="middle">0 次访存</text>
<text class="ts" x="40" y="111" dominant-baseline="middle">寄存器</text>
<rect class="b2" x="170" y="96" width="200" height="30" rx="7"/>
<text class="tm" x="270" y="111" text-anchor="middle" dominant-baseline="middle">操作数在寄存器</text>
<text class="ta" x="400" y="111" dominant-baseline="middle">0 次访存</text>
<text class="ts" x="40" y="147" dominant-baseline="middle">直接</text>
<rect class="b3" x="170" y="132" width="200" height="30" rx="7"/>
<text class="tm" x="270" y="147" text-anchor="middle" dominant-baseline="middle">EA = A</text>
<text class="ta" x="400" y="147" dominant-baseline="middle">1 次访存</text>
<text class="ts" x="40" y="183" dominant-baseline="middle">间接</text>
<rect class="b4" x="170" y="168" width="200" height="30" rx="7"/>
<text class="tm" x="270" y="183" text-anchor="middle" dominant-baseline="middle">EA = M[A]</text>
<text class="ta" x="400" y="183" dominant-baseline="middle">2 次访存</text>
<rect class="bg" x="40" y="196" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">访存次数直接决定指令执行时间，这是寻址方式选型的核心权衡</text>
<text class="ts" x="380" y="234" text-anchor="middle" dominant-baseline="middle">变址/基址多一次加法但不多访存，所以常用于数组和重定位</text>
</svg>
<figcaption>图 2：间接寻址最灵活也最慢——每多一层间接就多一次访存</figcaption>
</figure>'''

FIG_MICRO_OP = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：现代 x86 把 CISC 指令译码成微操作，再用 RISC 式流水线执行">
<text class="th" x="380" y="34" text-anchor="middle">现代 x86：外面 CISC，里面 RISC</text>
<rect class="b3" x="40" y="80" width="170" height="50" rx="9"/>
<text class="tb" x="125" y="96" text-anchor="middle" dominant-baseline="middle">CISC 指令</text>
<text class="ts" x="125" y="116" text-anchor="middle" dominant-baseline="middle">变长、复杂</text>
<line class="l" x1="210" y1="105" x2="250" y2="105" marker-end="url(#arr)"/>
<rect class="b5" x="250" y="80" width="180" height="50" rx="9"/>
<text class="tb" x="340" y="96" text-anchor="middle" dominant-baseline="middle">译码器</text>
<text class="ts" x="340" y="116" text-anchor="middle" dominant-baseline="middle">拆成微操作</text>
<line class="la" x1="430" y1="95" x2="470" y2="72" marker-end="url(#arr-a)"/>
<line class="la" x1="430" y1="105" x2="470" y2="110" marker-end="url(#arr-a)"/>
<line class="la" x1="430" y1="115" x2="470" y2="148" marker-end="url(#arr-a)"/>
<rect class="b2" x="470" y="56" width="130" height="32" rx="7"/>
<text class="ts" x="535" y="72" text-anchor="middle" dominant-baseline="middle">μop 1</text>
<rect class="b2" x="470" y="94" width="130" height="32" rx="7"/>
<text class="ts" x="535" y="110" text-anchor="middle" dominant-baseline="middle">μop 2</text>
<rect class="b2" x="470" y="132" width="130" height="32" rx="7"/>
<text class="ts" x="535" y="148" text-anchor="middle" dominant-baseline="middle">μop 3</text>
<line class="l" x1="600" y1="105" x2="630" y2="105" marker-end="url(#arr)"/>
<rect class="b1" x="630" y="80" width="110" height="50" rx="9"/>
<text class="ts" x="685" y="105" text-anchor="middle" dominant-baseline="middle">流水线执行</text>
<rect class="bg" x="40" y="176" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="194" text-anchor="middle" dominant-baseline="middle">所以「CISC 还是 RISC」在今天更多是指令集层面的区别</text>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">微架构上，x86 和 ARM 内部都是流水线化的 RISC 风格执行引擎</text>
</svg>
<figcaption>图 2：复杂指令被拆成简单微操作，流水线才跑得起来</figcaption>
</figure>'''

FIG_CYCLE_IMPL = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：单周期、多周期与流水线三种实现对时钟的利用方式">
<text class="th" x="380" y="34" text-anchor="middle">同样五个阶段，三种实现的时钟利用完全不同</text>
<text class="ts" x="40" y="75" dominant-baseline="middle">单周期</text>
<rect class="b4" x="150" y="58" width="560" height="34" rx="7"/>
<text class="ts" x="430" y="75" text-anchor="middle" dominant-baseline="middle">一条指令 = 一个长时钟周期（被最慢指令拖累）</text>
<text class="ts" x="40" y="129" dominant-baseline="middle">多周期</text>
<rect class="b3" x="150" y="112" width="105" height="34" rx="7"/>
<text class="tm" x="202" y="129" text-anchor="middle" dominant-baseline="middle">IF</text>
<rect class="b3" x="265" y="112" width="105" height="34" rx="7"/>
<text class="tm" x="317" y="129" text-anchor="middle" dominant-baseline="middle">ID</text>
<rect class="b3" x="380" y="112" width="105" height="34" rx="7"/>
<text class="tm" x="432" y="129" text-anchor="middle" dominant-baseline="middle">EX</text>
<rect class="b3" x="495" y="112" width="105" height="34" rx="7"/>
<text class="tm" x="547" y="129" text-anchor="middle" dominant-baseline="middle">MEM</text>
<rect class="b3" x="610" y="112" width="105" height="34" rx="7"/>
<text class="tm" x="662" y="129" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="40" y="183" dominant-baseline="middle">流水线</text>
<rect class="b2" x="150" y="166" width="560" height="34" rx="7"/>
<text class="ts" x="430" y="183" text-anchor="middle" dominant-baseline="middle">5 条指令分别处于 IF/ID/EX/MEM/WB —— 每周期出一个结果</text>
<rect class="bg" x="40" y="212" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="227" text-anchor="middle" dominant-baseline="middle">流水线不缩短单条指令的时间，只提高吞吐</text>
</svg>
<figcaption>图 2：单周期浪费在等最慢的那条指令，流水线把空闲填满</figcaption>
</figure>'''

FIG_FETCH_REGS = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：取指过程中 PC、MAR、主存、MDR、IR 的接力">
<text class="th" x="380" y="34" text-anchor="middle">取指：五个寄存器的接力</text>
<rect class="b1" x="30" y="80" width="120" height="46" rx="9"/>
<text class="tb" x="90" y="96" text-anchor="middle" dominant-baseline="middle">PC</text>
<text class="ts" x="90" y="116" text-anchor="middle" dominant-baseline="middle">指令地址</text>
<line class="l" x1="150" y1="103" x2="175" y2="103" marker-end="url(#arr)"/>
<rect class="b2" x="175" y="80" width="120" height="46" rx="9"/>
<text class="tb" x="235" y="96" text-anchor="middle" dominant-baseline="middle">MAR</text>
<text class="ts" x="235" y="116" text-anchor="middle" dominant-baseline="middle">送地址</text>
<line class="l" x1="295" y1="103" x2="320" y2="103" marker-end="url(#arr)"/>
<rect class="b3" x="320" y="80" width="130" height="46" rx="9"/>
<text class="tb" x="385" y="96" text-anchor="middle" dominant-baseline="middle">主存</text>
<text class="ts" x="385" y="116" text-anchor="middle" dominant-baseline="middle">按地址读</text>
<line class="l" x1="450" y1="103" x2="475" y2="103" marker-end="url(#arr)"/>
<rect class="b2" x="475" y="80" width="120" height="46" rx="9"/>
<text class="tb" x="535" y="96" text-anchor="middle" dominant-baseline="middle">MDR</text>
<text class="ts" x="535" y="116" text-anchor="middle" dominant-baseline="middle">接数据</text>
<line class="la" x1="595" y1="103" x2="620" y2="103" marker-end="url(#arr-a)"/>
<rect class="b5" x="620" y="80" width="110" height="46" rx="9"/>
<text class="tb" x="675" y="96" text-anchor="middle" dominant-baseline="middle">IR</text>
<text class="ts" x="675" y="116" text-anchor="middle" dominant-baseline="middle">存指令</text>
<text class="ta" x="380" y="158" text-anchor="middle">之后 PC 自动加一个指令长度，指向下一条</text>
<rect class="bg" x="40" y="176" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="194" text-anchor="middle" dominant-baseline="middle">MAR 和 MDR 是 CPU 与主存之间的唯一接口，所有访存都走它们</text>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">IR 里的操作码送译码器，地址码参与后续的有效地址计算</text>
</svg>
<figcaption>图 2：每条指令的开头都是这五步，区别只在后面怎么执行</figcaption>
</figure>'''

FIG_CONTROLLER = '''<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：硬布线控制器用组合逻辑算出信号，微程序控制器查微指令存储器">
<text class="th" x="380" y="34" text-anchor="middle">两种控制器：算出来 vs 查出来</text>
<rect class="bg" x="40" y="56" width="330" height="120" rx="10"/>
<text class="th" x="205" y="76" text-anchor="middle">硬布线</text>
<rect class="b2" x="60" y="90" width="290" height="32" rx="7"/>
<text class="ts" x="205" y="106" text-anchor="middle" dominant-baseline="middle">操作码 + 节拍 → 组合逻辑</text>
<rect class="b2" x="60" y="128" width="290" height="32" rx="7"/>
<text class="ts" x="205" y="144" text-anchor="middle" dominant-baseline="middle">直接输出控制信号</text>
<text class="ta" x="205" y="168" text-anchor="middle">快，但改指令要改电路</text>
<rect class="bg" x="390" y="56" width="330" height="120" rx="10"/>
<text class="th" x="555" y="76" text-anchor="middle">微程序</text>
<rect class="b3" x="410" y="90" width="290" height="32" rx="7"/>
<text class="ts" x="555" y="106" text-anchor="middle" dominant-baseline="middle">操作码 → 微程序入口</text>
<rect class="b3" x="410" y="128" width="290" height="32" rx="7"/>
<text class="ts" x="555" y="144" text-anchor="middle" dominant-baseline="middle">逐条读微指令出信号</text>
<text class="ta" x="555" y="168" text-anchor="middle">慢一拍，但改指令只改存储</text>
<rect class="bg" x="40" y="186" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="202" text-anchor="middle" dominant-baseline="middle">RISC 指令少且规整，适合硬布线；CISC 指令多且复杂，适合微程序</text>
</svg>
<figcaption>图 2：一个把控制逻辑固化进电路，一个把它变成可改写的"程序"</figcaption>
</figure>'''

write(
 'instruction/format','基础',['指令格式','寻址方式','操作码','地址码'],
 '指令字长、操作码与地址码的组织方式，以及立即数、直接、间接、寄存器、变址等常见寻址方式。',
 '指令格式与寻址方式',
 ['指令由操作码和地址码组成：操作码说明做什么，地址码说明操作数在哪。',
  '寻址方式决定「形式地址如何变成有效地址」，直接影响指令长度与灵活性。',
  '寄存器寻址最快，间接寻址最灵活但多次访存。'],
 [
  ('## 一、指令格式',
   '```text\n操作码 OP | 地址码 A1 | A2 | A3\n```\n\n'
   '- 零地址：隐含操作数（如栈操作）；\n'
   '- 一地址：另一个操作数隐含在累加器；\n'
   '- 二地址：`A1 ← A1 op A2`；\n'
   '- 三地址：`A1 ← A2 op A3`，不破坏源操作数。\n\n'
   '地址数越多，表达力越强，但指令字越长。\n\n'
   + FIG_ADDRESSING + '\n\n'
   '**寻址方式之间的真正差别，是取到操作数要访存几次。** 立即数和寄存器寻址不访存，'
   '直接寻址访存一次，间接寻址两次——每多一层间接就多一次访存，这是实打实的时间代价。\n\n'
   '变址和基址寻址则是个折中：它们多做一次加法（EA = 基址 + 偏移），但**不增加访存次数**，'
   '所以特别适合数组遍历和程序重定位。'),
  ('## 二、常见寻址方式',
   '| 方式 | 有效地址 EA | 特点 |\n| --- | --- | --- |\n'
   '| 立即数 | 操作数在指令中 | 最快，范围受限 |\n'
   '| 直接 | EA = A | 一次访存 |\n'
   '| 间接 | EA = M[A] | 多次访存，灵活 |\n'
   '| 寄存器 | EA = R | 不访存，最快 |\n'
   '| 变址 | EA = A + (R) | 数组访问 |\n'
   '| 基址 | EA = (B) + A | 重定位 |\n'
   '| 相对 | EA = PC + A | 分支跳转 |'),
  ('## 三、扩展操作码',
   '当地址数减少时，可把腾出的位用于扩展操作码，从而在固定字长内表示更多指令。\n\n'
   '> [!TIP] 常考题型\n> 给定指令字长与地址位数，计算最多可有多少条零地址/一地址/二地址指令。'),
  ('## 四、设计取舍',
   '- 指令长度固定：译码简单，流水线好做；\n'
   '- 指令长度可变：代码密度高，但译码复杂；\n'
   '- 更多寄存器能减少访存，但增加指令位数与上下文切换成本。'),
 ],
 fig([(25,66,130,44,'形式地址 A','指令字段','b1'),(180,66,130,44,'寻址方式','变换规则','b2'),
      (335,66,130,44,'有效地址 EA','实际位置','b3'),(490,66,120,44,'取操作数','访存/寄存器','b5'),
      (635,66,100,44,'运算','ALU','b1')],
     [(155,88,180,88,'l'),(310,88,335,88,'l'),(465,88,490,88,'l'),(610,88,635,88,'l')],
     '图 1：寻址方式把形式地址变成有效地址',
     head='寻址方式解决「操作数在哪」',foot='寄存器最快 · 间接最灵活 · 变址适合数组'),
 ('相对寻址与 PC',
  ['相对寻址的基准是当前 PC（通常指向下一条指令），不是当前指令地址。',
   '分支范围由地址字段位数决定，短跳转用 8 位偏移很常见。',
   '位置无关代码大量使用相对寻址。'],
 ('形式地址 ≠ 有效地址', '考试常直接考 EA 的计算，务必区分指令里的 A 与真正访问的地址。')),
 ['把形式地址当有效地址', '相对寻址基准用错', '间接寻址少算访存次数',
  '忽略指令字长限制', '混淆基址与变址的用途'],
 [('指令由哪两部分组成？',
   '操作码与地址码；操作码指明操作类型，地址码指明操作数位置或形式地址。'),
  ('寄存器寻址为什么最快？',
   '操作数在寄存器中，不需要访存，而寄存器访问速度远高于主存。'),
  ('变址寻址适合什么场景？',
   '数组遍历：基址 A 固定，变址寄存器内容随下标变化。'),
  ('相对寻址的基准是什么？',
   '程序计数器 PC 的内容，通常指向当前指令之后的下一条指令。')],
 example=('EA 计算', '''
设 `R1 = 2000`，变址寄存器 `X = 50`，指令中形式地址 `A = 1000`，内存 `(2000) = 3000`：

| 寻址方式 | 有效地址 EA | 访存次数 | 操作数 |
| --- | --- | --- | --- |
| 立即寻址 | — | 0 | 1000（就是 A 本身） |
| 直接寻址 | 1000 | 1 | (1000) |
| 寄存器寻址 | — | 0 | 2000（R1 的值） |
| 寄存器间接 | 2000 | 1 | 3000 |
| 间接寻址 | (1000) | 2 | ((1000)) |
| 变址寻址 | 1000 + 50 = 1050 | 1 | (1050) |
| 相对寻址 | PC + 1000 | 1 | 按当前 PC 算 |

**访存次数那一列才是性能上的关键。** 间接寻址要两次访存：一次取地址、一次取数据。在 Cache 都命中的情况下这是 2 ns，一旦第一次就缺失，代价直接到 100 ns 以上。

这解释了为什么 RISC 架构大多**只保留寄存器间接和变址两种**：

- 立即数和寄存器寻址不访存，零成本；
- 寄存器间接、变址各一次访存，可预测；
- 间接寻址两次访存，而且第二次的地址要等第一次的结果——这在流水线里是实打实的停顿，编译器也没法提前调度。

**少掉的那几种寻址方式，编译器都能用两三条简单指令拼出来**，而且拼出来的版本还能被流水线更好地调度。
'''),
 advanced=('寻址方式与编译器', '''
指令长度是一道预算题——字段总宽度是固定的，想给某一项多分几位，就得从别处拿：

<figure class="fig">
<svg viewBox="0 0 760 256" class="dg" role="img" aria-label="图 3：32 位定长指令的字段划分与取舍">
<text class="th" x="380" y="28" text-anchor="middle">指令长度是一道预算题</text>
<rect class="b1" x="60" y="66" width="120" height="40" rx="6"/>
<text class="ts" x="120" y="86" text-anchor="middle" dominant-baseline="middle">操作码 6 位</text>
<rect class="b2" x="180" y="66" width="100" height="40" rx="6"/>
<text class="ts" x="230" y="86" text-anchor="middle" dominant-baseline="middle">rs 5 位</text>
<rect class="b2" x="280" y="66" width="100" height="40" rx="6"/>
<text class="ts" x="330" y="86" text-anchor="middle" dominant-baseline="middle">rt 5 位</text>
<rect class="b2" x="380" y="66" width="100" height="40" rx="6"/>
<text class="ts" x="430" y="86" text-anchor="middle" dominant-baseline="middle">rd 5 位</text>
<rect class="b3" x="480" y="66" width="220" height="40" rx="6"/>
<text class="ts" x="590" y="86" text-anchor="middle" dominant-baseline="middle">立即数 11 位</text>
<text class="ta" x="380" y="132" text-anchor="middle">64 种操作码、32 个寄存器，想加一样就得从别处拿</text>
<rect class="bg" x="40" y="148" width="680" height="100" rx="9"/>
<text class="th" x="380" y="168" text-anchor="middle">三种常见的取舍</text>
<text class="ts" x="380" y="192" text-anchor="middle">定长：译码简单、流水线好做，但编码空间紧张</text>
<text class="ts" x="380" y="214" text-anchor="middle">变长：编码紧凑、指令密度高，但译码要先确定长度</text>
<text class="ts" x="380" y="236" text-anchor="middle">折中：只允许少数几种长度，比如 2 字节与 4 字节两档</text>
</svg>
<figcaption>图 3：11 位立即数只能表示到 2047，再大就要两条指令</figcaption>
</figure>

上图那 11 位立即数带来一个很具体的后果：**想把常数 100000 装进寄存器，一条指令办不到**。编译器要生成两条——先装高位再装低位。所以在 RISC 汇编里经常看到成对出现的「取高位、或低位」指令。

变址寻址的位数也同理。数组下标超过立即数范围时，编译器要先把偏移算进一个寄存器，再用寄存器间接。**这些都不是性能问题，是编码空间不够带来的指令条数增加**，而指令条数直接影响取指带宽和指令 Cache 的命中率。

反过来看变长指令（x86）的价值也在这里：常用指令只占 2 到 3 字节，同一段程序的代码体积通常比 RISC 小两到三成，指令 Cache 能装下更多——**这是 CISC 至今仍有优势的少数几处之一**。
''')
)

write(
 'instruction/cisc-risc','进阶',['CISC','RISC','指令集','流水线'],
 'CISC 与 RISC 的设计哲学差异，以及为什么现代 x86 与 ARM 在微架构上互相借鉴。',
 'CISC 与 RISC',
 ['CISC 用复杂指令减少程序指令数，译码复杂；RISC 用简单指令与更多寄存器，便于流水线。',
  'RISC 通常定长指令、load/store 架构、少量寻址方式；CISC 指令长度可变、寻址方式丰富。',
  '现代实现已趋同：x86 内部译码成微操作，ARM 也加入复杂扩展。'],
 [
  ('## 一、对比表',
   '| 维度 | CISC | RISC |\n| --- | --- | --- |\n'
   '| 指令数 | 多而复杂 | 少而简单 |\n'
   '| 指令长度 | 可变 | 定长（常见 32 位） |\n'
   '| 访存 | 多数指令可访存 | 只有 load/store |\n'
   '| 寄存器 | 较少 | 较多 |\n'
   '| 硬件控制 | 微程序为主 | 硬布线为主 |\n'
   '| 代码密度 | 高 | 较低（但 Thumb 等改善） |\n\n'
   + FIG_MICRO_OP + '\n\n'
   '这张表描述的是**指令集层面**的差异。但现代 x86 在微架构上早就不是传统 CISC 了：'
   '取指之后先由译码器把一条复杂指令**拆成若干条微操作（μop）**，后端再用典型的 RISC 式流水线执行。\n\n'
   '所以今天说"x86 是 CISC、ARM 是 RISC"，指的是**对外暴露的指令集**；'
   '两者内部的执行引擎长得相当像。'),
  ('## 二、为什么 RISC 便于流水线',
   '定长指令让取指与译码阶段规整；load/store 让访存集中在特定阶段；大量寄存器减少访存冲突。\n\n'
   '这些特点降低了控制复杂度，为提高主频与深流水线创造条件。'),
  ('## 三、现代融合',
   'x86 把复杂指令译码为若干微操作（uops），后端按 RISC 风格执行；ARM 增加 SIMD、加密等复杂指令。\n\n'
   '> [!NOTE] 别把 ISA 与微架构混为一谈\n> x86 是 ISA，是否超标量、乱序执行是实现（微架构）问题。'),
  ('## 四、考点提示',
   '- 判断某种特征属于 CISC 还是 RISC；\n'
   '- 解释 RISC 为什么适合流水线；\n'
   '- 区分「指令条数少」与「程序执行快」。'),
 ],
 fig([(25,66,150,44,'CISC','复杂指令/变长','b1'),(195,66,150,44,'微操作译码','x86 做法','b2'),
      (365,66,150,44,'RISC 风格','简单/定长','b3'),(535,66,200,44,'现代实现','超标量/乱序','b5')],
     [(175,88,195,88,'l'),(345,88,365,88,'l'),(515,88,535,88,'l')],
     '图 1：现代 x86 把 CISC 指令翻译为 RISC 风格微操作',
     head='ISA 影响软件，微架构决定实现',foot='CISC 重功能 · RISC 重规整 · 现代趋向融合'),
 ('代码密度与性能',
  ['CISC 单条指令功能强，程序 smaller，但单条指令周期可能多。',
   'RISC 单条简单，但指令数多；靠流水线与主频取胜。',
   'Thumb/压缩指令集是 RISC 提升代码密度的做法。'],
 ('考试别走极端', '不要说「RISC 一定比 CISC 快」；性能取决于实现与程序特征。')),
 ['把 ISA 与微架构混为一谈', '认为指令少一定执行快', '忽略现代 x86 的微操作译码',
  '认为 RISC 不能访存（应为只有 load/store 访存）', '把定长指令当作 RISC 唯一特征'],
 [('CISC 与 RISC 的核心差异是什么？',
   'CISC 指令复杂、变长、寻址方式多；RISC 指令简单、定长、load/store 架构、寄存器多。'),
  ('为什么 RISC 便于流水线？',
   '定长指令便于取指译码，load/store 让访存阶段规整，大量寄存器减少访存冲突。'),
  ('现代 x86 如何结合两者？',
   '把 CISC 指令译码为 RISC 风格微操作，后端用超标量、乱序等 RISC 式技术实现。'),
  ('代码密度与指令数哪个更重要？',
   '取决于场景；CISC 代码密度高，RISC 靠流水线与主频提升吞吐，现代通过压缩指令集折中。')],
 example=('同一操作的对比', '''
C 语句 `a[i] = a[i] + 1`，其中 `a` 的基址在寄存器、`i` 在寄存器：

**RISC（如 RISC-V）要四条：**

```text
slli  t0, i, 2        # i × 4，算字节偏移
add   t0, a, t0       # 基址 + 偏移
lw    t1, 0(t0)       # 取
addi  t1, t1, 1       # 加
sw    t1, 0(t0)       # 存
```

五条指令，每条 4 字节，共 20 字节。

**CISC（如 x86）一条就够：**

```text
add  dword [rax + rbx*4], 1
```

一条指令，约 4 字节。

| | RISC | CISC |
| --- | --- | --- |
| 指令条数 | 5 | 1 |
| 代码字节数 | 20 | 4 |
| 实际执行的微操作 | 5 | **约 4**（内部仍要拆） |
| 译码复杂度 | 低 | 高 |

**最关键的是第三行**：x86 那一条指令在芯片内部会被拆成「取地址、读内存、加、写内存」几个微操作，执行的工作量和 RISC 差不多。

所以「CISC 一条顶五条所以更快」是错的——**省下来的是代码体积和取指带宽，不是执行时间**。
'''),
 advanced=('ISA 的生命周期', '''
今天的 x86 处理器，内部其实是一台 RISC 机器：

<figure class="fig">
<svg viewBox="0 0 760 246" class="dg" role="img" aria-label="图 3：复杂指令在处理器内部被拆成多个微操作">
<text class="th" x="380" y="28" text-anchor="middle">复杂指令在芯片内部仍被拆成简单操作</text>
<rect class="b1" x="30" y="66" width="190" height="46" rx="8"/>
<text class="ts" x="125" y="84" text-anchor="middle" dominant-baseline="middle">一条复杂指令</text>
<text class="ts" x="125" y="102" text-anchor="middle" dominant-baseline="middle">内存加法，一步完成</text>
<line class="l" x1="220" y1="89" x2="238" y2="89" marker-end="url(#arr)"/>
<rect class="b3" x="240" y="66" width="190" height="46" rx="8"/>
<text class="ts" x="335" y="84" text-anchor="middle" dominant-baseline="middle">译码器拆解</text>
<text class="ts" x="335" y="102" text-anchor="middle" dominant-baseline="middle">拆成三到四个微操作</text>
<line class="l" x1="430" y1="89" x2="448" y2="89" marker-end="url(#arr)"/>
<rect class="b2" x="450" y="66" width="280" height="46" rx="8"/>
<text class="ts" x="590" y="84" text-anchor="middle" dominant-baseline="middle">读内存、相加、写回</text>
<text class="ts" x="590" y="102" text-anchor="middle" dominant-baseline="middle">各自进流水线乱序执行</text>
<text class="ta" x="380" y="144" text-anchor="middle">所以「CISC 慢、RISC 快」在今天基本不成立</text>
<rect class="bg" x="40" y="160" width="680" height="78" rx="9"/>
<text class="th" x="380" y="180" text-anchor="middle">真正还在的差别只有两条</text>
<text class="ts" x="380" y="204" text-anchor="middle">译码复杂度：变长指令的译码器更大、更耗电</text>
<text class="ts" x="380" y="226" text-anchor="middle">指令密度：同一段程序，复杂指令集的代码体积更小</text>
</svg>
<figcaption>图 3：指令集是对外的接口，内部实现早就跟它分家了</figcaption>
</figure>

**指令集是一份接口契约，不是实现。** 这句话的实际后果有三条：

- **老指令永远不能删。** 为了兼容三十年前的二进制程序，x86 至今保留着实模式和一堆没人用的指令。它们不占执行资源，但占译码器的面积和验证成本。
- **新能力靠扩展加。** SIMD 从 MMX 到 SSE 到 AVX-512，每一代都是往同一个 ISA 上贴新指令。所以判断一颗 CPU 能不能跑某个程序，看的不是架构名，是支持哪些扩展。
- **同一个 ISA 可以有完全不同的实现。** 同样是 x86，服务器核做宽发射大缓存，低功耗核做窄发射顺序执行——性能差十倍，但跑同一份二进制。

这也是 RISC-V 设计时特别强调「基础指令集极小 + 模块化扩展」的原因：**它想避免的正是 x86 那种「只能加不能减」的积累**。
''')
)

write(
 'instruction/cycle','基础',['指令周期','机器周期','时钟周期','数据通路'],
 '取指—译码—执行—访存—写回的完整指令周期，以及单周期、多周期与流水线实现的区别。',
 '指令周期与数据通路',
 ['指令周期是取出并执行一条指令所需时间，通常由若干机器周期组成。',
  '机器周期以访存周期为基准，包含若干时钟周期。',
  '单周期处理器简单但时钟受最慢指令限制；多周期与流水线是主要优化方向。'],
 [
  ('## 一、周期层级',
   '```text\n指令周期 > 机器周期 > 时钟周期\n```\n\n'
   '一个指令周期包含：取指周期 → 间址周期（若需）→ 执行周期 → 中断周期（若有）。\n\n'
   + FIG_CYCLE_IMPL + '\n\n'
   '**同样是这五个阶段，三种实现对时钟的利用完全不同**：\n\n'
   '- **单周期**：所有指令共用一个长周期，时钟频率被最慢的那条指令卡死；\n'
   '- **多周期**：拆成多个短周期，时钟能提上去，但一条指令要占好几个周期；\n'
   '- **流水线**：五条指令同时在不同阶段，理想情况下每个周期出一个结果。\n\n'
   '要特别注意：**流水线并不缩短单条指令的执行时间**（它走完五个阶段的时间没变，甚至因为'
   '加了流水线寄存器而略有增加），它提高的是**吞吐**。'),
  ('## 二、五阶段通路',
   '1. **IF** 取指：PC → 指令存储器，PC+4；\n'
   '2. **ID** 译码/读寄存器：解析 opcode，读 Rs/Rt；\n'
   '3. **EX** 执行/地址计算：ALU 运算；\n'
   '4. **MEM** 访存：load/store 读写数据存储器；\n'
   '5. **WB** 写回：结果写回寄存器堆。'),
  ('## 三、三种实现',
   '| 实现 | 特点 | 问题 |\n| --- | --- | --- |\n'
   '| 单周期 | 每条指令一个长周期 | 时钟受最慢指令限制 |\n'
   '| 多周期 | 每条指令多个短周期 | 控制复杂，吞吐低 |\n'
   '| 流水线 | 多条指令重叠执行 | 需要处理冒险 |\n\n'
   '> [!TIP] 关键区别\n> 单周期优化的是「一条指令延迟」，流水线优化的是「单位时间完成多少条」。'),
  ('## 四、控制信号',
   '控制器根据 opcode 与时序产生控制信号：PC 是否更新、ALU 操作类型、寄存器写使能、存储器读写使能等。'),
 ],
 fig([(25,66,125,44,'IF','取指 PC+4','b1'),(175,66,125,44,'ID','译码读寄存器','b2'),
      (325,66,125,44,'EX','ALU 运算','b3'),(475,66,125,44,'MEM','访存','b5'),
      (625,66,110,44,'WB','写回寄存器','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：经典五级指令执行通路',
     head='指令周期由多个阶段串联',foot='时钟周期由最慢阶段决定（流水线中）'),
 ('PC 何时更新',
  ['IF 阶段通常就计算 PC+4，分支结果在 EX/MEM 阶段确认。',
   '分支预测错误时需要冲刷流水线并改 PC。',
   '中断通常在指令边界处理，不在阶段中间。'],
 ('数据通路与控制通路', '数据通路是数据流动路径，控制通路决定每个阶段做什么；两者配合完成指令。')),
 ['把机器周期与时钟周期混淆', '认为单周期时钟可以很短', '忽略间址周期',
  '把 IF 阶段 PC 更新放到 WB', '混淆数据通路与控制信号'],
 [('指令周期、机器周期与时钟周期的关系是什么？',
   '指令周期由若干机器周期组成，机器周期由若干时钟周期组成。'),
  ('经典五级流水线的阶段是什么？',
   'IF 取指、ID 译码/读寄存器、EX 执行、MEM 访存、WB 写回。'),
  ('单周期处理器的问题是什么？',
   '时钟周期必须由最慢指令决定，导致简单指令也浪费时间。'),
  ('流水线主要优化什么指标？',
   '吞吐率（单位时间完成的指令数），而不一定是单条指令延迟。')],
 example=('单周期时间估算', '''
各段延迟：取指 200 ps、译码 100 ps、执行 200 ps、访存 200 ps、写回 100 ps，总共 800 ps。

| 实现方式 | 时钟周期 | CPI | 一条指令耗时 |
| --- | --- | --- | --- |
| 单周期 | 800 ps（按最长指令定） | 1 | 800 ps |
| 多周期 | 200 ps（按最长一段定） | 平均 4.2 | 840 ps |
| 五段流水 | 200 ps + 锁存 50 ps = 250 ps | 1（理想） | **250 ps** |

三行各有各的问题：

**单周期最亏在「按最长指令定周期」。** `add` 只需要取指、译码、执行、写回共 600 ps，但也要等满 800 ps——因为时钟周期必须照顾到最慢的 `lw`。指令种类差异越大，浪费越多。

**多周期看起来更差（840 > 800）**，但它赢在两点：不同指令可以用不同周期数（`add` 走 4 个周期 800 ps，`lw` 走 5 个 1000 ps），以及硬件可以复用（一个加法器既算地址又算运算）。它真正的价值是**省面积**，不是省时间。

**流水线把一条指令的平均耗时压到 250 ps**，是单周期的 3.2 倍快。代价是锁存开销（每周期多 50 ps）和冒险处理。

注意最后一列：**流水线下单条指令的总延迟仍是 5 × 250 = 1250 ps，比单周期还长**。快的是吞吐，不是延迟——这一点前面讲流水线时算过，这里从另一个角度又出现了一次。
'''),
 advanced=('指令周期与中断', '''
中断不是随时响应的，它只在指令边界被检查：

<figure class="fig">
<svg viewBox="0 0 760 258" class="dg" role="img" aria-label="图 3：中断只在一条指令执行完毕的边界上被响应">
<text class="th" x="380" y="28" text-anchor="middle">中断只在指令边界被响应</text>
<rect class="b1" x="60" y="66" width="140" height="40" rx="8"/>
<text class="ts" x="130" y="86" text-anchor="middle" dominant-baseline="middle">取指</text>
<line class="l" x1="200" y1="86" x2="218" y2="86" marker-end="url(#arr)"/>
<rect class="b2" x="220" y="66" width="140" height="40" rx="8"/>
<text class="ts" x="290" y="86" text-anchor="middle" dominant-baseline="middle">译码</text>
<line class="l" x1="360" y1="86" x2="378" y2="86" marker-end="url(#arr)"/>
<rect class="b3" x="380" y="66" width="140" height="40" rx="8"/>
<text class="ts" x="450" y="86" text-anchor="middle" dominant-baseline="middle">执行</text>
<line class="l" x1="520" y1="86" x2="538" y2="86" marker-end="url(#arr)"/>
<rect class="b5" x="540" y="66" width="140" height="40" rx="8"/>
<text class="ts" x="610" y="86" text-anchor="middle" dominant-baseline="middle">写回</text>
<line class="la" x1="680" y1="106" x2="680" y2="132" marker-end="url(#arr-a)"/>
<rect class="b4" x="575" y="136" width="150" height="34" rx="8"/>
<text class="ts" x="650" y="153" text-anchor="middle" dominant-baseline="middle">此处才查中断</text>
<text class="ta" x="380" y="190" text-anchor="middle">所以一条指令执行到一半不会被打断，这是原子性的硬件基础</text>
<rect class="bg" x="40" y="204" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="222" text-anchor="middle" dominant-baseline="middle">代价是中断延迟的下界，等于最长的那条指令的执行时间</text>
<text class="ts" x="380" y="242" text-anchor="middle" dominant-baseline="middle">所以实时系统偏好指令都很短、执行时间可预测的架构</text>
</svg>
<figcaption>图 3：指令边界既是原子性的来源，也是中断延迟的下界</figcaption>
</figure>

这条规则带来两个具体结果：

**一、单条指令天然是原子的。** 不需要任何额外机制，硬件就保证了「要么整条做完，要么没开始」。多核下的原子性是另一回事（要靠锁总线或缓存一致性协议），但单核上这一条是免费的。

**二、超长指令会拖高中断延迟。** x86 的串操作指令（比如一次拷贝几千字节）如果不可打断，中断就要等几千个周期。所以这类指令被设计成**可重启**：中断时记下已完成的部分，返回后从断点继续——代价是指令语义变复杂，而这正是上一节说的「译码复杂度」的一部分来源。

流水线让这件事更微妙：**同一时刻有五条指令在不同阶段**，响应中断要让其中几条完成、几条作废，而且要保证作废的那几条没有产生任何可见副作用。这就是「精确异常」，也是乱序执行里重排序缓冲存在的主要理由之一。
''')
)

write(
 'cpu/structure','进阶',['CPU 结构','寄存器','数据通路','ALU','控制器'],
 'CPU 的运算器、控制器与寄存器组织，理解用户可见寄存器与控制状态寄存器的区别。',
 'CPU 结构与寄存器组织',
 ['CPU = 运算器 + 控制器 + 寄存器组 + 内部总线。',
  '寄存器分用户可见（通用寄存器、PC、PSW）与控制状态寄存器（IR、MAR、MDR）。',
  '数据通路决定数据怎么流动，控制器决定何时流动。'],
 [
  ('## 一、主要功能',
   '- **指令控制**：取指、译码、决定下一条指令；\n'
   '- **操作控制**：产生控制信号；\n'
   '- **时间控制**：时序与节拍；\n'
   '- **数据加工**：ALU 执行算术逻辑运算；\n'
   '- **中断处理**：异常与外部事件响应。\n\n'
   + FIG_FETCH_REGS + '\n\n'
   '取指是每条指令都要走的开头，正好能看清几个关键寄存器的分工：'
   '`PC` 给出地址 → `MAR` 把地址送上地址总线 → 主存读出内容 → `MDR` 接住数据 → 送进 `IR`。\n\n'
   '**`MAR` 和 `MDR` 是 CPU 与主存之间的唯一接口**，所有访存都要经过它们，'
   '这也是为什么它们的位宽分别决定了**可寻址空间**和**一次能取多少数据**。'),
  ('## 二、关键寄存器',
   '| 寄存器 | 作用 |\n| --- | --- |\n'
   '| PC | 下一条指令地址 |\n'
   '| IR | 当前指令 |\n'
   '| MAR | 主存地址 |\n'
   '| MDR | 主存数据缓冲 |\n'
   '| ACC | 累加器 |\n'
   '| PSW | 状态标志（Z/C/V/N） |\n\n'
   '> [!NOTE] 可见与不可见\n> 通用寄存器与 PC 对程序员可见；MAR/MDR/IR 属于微架构内部。'),
  ('## 三、ALU 与状态位',
   'ALU 完成加减与逻辑运算，并输出标志：零 Z、进位 C、溢出 V、符号 N。\n\n'
   '标志位供条件跳转使用，也用于多精度运算。'),
  ('## 四、单总线与多总线',
   '单总线结构简单但同一时刻只能传一路数据；多总线可并行传输不同数据，提高吞吐但硬件复杂。'),
 ],
 fig([(25,66,130,44,'PC/IR','取指控制','b1'),(180,66,130,44,'控制器','译码/时序','b2'),
      (335,66,130,44,'寄存器组','通用/状态','b3'),(490,66,120,44,'ALU','算术逻辑','b5'),
      (635,66,100,44,'内部总线','数据传送','b1')],
     [(155,88,180,88,'l'),(310,88,335,88,'l'),(465,88,490,88,'l'),(610,88,635,88,'l')],
     '图 1：CPU 主要组成，控制器与数据通路协同工作',
     head='CPU 不只做计算，还要控制时序',foot='PC/IR/MAR/MDR 各司其职 · PSW 记录状态'),
 ('状态位的用途',
  ['C 用于无符号溢出与多字长加法；',
   'V 用于有符号溢出；',
   'Z/N 用于条件分支；',
   '中断返回时要恢复 PSW。'],
 ('不要死记寄存器数量', '不同 ISA 寄存器数量不同，理解每类寄存器的职责更重要。')),
 ['把 MAR/MDR 当成程序员可见寄存器', '混淆 C 与 V 的含义',
  '认为 ALU 只做算术', '忽略控制器时序作用', '单总线当多总线分析并行'],
 [('CPU 的主要功能有哪些？',
   '指令控制、操作控制、时间控制、数据加工与中断处理。'),
  ('PC 与 IR 分别保存什么？',
   'PC 保存下一条指令地址；IR 保存当前正在执行的指令。'),
  ('PSW 中的 C 与 V 有何区别？',
   'C 表示无符号运算进位/借位，V 表示有符号运算溢出。'),
  ('MAR 与 MDR 的作用是什么？',
   'MAR 保存要访问的主存地址，MDR 暂存从主存读出或写入主存的数据。')],
 example=('一次加法中的寄存器', '''
执行 `add R1, R2, R3`（R1 ← R2 + R3），数据通路上各寄存器依次变化：

```text
周期 1  取指    MAR ← PC          ；向内存发地址
                MDR ← (MAR)       ；取回指令
                IR  ← MDR         ；放进指令寄存器
                PC  ← PC + 4      ；指向下一条
周期 2  译码    控制器解析 IR 的操作码与寄存器号
周期 3  执行    A ← R2，B ← R3    ；操作数送入 ALU 输入锁存器
                ALU 输出 ← A + B
周期 4  写回    R1 ← ALU 输出
                PSW 的 ZF / SF / CF / OF 按结果置位
```

几个容易混的点：

**`PC ← PC + 4` 发生在取指阶段，不是最后。** 这样执行阶段如果要改 PC（跳转），直接覆盖即可，不用两套逻辑。所以相对寻址里的 PC 是**已经加过 4 的值**，这是考试里很常见的一个陷阱。

**MAR 和 MDR 是 CPU 与内存之间唯一的两个接口。** 任何访存都要经过它们，这也是为什么多级 Cache 的命中与否对数据通路是透明的——从 CPU 看，它只是 MDR 什么时候拿到数据的区别。

**PSW 在写回阶段被更新。** 所以紧跟其后的条件跳转能用上它；但如果中间插了一条也会改标志位的指令，前面那条的标志就被覆盖了。这是手写汇编最常见的 bug 来源之一。
'''),
 advanced=('用户可见状态的切换', '''
上下文切换要搬的东西，比直觉上多：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：上下文切换中需要保存的状态与受影响但不保存的状态">
<text class="th" x="380" y="28" text-anchor="middle">切换一次上下文，要搬动哪些状态</text>
<rect class="bg" x="30" y="52" width="330" height="150" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">必须保存</text>
<text class="ts" x="195" y="104" text-anchor="middle">通用寄存器，16 到 32 个</text>
<text class="ts" x="195" y="128" text-anchor="middle">程序计数器 PC</text>
<text class="ts" x="195" y="152" text-anchor="middle">状态寄存器 PSW</text>
<text class="ta" x="195" y="180" text-anchor="middle">几百字节，几十个周期</text>
<rect class="bg" x="400" y="52" width="330" height="150" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">不保存，但会受影响</text>
<text class="ts" x="565" y="104" text-anchor="middle">Cache 里的数据</text>
<text class="ts" x="565" y="128" text-anchor="middle">TLB 里的页表项</text>
<text class="ts" x="565" y="152" text-anchor="middle">分支预测器的历史</text>
<text class="ta" x="565" y="180" text-anchor="middle">要重新预热，几千个周期</text>
<text class="ta" x="380" y="226" text-anchor="middle">真正贵的不是保存寄存器，是切换之后的那段「冷启动」</text>
<rect class="bg" x="40" y="240" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="257" text-anchor="middle" dominant-baseline="middle">所以频繁切换的代价，远高于「存几十个寄存器」给人的直觉</text>
</svg>
<figcaption>图 3：右边那一列不出现在任何教科书的「切换开销」公式里</figcaption>
</figure>

左边那列是**显式开销**，大约几十到一百个周期，教科书里算的就是它。右边那列是**隐式开销**：新进程开始运行时，Cache 里全是上一个进程的数据，TLB 里是上一个进程的映射，分支预测器学到的规律也不适用。把这些重新预热起来，通常要几千个周期。

两条由此而来的实际结论：

- **时间片不能太短。** 如果时间片只有一万个周期，而预热要两千个，那么 20% 的时间在做无用功。这是操作系统选择毫秒级时间片而不是微秒级的直接原因。
- **同一个进程的线程之间切换更便宜。** 它们共享地址空间，TLB 不用全刷（打了 ASID 标记的话连刷都不用），Cache 里的数据也可能还有用。这就是线程比进程「轻」的具体含义——**轻的不是创建，是切换**。
''')
)

write(
 'cpu/controller','进阶',['控制器','硬布线','微程序','时序'],
 '硬布线控制器与微程序控制器的设计思路、优缺点与适用场景，理解控制信号如何产生。',
 '控制器：硬布线与微程序',
 ['控制器根据指令操作码与时序信号产生控制信号，驱动数据通路完成指令。',
  '硬布线用组合逻辑直接生成，速度快、修改难；微程序用微指令序列解释执行，规整、易修改。',
  'RISC 常用硬布线，CISC 常用微程序；现代实现常混合使用。'],
 [
  ('## 一、控制器的输入与输出',
   '输入：指令操作码、时钟/节拍、状态标志、中断请求。\n\n'
   '输出：PC 写使能、寄存器读写选择、ALU 操作码、存储器读写、总线选择等。\n\n'
   + FIG_CONTROLLER + '\n\n'
   '两种实现的本质差别是**控制信号从哪来**：硬布线用组合逻辑**当场算出来**，'
   '微程序从微指令存储器里**查出来**。\n\n'
   '这决定了各自的取舍：硬布线快一拍，但指令集一改就得重新设计电路；'
   '微程序多一次微指令访存所以慢，但改指令只是改存储内容。'
   '所以 RISC（指令少而规整）多用硬布线，CISC（指令多而复杂）多用微程序。'),
  ('## 二、硬布线控制器',
   '用逻辑门/PLA 实现：`控制信号 = f(操作码, 节拍, 状态)`。\n\n'
   '优点：速度快；缺点：指令或时序改动要重新设计电路。适合指令少且规整的 RISC。'),
  ('## 三、微程序控制器',
   '每条机器指令对应一段微程序，由若干微指令组成；微指令给出一组控制信号与下一条微指令地址。\n\n'
   '```text\n取指微程序（公共）→ 按 opcode 转入对应微程序 → 执行完回到取指\n```\n\n'
   '优点：规整、易扩展、便于修改；缺点：多一次微指令访存，速度较慢。'),
  ('## 四、对比',
   '| 维度 | 硬布线 | 微程序 |\n| --- | --- | --- |\n'
   '| 速度 | 快 | 较慢 |\n'
   '| 灵活性 | 差 | 好 |\n'
   '| 适用 | RISC/简单指令 | CISC/复杂指令 |\n'
   '| 实现 | 组合逻辑 | 控制存储器 |'),
 ],
 fig([(25,66,130,44,'操作码 IR','指令类型','b1'),(180,66,130,44,'节拍/时序','当前阶段','b2'),
      (335,66,130,44,'控制器','硬布线/微程序','b3'),(490,66,120,44,'控制信号','读写/选择','b5'),
      (635,66,100,44,'数据通路','执行动作','b1')],
     [(155,88,180,88,'l'),(310,88,335,88,'l'),(465,88,490,88,'l'),(610,88,635,88,'l')],
     '图 1：控制器把指令与时序翻译成控制信号',
     head='控制信号不是数据，而是对数据通路的命令',
     foot='硬布线重速度 · 微程序重灵活'),
 ('微指令与机器指令',
  ['微指令是硬件内部概念，对程序员不可见。',
   '一条机器指令通常对应多条微指令。',
   '微程序放在控制存储器（ROM）中。'],
 ('考试怎么考', '常考两种控制器对比、微指令格式（水平型/垂直型）与取指微程序的公共性。')),
 ['把微指令当机器指令', '认为硬布线更容易修改', '忽略时序信号输入',
  '认为现代 CPU 只用一种控制器', '混淆控制存储器与主存'],
 [('控制器的输入与输出分别是什么？',
   '输入是操作码、节拍、状态标志与中断请求；输出是各类控制信号。'),
  ('硬布线控制器的优缺点是什么？',
   '速度快，但设计与修改困难，适合指令规整的 RISC。'),
  ('微程序控制器的优点是什么？',
   '规整、易扩展、易修改；一条机器指令由多条微指令解释执行。'),
  ('微指令对程序员可见吗？',
   '不可见。微指令属于硬件控制层，机器指令才是程序员接口。')],
 example=('微程序执行流程', '''
取指阶段的微程序大致是这样四条微指令：

```text
微地址  微操作                            下地址
 0      MAR ← PC, Read                    1
 1      MDR ← M, PC ← PC + 4              2
 2      IR ← MDR                          3
 3      根据 IR 操作码跳到对应的微程序入口   （多路分支）
```

算一下控制存储器要多大：

```text
指令集 100 条，平均每条 6 条微指令  →  约 600 条微指令
加上取指、中断等公共段            →  约 640 条
微指令宽度（水平型）              →  约 80 位
控制存储器 = 640 × 80 bit ≈ 6.4 KB
```

对照硬布线实现：同样的控制逻辑用组合电路做，面积更小、延迟更短（不用查表），但**改一条指令的行为要重新设计电路**。

| | 微程序 | 硬布线 |
| --- | --- | --- |
| 速度 | 慢（多一次查表） | 快 |
| 面积 | 控存占地方 | 小 |
| 可改性 | **改表就行** | 要重新流片 |
| 适合 | 指令复杂、种类多 | 指令简单、追求速度 |

第三行是微程序至今没有消失的原因：**x86 的微码可以在开机时由 BIOS 更新**，这让芯片出厂后仍能修复某些指令级的缺陷——近年几次著名的处理器漏洞，缓解措施就是通过微码更新下发的。
'''),
 advanced=('水平型与垂直型微指令', '''
同一组控制信号，两种编码方式，是典型的空间换时间：

<figure class="fig">
<svg viewBox="0 0 760 262" class="dg" role="img" aria-label="图 3：水平型与垂直型微指令的编码方式对比">
<text class="th" x="380" y="28" text-anchor="middle">同一组控制信号，两种编码方式</text>
<text class="ts" x="24" y="80" dominant-baseline="middle">水平型</text>
<rect class="b1" x="100" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="152" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="204" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="256" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="308" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="360" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="412" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="464" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="516" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="568" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="620" y="66" width="48" height="28" rx="4"/>
<rect class="b1" x="672" y="66" width="48" height="28" rx="4"/>
<text class="ts" x="380" y="110" text-anchor="middle">每一位直接对应一个控制信号，并行度高，但指令很宽</text>
<text class="ts" x="24" y="146" dominant-baseline="middle">垂直型</text>
<rect class="b2" x="100" y="132" width="180" height="28" rx="4"/>
<text class="ts" x="190" y="146" text-anchor="middle" dominant-baseline="middle">字段 1 编码</text>
<rect class="b2" x="290" y="132" width="180" height="28" rx="4"/>
<text class="ts" x="380" y="146" text-anchor="middle" dominant-baseline="middle">字段 2 编码</text>
<rect class="b2" x="480" y="132" width="180" height="28" rx="4"/>
<text class="ts" x="570" y="146" text-anchor="middle" dominant-baseline="middle">字段 3 编码</text>
<text class="ts" x="380" y="176" text-anchor="middle">字段编码过，要再译码一次，指令短但多一级延迟</text>
<text class="ta" x="380" y="206" text-anchor="middle">水平型省时间花面积，垂直型省面积花时间</text>
<rect class="bg" x="40" y="220" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="237" text-anchor="middle" dominant-baseline="middle">现代处理器两者都用：常用指令走硬布线，复杂指令走微程序</text>
</svg>
<figcaption>图 3：这是一道纯粹的编码题——用宽度换译码延迟</figcaption>
</figure>

具体的数量级：同一套 80 个控制信号，水平型微指令就是 80 位；垂直型把互斥的信号分组编码（比如 8 个互斥的 ALU 操作只用 3 位表示），整条压到 20 位左右，**控制存储器缩到四分之一**，但每次取出来要多一级译码器的延迟。

现实中的处理器很少二选一，而是**混合**：

- 简单指令（算术、逻辑、分支）走硬布线，一个周期出控制信号，不查表。
- 复杂指令（串操作、某些系统指令）走微程序，慢一点但省面积、可更新。
- 两者的分界线随着工艺进步在移动——晶体管越便宜，走硬布线的比例越高。

所以「微程序 vs 硬布线」在今天不是一道选择题，而是**一条分界线画在哪**的问题。
''')
)

print('coa cpu1 done')
