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
 example=('EA 计算', '''```text
指令：LOAD R1, 100(R2)   （变址/基址）
R2 = 2000
EA = 100 + 2000 = 2100
若 M[2100] = 0x0042，则 R1 ← 0x0042
```'''),
 advanced=('寻址方式与编译器', '''高级语言里的数组、指针、全局变量在机器层面对应不同寻址：

- 局部变量 → 栈指针相对寻址；
- 数组元素 → 基址+变址；
- 全局变量 → 直接/PC 相对；
- 指针解引用 → 寄存器间接。

理解这层映射，能解释为什么某些写法生成的机器码更短更快。''')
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
 example=('同一操作的对比', '''```c
c = a + b;   // a,b 在内存
```

CISC：一条 `ADD c, a, b` 可能直接完成（访存+加法+写回）。
RISC：`LW R1,a; LW R2,b; ADD R3,R1,R2; SW R3,c`，四条指令但每条简单规整。'''),
 advanced=('ISA 的生命周期', '''ISA 比微架构稳定得多：x86 从 1978 年至今仍兼容，而微架构每几年就换代。

这也解释了：

- 软件生态绑定 ISA，迁移成本极高；
- 新 ISA（如 RISC-V）的价值在于开放与可扩展；
- 组成原理课程重点讲微机制，体系结构课程讨论 ISA 设计。''')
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
 example=('单周期时间估算', '''```text
各指令延迟：
R 型 200 ps，Load 350 ps，Store 300 ps，Branch 250 ps

单周期处理器的时钟周期 ≥ 350 ps（最慢指令）
若改成多周期，每阶段约 100 ps，时钟可提升到 10 GHz 级别
```'''),
 advanced=('指令周期与中断', '''中断响应发生在一条指令执行完成、下一条指令开始之前。CPU 在该点：

1. 关中断并保存断点（PC）；
2. 识别中断源并取得中断向量；
3. 转入中断服务程序；
4. 结束后恢复现场并返回。

所以中断不会在五级流水线的某个中间阶段随意插入，而是在指令边界生效。''')
)

write(
 'cpu/structure','进阶',['CPU结构','寄存器','数据通路','ALU','控制器'],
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
 example=('一次加法中的寄存器', '''```text
ADD R1, R2, R3
1. PC → MAR，访存取指 → MDR → IR，PC+1
2. IR 译码，选 R2/R3 → ALU
3. ALU 结果 → R1，同时更新 PSW
```'''),
 advanced=('用户可见状态的切换', '''中断或函数调用时，需要保存用户可见寄存器（上下文）。操作系统把上下文保存在进程控制块或栈中。

寄存器窗口（SPARC）与 Caller/Callee saved 约定（ARM/RISC-V）都是减少保存开销的设计。理解这一点能把组成原理与操作系统中的上下文切换联系起来。''')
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
 example=('微程序执行流程', '''```text
公共取指微程序：
  PC→MAR, Read → MDR→IR, PC+1
       ↓ 根据 IR 操作码
ADD 微程序：
  读寄存器 → ALU 加 → 写回 → 更新 PSW
       ↓
回到公共取指微程序
```'''),
 advanced=('水平型与垂直型微指令', '''水平型微指令一位对应一个控制信号，并行度高、微程序短，但字很长；垂直型类似机器指令编码，字短但需译码、并行度低。

现代设计常采用混合编码，在控制存储容量与执行速度之间折中。''')
)

print('coa cpu1 done')
