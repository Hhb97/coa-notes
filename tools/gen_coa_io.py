#!/usr/bin/env python3
"""组成原理：I/O 3 篇 + 复习 2 篇。"""
from pagegen import write, fig

# 页内第二张图：手写 SVG（pagegen.fig 只支持单行方块流程图）。
# 注意 <figure> 内部不能有空行，check.py 会校验。
FIG_IO_ADDRESSING = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：统一编址与独立编址的地址空间划分差异">
<text class="th" x="380" y="34" text-anchor="middle">统一编址 vs 独立编址</text>
<text class="ts" x="40" y="76" dominant-baseline="middle">统一编址</text>
<rect class="b2" x="150" y="58" width="400" height="36" rx="7"/>
<text class="ts" x="350" y="76" text-anchor="middle" dominant-baseline="middle">内存地址空间</text>
<rect class="b4" x="550" y="58" width="160" height="36" rx="7"/>
<text class="ts" x="630" y="76" text-anchor="middle" dominant-baseline="middle">I/O 端口占一块</text>
<text class="ts" x="380" y="110" text-anchor="middle">用普通访存指令即可，但吃掉内存地址空间</text>
<text class="ts" x="40" y="148" dominant-baseline="middle">独立编址</text>
<rect class="b2" x="150" y="130" width="340" height="36" rx="7"/>
<text class="ts" x="320" y="148" text-anchor="middle" dominant-baseline="middle">内存地址空间（完整）</text>
<rect class="b4" x="530" y="130" width="180" height="36" rx="7"/>
<text class="ts" x="620" y="148" text-anchor="middle" dominant-baseline="middle">独立 I/O 空间</text>
<text class="ts" x="380" y="182" text-anchor="middle">地址空间不冲突，但需要专门的 IN/OUT 指令</text>
<rect class="bg" x="40" y="194" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="209" text-anchor="middle" dominant-baseline="middle">地址空间够用就统一编址，紧张就独立编址</text>
</svg>
<figcaption>图 2：两种编址的取舍，是在"指令简单"和"地址空间"之间选</figcaption>
</figure>'''

FIG_INT_VS_DMA = '''<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：中断方式每传一次都要 CPU 介入，DMA 只在首尾介入">
<text class="th" x="380" y="34" text-anchor="middle">中断 vs DMA：CPU 要介入几次</text>
<text class="ts" x="40" y="78" dominant-baseline="middle">中断方式</text>
<rect class="b4" x="150" y="60" width="110" height="36" rx="7"/>
<text class="tm" x="205" y="78" text-anchor="middle" dominant-baseline="middle">CPU 介入</text>
<rect class="b2" x="270" y="60" width="110" height="36" rx="7"/>
<text class="tm" x="325" y="78" text-anchor="middle" dominant-baseline="middle">传 1 次</text>
<rect class="b4" x="390" y="60" width="110" height="36" rx="7"/>
<text class="tm" x="445" y="78" text-anchor="middle" dominant-baseline="middle">CPU 介入</text>
<rect class="b2" x="510" y="60" width="110" height="36" rx="7"/>
<text class="tm" x="565" y="78" text-anchor="middle" dominant-baseline="middle">传 1 次</text>
<text class="ts" x="640" y="78" dominant-baseline="middle">每次都要</text>
<text class="ts" x="40" y="148" dominant-baseline="middle">DMA 方式</text>
<rect class="b4" x="150" y="130" width="110" height="36" rx="7"/>
<text class="tm" x="205" y="148" text-anchor="middle" dominant-baseline="middle">CPU 设置</text>
<rect class="b2" x="270" y="130" width="350" height="36" rx="7"/>
<text class="tm" x="445" y="148" text-anchor="middle" dominant-baseline="middle">DMA 控制器自己传一大块</text>
<rect class="b4" x="630" y="130" width="100" height="36" rx="7"/>
<text class="tm" x="680" y="148" text-anchor="middle" dominant-baseline="middle">CPU 收中断</text>
<text class="ta" x="380" y="196" text-anchor="middle">DMA 只在开头和结尾各介入一次，中间完全不管</text>
<rect class="bg" x="40" y="210" width="680" height="32" rx="9"/>
<text class="ts" x="380" y="226" text-anchor="middle" dominant-baseline="middle">所以中断适合少量数据，DMA 适合大块数据——差别在 CPU 开销，不在速度</text>
</svg>
<figcaption>图 2：DMA 省的是 CPU 时间，不是传输时间</figcaption>
</figure>'''

FIG_DISK_TIME = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：磁盘访问时间由寻道、旋转延迟与传输三段组成">
<text class="th" x="380" y="34" text-anchor="middle">磁盘访问时间：三段，量级完全不同</text>
<text class="ts" x="40" y="76" dominant-baseline="middle">寻道</text>
<rect class="b4" x="160" y="60" width="280" height="32" rx="7"/>
<text class="tm" x="300" y="76" text-anchor="middle" dominant-baseline="middle">约 5~10 ms</text>
<text class="ts" x="460" y="76" dominant-baseline="middle">机械臂移动，最慢</text>
<text class="ts" x="40" y="116" dominant-baseline="middle">旋转延迟</text>
<rect class="b3" x="160" y="100" width="180" height="32" rx="7"/>
<text class="tm" x="250" y="116" text-anchor="middle" dominant-baseline="middle">约 4.17 ms</text>
<text class="ts" x="360" y="116" dominant-baseline="middle">7200 RPM 转半圈</text>
<text class="ts" x="40" y="156" dominant-baseline="middle">传输</text>
<rect class="b2" x="160" y="140" width="60" height="32" rx="7"/>
<text class="tm" x="190" y="156" text-anchor="middle" dominant-baseline="middle">&lt;1 ms</text>
<text class="ts" x="240" y="156" dominant-baseline="middle">真正读数据的时间</text>
<rect class="bg" x="40" y="176" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="194" text-anchor="middle" dominant-baseline="middle">优化磁盘性能 = 减少寻道，这就是调度算法和顺序读写的意义</text>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">SSD 没有寻道和旋转，所以随机读写比 HDD 快几个数量级</text>
</svg>
<figcaption>图 2：真正读数据的时间反而最短，大头全在"把磁头挪过去"</figcaption>
</figure>'''

FIG_UNIT_TRAPS = '''<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 2：计算题里三个最常见的单位陷阱">
<text class="th" x="380" y="34" text-anchor="middle">三个最常丢分的单位陷阱</text>
<rect class="b4" x="40" y="58" width="230" height="36" rx="7"/>
<text class="ts" x="155" y="76" text-anchor="middle" dominant-baseline="middle">bit vs Byte</text>
<text class="ta" x="290" y="76" dominant-baseline="middle">带宽常以 bit/s 给，算容量要 ÷ 8</text>
<rect class="b4" x="40" y="102" width="230" height="36" rx="7"/>
<text class="ts" x="155" y="120" text-anchor="middle" dominant-baseline="middle">MT/s vs MHz</text>
<text class="ta" x="290" y="120" dominant-baseline="middle">DDR 一个周期传两次</text>
<rect class="b4" x="40" y="146" width="230" height="36" rx="7"/>
<text class="ts" x="155" y="164" text-anchor="middle" dominant-baseline="middle">平均旋转延迟</text>
<text class="ta" x="290" y="164" dominant-baseline="middle">是转半圈，不是一圈</text>
<rect class="bg" x="40" y="190" width="680" height="30" rx="9"/>
<text class="ts" x="380" y="205" text-anchor="middle" dominant-baseline="middle">这三处几乎每次计算题都会考，动笔前先把单位统一</text>
</svg>
<figcaption>图 2：公式背得再熟，单位错了结果也是错的</figcaption>
</figure>'''

FIG_CONFUSION_MAP = '''<figure class="fig">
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
</figure>'''

write(
 'io/interface','基础',['I/O接口','端口编址','程序查询','接口电路'],
 'I/O 接口的作用、统一编址与独立编址，以及程序查询方式的工作流程。',
 'I/O 接口与编址方式',
 ['I/O 接口是 CPU 与外设之间的桥梁，负责速度匹配、信号转换与地址译码。',
  '统一编址把 I/O 端口当内存地址；独立编址用专门的 I/O 指令。',
  '程序查询最简单但 CPU 要不断轮询，效率低。'],
 [
  ('## 一、接口功能',
   '- 地址译码与设备选择；\n'
   '- 数据缓冲与格式转换；\n'
   '- 状态寄存与命令解释；\n'
   '- 速度匹配（缓冲、中断、DMA）。'),
  ('## 二、两种编址',
   '| 方式 | 特点 |\n| --- | --- |\n'
   '| 统一编址 | I/O 端口占用内存地址空间，访存指令即可操作 |\n'
   '| 独立编址 | I/O 地址空间独立，需要 IN/OUT 指令 |\n\n'
   '统一编址指令简单但占用地址空间；独立编址译码简单但指令集增加。\n\n'
   + FIG_IO_ADDRESSING + '\n\n'
   '取舍很直接：**统一编址**下 I/O 端口就是一段特殊的内存地址，用普通访存指令就能操作，'
   '指令集不用增加；代价是这段地址被占掉，在地址空间紧张的系统上是实实在在的损失。\n\n'
   '**独立编址**把 I/O 单列一个空间，内存地址一分不少，但需要专门的 `IN` / `OUT` 指令，'
   '而且 CPU 要多一根信号线区分这次访问的是内存还是 I/O。'),
  ('## 三、程序查询方式',
   'CPU 读状态端口 → 判断设备是否就绪 → 未就绪继续查询 → 就绪则传数据。\n\n'
   '优点：实现简单；缺点：CPU 空转，无法处理其他任务。'),
  ('## 四、接口与端口',
   '一个接口电路可能包含多个端口：数据端口、状态端口、控制端口。\n\n'
   '> [!NOTE] 端口 ≠ 接口\n> 端口是接口中可被 CPU 访问的寄存器地址；接口是完整的功能电路。'),
 ],
 fig([(25,66,125,44,'CPU','地址/数据/控制','b1'),(175,66,125,44,'I/O接口','译码/缓冲','b2'),
      (325,66,125,44,'状态端口','就绪/忙','b3'),(475,66,125,44,'数据端口','读写数据','b5'),
      (625,66,110,44,'外设','键盘/磁盘','b1')],
     [(150,88,175,88,'l'),(310,88,325,88,'l'),(460,88,475,88,'l'),(610,88,625,88,'l')],
     '图 1：CPU 通过接口中的端口与外设交互',
     head='接口是桥梁，端口是访问点',foot='统一编址用访存指令 · 独立编址用 IN/OUT'),
 ('查询方式的适用面',
  ['简单嵌入式系统或设备初始化阶段仍常用查询。',
   '多任务系统中应使用中断或 DMA 避免 CPU 空转。',
   '查询间隔设置不当会造成响应延迟或错过事件。'],
 ('状态位要清零', '某些状态寄存器读后自动清零，重复读取会得到不同结果。')),
 ['把端口当整个接口', '查询方式不设超时退出', '统一编址与独立编址混淆',
  '忽略电平/时序转换', '让 CPU 长期轮询高速设备'],
 [('I/O 接口的主要功能是什么？',
   '地址译码、数据缓冲、信号转换、状态保存与速度匹配。'),
  ('统一编址与独立编址的区别是什么？',
   '统一编址把端口映射进内存地址空间，用访存指令；独立编址有单独 I/O 空间，用 IN/OUT 指令。'),
  ('程序查询方式的缺点是什么？',
   'CPU 需要不断轮询状态，造成空转，无法有效处理其他任务。'),
  ('端口与接口的关系是什么？',
   '接口是完整电路，端口是接口中可被 CPU 读写的寄存器地址。')],
 example=('查询式输入流程', '''```c
while (!(inb(STATUS_PORT) & READY));   // 等就绪
byte = inb(DATA_PORT);                 // 读数据
outb(CMD_PORT, ACK);                   // 应答设备
```

实际系统应加入超时退出，避免设备故障导致死循环。'''),
 advanced=('接口中的握手', '''外设与 CPU 速度差异大，握手信号用于协调：

- STROBE：主机通知设备数据有效；
- ACK：设备确认已接收；
- BUSY：设备正在处理。

这些信号本质上是硬件层的「状态机」，与软件层的同步原语思想一致。''')
)

write(
 'io/interrupt-dma','进阶',['中断','DMA','中断向量','周期窃取'],
 '中断响应流程与 DMA 传输机制，对比两者在 CPU 参与程度、响应速度与数据量方面的差异。',
 '中断与 DMA',
 ['中断让外设主动通知 CPU，避免轮询；DMA 让外设直接与内存交换数据，绕过 CPU。',
  '中断适合少量、随机事件；DMA 适合大块连续数据。',
  '中断响应要保护现场，DMA 传输要占用总线周期。'],
 [
  ('## 一、中断响应流程',
   '1. 外设发中断请求；\n'
   '2. CPU 在指令边界采样并判优；\n'
   '3. 若允许中断，关中断、保存 PC/PSW；\n'
   '4. 取中断向量，转入服务程序；\n'
   '5. 保护现场 → 处理 → 恢复现场 → 开中断 → 返回。\n\n'
   + FIG_INT_VS_DMA + '\n\n'
   '**中断和 DMA 的根本差别是 CPU 要介入几次。** 中断方式下每传一次数据都要打断 CPU、'
   '保存现场、执行服务程序、恢复现场——传 1 KB 就是上千次这样的来回。\n\n'
   'DMA 则只在**开头**（设置源地址、目的地址、长度）和**结尾**（传完发中断）各介入一次，'
   '中间整块数据的搬运由 DMA 控制器独立完成。\n\n'
   '> [!NOTE] DMA 快的不是传输，是省下的 CPU 时间\n'
   '> 外设本身的速度并没有变。DMA 的价值在于让 CPU 在这段时间里能去干别的事，'
   '所以它适合**大块、连续**的数据；少量零散数据用中断反而更划算，不值得为它配置一次 DMA。'),
  ('## 二、中断向量与优先级',
   '中断向量表存放服务程序入口地址。优先级可由硬件排队或软件屏蔽字决定。\n\n'
   '> [!TIP] 中断嵌套\n> 高优先级中断可打断低优先级服务程序，但要多保存一层现场。'),
  ('## 三、DMA 过程',
   'CPU 设置 DMA 控制器（源/目的地址、长度、方向）→ 外设就绪后请求 DMA → DMA 控制器接管总线 → 传输完成发中断通知 CPU。\n\n'
   'DMA 传输方式：\n\n'
   '- 停止 CPU 访问内存；\n'
   '- 周期窃取（cycle stealing）：穿插占用总线周期；\n'
   '- 交替访问：适合 CPU 与 DMA 分时。'),
  ('## 四、对比',
   '| 维度 | 中断 | DMA |\n| --- | --- | --- |\n'
   '| CPU 参与 | 每事件执行服务程序 | 仅初始化与结束 |\n'
   '| 数据搬运 | CPU 执行 | DMA 控制器 |\n'
   '| 适用 | 少量随机事件 | 大块数据 |\n'
   '| 开销 | 上下文切换 | 总线占用 |'),
 ],
 fig([(25,66,125,44,'外设请求','IRQ / DRQ','b1'),(175,66,125,44,'CPU/DMA','响应或接管','b2'),
      (325,66,125,44,'保存现场','PC/PSW/寄存器','b3'),(475,66,125,44,'数据传输','服务程序/DMA','b5'),
      (625,66,110,44,'返回','恢复现场','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：中断与 DMA 都从外设请求开始，但数据搬运者不同',
     head='中断通知事件，DMA 搬运数据',foot='中断在指令边界响应 · DMA 需总线控制权'),
 ('中断响应时机',
  ['CPU 在一条指令执行完、下一条开始前响应中断。',
   '关中断期间到来的请求会被锁存，开中断后处理。',
   '现场保存不完整会导致返回后程序行为异常。'],
 ('DMA 也要中断', 'DMA 传输完成通常仍发中断通知 CPU，所以两者常配合使用。')),
 ['认为 DMA 完全不需要 CPU', '中断在指令中间随意插入', '忘记保存 PSW',
  'DMA 不检查总线占用', '把中断向量表当数据结构缓存'],
 [('中断响应发生在什么时候？',
   '在一条指令执行完成、下一条指令开始之前。'),
  ('DMA 与中断的主要区别是什么？',
   '中断由 CPU 执行服务程序处理事件；DMA 由控制器直接搬运数据，CPU 只参与初始化和结束处理。'),
  ('什么是周期窃取？',
   'DMA 控制器在 CPU 不使用总线的周期插入自己的传输，减少 CPU 阻塞。'),
  ('为什么 DMA 传输完成还要发中断？',
   '需要通知 CPU 传输结束，以便处理结果、释放缓冲区或启动下一步操作。')],
 example=('一次磁盘读', '''```text
1. CPU 向磁盘控制器发读命令，设置 DMA 目标地址与长度
2. 磁盘准备好数据 → 发 DMA 请求
3. DMA 控制器占用总线，把数据写入内存
4. 传输完成 → 发中断给 CPU
5. CPU 执行中断服务程序，标记缓冲区可用
```'''),
 advanced=('中断延迟与实时性', '''中断延迟 = 关中断最长时间 + 指令边界等待 + 向量跳转 + 保存现场。

硬实时系统要给出中断延迟上界，因此：

- 尽量缩短关中断区间；
- 关键中断设置最高优先级；
- 把耗时工作放到中断下半部（任务/线程）处理。

这与操作系统中的顶半部/底半部机制直接对应。''')
)

write(
 'io/disk','基础',['磁盘','寻道时间','旋转延迟','RAID','固态硬盘'],
 '磁盘访问时间组成、调度思想、SSD 与 HDD 差异，以及 RAID 的基本级别。',
 '存储外设与磁盘',
 ['机械磁盘访问时间 = 寻道时间 + 旋转延迟 + 传输时间。',
  'SSD 没有机械部件，随机访问快，但有写入放大与寿命问题。',
  'RAID 用多块磁盘换取容量、性能或可靠性。'],
 [
  ('## 一、磁盘访问时间',
   '```text\nT访问 = T寻道 + T旋转 + T传输\n```\n\n'
   '平均旋转延迟约为磁盘转半圈的时间。转速 7200 RPM：\n'
   '一圈 60/7200 ≈ 8.33 ms，平均旋转延迟 ≈ 4.17 ms。\n\n'
   + FIG_DISK_TIME + '\n\n'
   '**三段的量级完全不同**：寻道 5~10 ms、旋转 4.17 ms、传输不到 1 ms。'
   '也就是说真正读数据的时间最短，绝大部分开销花在「把磁头挪到正确位置」上。\n\n'
   '这解释了两件事：为什么**磁盘调度算法**（减少寻道）值得专门设计；'
   '以及为什么**顺序读写远快于随机读写**——顺序访问大概率落在同一磁道，寻道次数趋近于零。\n\n'
   '> [!TIP] SSD 为什么能快几个数量级\n'
   '> 它没有机械结构，寻道和旋转这两段直接消失，剩下的只有电子访问延迟。'
   '所以 SSD 的随机读写性能和顺序读写差距远小于 HDD。'),
  ('## 二、调度算法',
   '| 算法 | 特点 |\n| --- | --- |\n'
   '| FCFS | 公平但寻道长 |\n'
   '| SSTF | 就近服务，可能饥饿 |\n'
   '| SCAN（电梯） | 双向扫描，较均衡 |\n'
   '| C-SCAN | 单向循环，等待更均匀 |'),
  ('## 三、SSD 特点',
   '- 无寻道与旋转，随机访问快；\n'
   '- 以页为单位读写、以块为单位擦除；\n'
   '- 写入放大与磨损均衡影响寿命；\n'
   '- 接口多为 NVMe/PCIe，队列深度大。'),
  ('## 四、RAID 基础',
   '| 级别 | 特点 |\n| --- | --- |\n'
   '| RAID 0 | 条带化，性能高，无冗余 |\n'
   '| RAID 1 | 镜像，可靠性高，容量减半 |\n'
   '| RAID 5 | 分布式校验，允许坏一块 |\n'
   '| RAID 6 | 双校验，允许坏两块 |\n'
   '| RAID 10 | 镜像+条带，兼顾性能与可靠 |'),
 ],
 fig([(25,66,125,44,'寻道','磁头移动','b1'),(175,66,125,44,'旋转','等待扇区','b2'),
      (325,66,125,44,'传输','读/写数据','b3'),(475,66,125,44,'调度','减少寻道','b5'),
      (625,66,110,44,'RAID','并行/冗余','b1')],
     [(150,88,175,88,'l'),(300,88,325,88,'l'),(450,88,475,88,'l'),(600,88,625,88,'l')],
     '图 1：磁盘访问时间分解与优化方向',
     head='机械盘慢在寻道与旋转',foot='SSD 改变了瓶颈，但带来写入放大'),
 ('SSD 不等于没有优化问题',
  ['顺序写仍比随机写快。',
   '对齐到页边界能减少写放大。',
   'TRIM 帮助 SSD 提前回收无效页。'],
 ('RAID 不是备份', 'RAID 提高可用性，但不能替代备份；误删除和勒索加密仍会丢失数据。')),
 ['把平均旋转延迟算成整圈时间', '认为 SSD 完全随机无差别', '把 RAID 当备份',
  '忽略写入放大', 'SSTF 不顾饥饿问题'],
 [('机械磁盘访问时间由哪几部分组成？',
   '寻道时间、旋转延迟与传输时间。'),
  ('7200 RPM 磁盘平均旋转延迟约多少？',
   '约 4.17 ms（转半圈时间）。'),
  ('SSD 为什么有写入放大？',
   '以页写、以块擦；修改少量数据可能要搬移并重写整块。'),
  ('RAID 5 的特点是什么？',
   '条带化加分布式校验，允许坏一块盘，容量利用率为 (N-1)/N。')],
 example=('计算访问时间', '''```text
7200 RPM 磁盘，平均寻道 9 ms，传输 0.1 ms
平均旋转 = (60/7200)/2 ≈ 4.17 ms
T访问 ≈ 9 + 4.17 + 0.1 ≈ 13.27 ms

SSD 随机读约 0.1 ms，差距主要来自机械部件。
```'''),
 advanced=('NVMe 队列', '''NVMe 针对 SSD 重新设计：

- 深队列（可达 64K 条命令）；
- 多队列与 CPU 核心亲和性绑定；
- 精简协议栈，减少锁与中断开销。

这解释了为什么 SSD 在深度并发下吞吐远高于 SATA/AHCI 接口。''')
)

write(
 'review/calculation','进阶',['计算题','公式','复习','组成原理'],
 '组成原理高频计算题公式汇总：补码、Cache、主存带宽、流水线与磁盘访问时间。',
 '组成原理计算题汇总',
 ['计算题得分靠三件事：选对公式、统一单位、写清步骤。',
  '本页把高频公式集中起来，并标出最容易错的地方。',
  '复习时先默写公式，再用典型数据验算。'],
 [
  ('## 一、数据表示',
   '```text\nn 位补码范围：[-2^(n-1), 2^(n-1)-1]\n海明码：2^r ≥ k + r + 1\n浮点真值：(-1)^S × 1.M × 2^(E-bias)\n```'),
  ('## 二、存储系统',
   '```text\nCache 平均时间 = 命中时间 + 缺失率 × 缺失惩罚\n存储平均时间 = H×T快 + (1-H)×T慢\n主存带宽 = 位宽 × 频率 × 每周期传输次数\n磁盘访问 = 寻道 + 旋转 + 传输\n```'),
  ('## 三、CPU 与流水线',
   '```text\nMIPS = 主频 / (CPI × 10^6)\nCPU时间 = 指令数 × CPI / 主频\n流水周期数 = k + n - 1\n加速比 = n×k / (k+n-1)\nAmdahl = 1 / [(1-Fe) + Fe/Se]\n```'),
  ('## 四、易错单位',
   '| 场景 | 易错点 |\n| --- | --- |\n'
   '| 主存带宽 | bit 与 Byte 换算（÷8） |\n'
   '| DDR | MT/s 与 MHz 的区别 |\n'
   '| 磁盘 | 平均旋转延迟是半圈，不是一圈 |\n'
   '| 浮点 | bias 与阶码偏移 |\n'
   '| 流水线 | 是否计入填充/排空 |\n\n'
   + FIG_UNIT_TRAPS + '\n\n'
   '前三个最常丢分：**带宽通常以 bit/s 给出**，换算成容量要除以 8；'
   '**DDR 一个时钟周期传两次数据**，所以 DDR4-3200 的实际时钟是 1600 MHz；'
   '**平均旋转延迟是转半圈**，不是一圈。\n\n'
   '公式本身都不难，丢分几乎全在单位上——动笔之前先把题目给的所有量换成统一单位，'
   '比算完再回头检查省事得多。'),
 ],
 fig([(25,66,130,44,'数据表示','补码/浮点','b1'),(185,66,130,44,'存储','Cache/带宽','b2'),
      (345,66,130,44,'CPU','CPI/流水线','b3'),(505,66,110,44,'I/O','中断/DMA','b5'),
      (640,66,95,44,'检查','单位/步骤','b1')],
     [(155,88,185,88,'l'),(315,88,345,88,'l'),(475,88,505,88,'l'),(615,88,640,88,'l')],
     '图 1：计算题的五个板块',
     head='公式是工具，单位才是门槛',foot='写步骤 · 标单位 · 最后检查数量级'),
 ('考场策略',
  ['先写公式再代数，便于检查。',
   '把 bit/Byte、ns/μs 在草稿上标注。',
   '结果数量级明显不合理时，先回头查单位。'],
 ('复习方法', '把常错的 3 道题整理成错题卡，考前只看卡。')),
 ['只背公式不写单位', '把平均旋转当整圈', 'DDR 频率当有效数据率',
  '流水线忽略填充周期', '混淆 CPI 与 MIPS'],
 [('8 位补码范围是多少？',
   '-128 到 +127。'),
  ('Cache 平均访问时间公式是什么？',
   '命中时间 + 缺失率 × 缺失惩罚。'),
  ('5 段流水线处理 100 条指令的理想周期数是多少？',
   '5 + 100 - 1 = 104 个周期。'),
  ('主存带宽计算要注意什么？',
   '位宽是 bit，带宽常用 Byte/s，需除以 8；DDR 还要考虑双倍数据率。')],
 example=('综合题示例', '''```text
某机主频 2 GHz，程序 1e8 条指令，CPI=1.2，Cache 命中率 95%，
命中 1 ns，缺失惩罚 100 ns。

CPU 时间（不含 Cache 缺失）= 1e8 × 1.2 / 2e9 = 0.06 s
平均访存 = 1 + 0.05×100 = 6 ns
```'''),
 advanced=('从公式回到机制', '''每个公式都应能从流程推出来：

- Cache 平均时间来自「命中走快路径、缺失走慢路径」；
- 流水周期数来自「第一条填满 k 段，之后每周期完成一条」；
- Amdahl 来自「总时间 = 不可改进部分 + 可改进部分/加速比」。

能推导就不怕题目变形。''')
)

write(
 'review/confusion','基础',['易混概念','对比','复习'],
 '组成原理常见易混概念对比：CF/OF、原码/补码、Cache/虚存、中断/DMA、CISC/RISC 等。',
 '易混概念对比',
 ['易混点通常不是定义不会，而是场景变了就分不清。',
  '复习时用「判断标准 + 典型例子」两层记忆，比单背定义牢靠。',
  '本页把最容易丢分的几组概念集中对比。'],
 [
  ('## 一、运算类',
   '| 对比 | 判断标准 |\n| --- | --- |\n'
   '| CF vs OF | 无符号看进位，有符号看溢出 |\n'
   '| 原码 vs 补码 | 补码加减统一，原码便于人读 |\n'
   '| 算术右移 vs 逻辑右移 | 前者补符号位，后者补 0 |'),
  ('## 二、存储类',
   '| 对比 | 判断标准 |\n| --- | --- |\n'
   '| Cache vs 虚存 | Cache 缓解 CPU-主存速度差；虚存提供大地址空间与保护 |\n'
   '| TLB vs Cache | TLB 缓存地址映射；Cache 缓存数据 |\n'
   '| SRAM vs DRAM | SRAM 快无需刷新；DRAM 密度高需刷新 |\n\n'
   + FIG_CONFUSION_MAP + '\n\n'
   '**记这些对比有个更省力的办法：不要背"有什么区别"，而是问"它解决什么问题"。**\n\n'
   'Cache 和虚拟存储表面上都在做「映射」，所以容易混；但一个是为了**速度**'
   '（缓解 CPU 与主存的速度差），一个是为了**空间和保护**（给每个进程一个大而独立的地址空间）。'
   '目的不同，设计自然就不同。\n\n'
   'TLB 同理——它是**虚存那条链路上的 Cache**，缓存的是地址映射而不是数据，'
   '和数据 Cache 处在完全不同的位置上。'),
  ('## 三、CPU 与 I/O',
   '| 对比 | 判断标准 |\n| --- | --- |\n'
   '| 指令周期 vs 机器周期 vs 时钟周期 | 包含关系：指令 > 机器 > 时钟 |\n'
   '| 中断 vs DMA | 中断处理事件，DMA 搬运数据 |\n'
   '| CISC vs RISC | 指令复杂度与规整程度，不是性能高低 |\n'
   '| 吞吐率 vs 延迟 | 单位时间完成量 vs 单次耗时 |'),
  ('## 四、复习提示',
   '- 每组概念写一句「什么时候用哪个」；\n'
   '- 结合一道题验证判断标准；\n'
   '- 考前只看这张表，不再通读教材。'),
 ],
 fig([(25,66,130,44,'运算','CF/OF 补码','b1'),(185,66,130,44,'存储','Cache/TLB','b2'),
      (345,66,130,44,'CPU','周期/流水','b3'),(505,66,110,44,'I/O','中断/DMA','b5'),
      (640,66,95,44,'复习','判断标准','b1')],
     [(155,88,185,88,'l'),(315,88,345,88,'l'),(475,88,505,88,'l'),(615,88,640,88,'l')],
     '图 1：易混概念的五个板块',
     head='对比记忆比孤立记忆更有效',foot='每组都要有判断标准和例子'),
 ('别只记定义',
  ['能说出区别还不够，要能在题目情境中选择。',
   '把错题对应的易混组标出来，复习优先级更高。'],
 ('主动回忆', '合上书自问「TLB 和 Cache 有什么区别」，能说清才算掌握。')),
 ['把 CF 当 OF', '认为 Cache 与虚存是同一层机制', '把中断和 DMA 二选一理解',
  '认为 RISC 一定比 CISC 快', '忽略吞吐与延迟的区别'],
 [('CF 与 OF 的区别是什么？',
   'CF 用于无符号运算进位/借位；OF 用于有符号运算溢出。'),
  ('Cache 与虚拟存储的区别是什么？',
   'Cache 缓解 CPU 与主存速度差，由硬件管理；虚存提供大地址空间与保护，由 OS 与硬件共同管理。'),
  ('TLB 与 Cache 分别缓存什么？',
   'TLB 缓存页表项（地址映射），Cache 缓存数据或指令。'),
  ('中断与 DMA 如何选择？',
   '少量随机事件用中断；大块连续数据用 DMA，通常两者配合。')],
 example=('快速判断练习', '''```text
题目：程序从磁盘读 1 MB 数据到内存，用哪种方式？
答：DMA 负责搬运，传输完成后中断通知 CPU。

题目：有符号 127+1 结果异常，看哪个标志？
答：OF（同时 CF 可能为 0）。
```'''),
 advanced=('建立概念地图', '''把易混点放进一张「层次图」：

- 运算层：编码 → 溢出 → 移位；
- 存储层：层次 → 映射 → 转换；
- 执行层：指令 → 周期 → 流水线；
- 系统层：总线 → 中断 → DMA。

复习时从任一点出发，能说出它与上下层的关系，说明真正理解了。''')
)

print('coa io done')
