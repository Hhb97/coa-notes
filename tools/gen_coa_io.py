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
 'io/interface','基础',['I/O 接口','端口编址','程序查询','接口电路'],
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
 fig([(25,66,125,44,'CPU','地址/数据/控制','b1'),(175,66,125,44,'I/O 接口','译码/缓冲','b2'),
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
 example=('查询式输入流程', '''
轮询能不能用，取决于设备有多快。主频 1 GHz，一次轮询约 100 条指令：

**键盘**，每秒最多 10 个字符：

```text
为不丢字符，每秒轮询 100 次足够
CPU 开销 = 100 × 100 ÷ 1e9 = 0.001%
```

完全可以接受——键盘用轮询没有任何问题。

**磁盘**，50 MB/s，每次传 4 字节：

```text
需要的轮询频率 = 50e6 ÷ 4 = 1250 万次/秒
CPU 开销 = 1250万 × 100 = 12.5 亿条指令/秒
而 CPU 一秒只能执行约 10 亿条
```

**CPU 跑满也跟不上，一条业务指令都执行不了。**

这就是三种 I/O 方式的分界线：

| 设备速率 | 可用方式 | 理由 |
| --- | --- | --- |
| 每秒几十次 | 轮询即可 | 开销可忽略，实现最简单 |
| 每秒几千到几万次 | 中断 | 轮询开销开始明显，但中断还扛得住 |
| 每秒百万次以上 | **必须 DMA** | 连中断都扛不住，要让设备自己搬 |

注意这里的判据是**事件频率**，不是「设备快不快」。一块 SSD 如果每次传 1 MB，每秒只有 50 次传输完成事件，用中断完全够；真正要命的是「数据量大 + 每次传得少」的组合。
'''),
 advanced=('接口中的握手', '''
轮询、中断、DMA 对 CPU 的占用差多少，一张图就清楚：

<figure class="fig">
<svg viewBox="0 0 760 266" class="dg" role="img" aria-label="图 3：三种 I/O 控制方式读取同样数据时的 CPU 占用对比">
<text class="th" x="380" y="28" text-anchor="middle">读同样一块数据，CPU 被占掉多少</text>
<text class="ts" x="24" y="76" dominant-baseline="middle">程序查询</text>
<rect class="b4" x="180" y="62" width="500" height="28" rx="5"/>
<text class="ts" x="430" y="76" text-anchor="middle" dominant-baseline="middle">CPU 全程被占，100%</text>
<text class="ts" x="24" y="112" dominant-baseline="middle">中断驱动</text>
<rect class="b3" x="180" y="98" width="100" height="28" rx="5"/>
<text class="ts" x="292" y="112" dominant-baseline="middle">约 20%，每传一小块中断一次</text>
<text class="ts" x="24" y="148" dominant-baseline="middle">DMA</text>
<rect class="b2" x="180" y="134" width="8" height="28" rx="3"/>
<text class="ts" x="200" y="148" dominant-baseline="middle">不到 0.1%，全程只在结束时中断一次</text>
<text class="ta" x="380" y="186" text-anchor="middle">三者的差别不在速度，在「谁来搬这些字节」</text>
<rect class="bg" x="40" y="200" width="680" height="56" rx="9"/>
<text class="ts" x="380" y="218" text-anchor="middle" dominant-baseline="middle">查询和中断都是 CPU 搬，区别只在等的时候干不干别的</text>
<text class="ts" x="380" y="240" text-anchor="middle" dominant-baseline="middle">DMA 是控制器自己搬，CPU 只负责下命令和收通知</text>
</svg>
<figcaption>图 3：前两种在搬数据，第三种在发号施令</figcaption>
</figure>

握手信号本身很简单，三根线就够：

```text
Ready     设备告诉 CPU：我准备好了
Strobe    CPU 告诉设备：数据已放上总线
Ack       设备告诉 CPU：我收到了
```

关键在于**谁等谁**：

- **无条件传送**：不握手，CPU 假定设备总是就绪。只适用于时序完全确定的场合（比如固定延迟的简单外设），一旦设备偶尔慢一点就会丢数据。
- **查询式**：CPU 反复读状态寄存器等 Ready。简单可靠，代价是上面算的那笔。
- **中断式**：设备就绪时主动拉中断线。CPU 不用等，但每次事件都有固定的进出开销。

**DMA 的本质是把这套握手从「CPU 与设备之间」挪到了「DMA 控制器与设备之间」。** CPU 退出循环，只在传输开始和结束时各参与一次——这也是为什么 DMA 要先拿总线控制权（见总线仲裁那一页），因为它现在是一个主设备了。
''')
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
 example=('一次磁盘读', '''
从磁盘读 4 KB 到内存，三种方式下 CPU 实际被占用多久（假设中断进出一次 1 μs）：

```text
程序查询
  全程盯着，磁盘 5 ms 的机械延迟里 CPU 什么也干不了
  CPU 占用 = 5000 μs

中断驱动，每传 4 字节中断一次
  中断次数 = 4096 ÷ 4 = 1024 次
  CPU 占用 = 1024 × 1 μs = 1024 μs

DMA
  传输全程由 DMA 控制器完成，只在结束时中断一次
  CPU 占用 = 1 μs
```

**从 5000 到 1，差了三个数量级。**

但要注意第二行那个假设：「每传 4 字节中断一次」对应的是没有缓冲的简单接口。现实中的接口几乎都带 FIFO 缓冲（比如 16 字节深），攒满了再中断：

```text
带 16 字节 FIFO：中断次数 = 4096 ÷ 16 = 256 次 → 256 μs
带 512 字节缓冲：中断次数 = 8 次            →   8 μs
```

**加缓冲是比换 DMA 更便宜的一步优化**——它不改变控制方式，只是把中断频率降下来。所以实际系统里常见的顺序是：先加 FIFO，不够再上 DMA。

这也解释了网卡上的「中断合并」（interrupt coalescing）：攒够若干个包或等够若干微秒再中断一次。高速网卡上这个参数直接决定了 CPU 开销和延迟的平衡点。
'''),
 advanced=('中断延迟与实时性', '''
「中断很快」是个模糊的说法。拆开看，从设备拉中断线到 ISR 第一条指令，中间有四段：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：中断响应延迟由四段构成，最长一段往往是关中断临界区">
<text class="th" x="380" y="28" text-anchor="middle">中断延迟不是一个数，是四段之和</text>
<text class="ts" x="24" y="76" dominant-baseline="middle">① 等指令结束</text>
<rect class="b1" x="190" y="62" width="60" height="28" rx="5"/>
<text class="ts" x="262" y="76" dominant-baseline="middle">几个到几十个周期，看最长指令</text>
<text class="ts" x="24" y="112" dominant-baseline="middle">② 等关中断解除</text>
<rect class="b4" x="190" y="98" width="330" height="28" rx="5"/>
<text class="ts" x="532" y="112" dominant-baseline="middle">最不可控的一段</text>
<text class="ts" x="24" y="148" dominant-baseline="middle">③ 保存现场</text>
<rect class="b2" x="190" y="134" width="90" height="28" rx="5"/>
<text class="ts" x="292" y="148" dominant-baseline="middle">压栈若干寄存器，几十个周期</text>
<text class="ts" x="24" y="184" dominant-baseline="middle">④ 查向量跳转</text>
<rect class="b3" x="190" y="170" width="45" height="28" rx="5"/>
<text class="ts" x="247" y="184" dominant-baseline="middle">查表一次，很快</text>
<text class="ta" x="380" y="220" text-anchor="middle">最长的是第二段，而它由你自己的代码决定</text>
<rect class="bg" x="40" y="234" width="680" height="28" rx="9"/>
<text class="ts" x="380" y="248" text-anchor="middle" dominant-baseline="middle">所以实时系统的硬指标是「临界区最长多少周期」</text>
</svg>
<figcaption>图 3：硬件那三段都是常数，只有关中断那一段是你写出来的</figcaption>
</figure>

第二段之所以最要命，是因为它**不在硬件手册里**：芯片厂商标称的「中断延迟 12 个周期」指的是第①③④段，而第②段取决于你的驱动里最长的那个关中断临界区。一段 500 个周期的关中断代码，就能让实际延迟变成标称值的四十倍。

实时系统的三条应对：

- **临界区要短，而且要能被量化。** 不是「尽量短」，是「最长不超过 N 个周期」，并且有工具去测。
- **中断分两层。** 上半部只做最紧急的事（读走数据、清中断标志）然后立刻返回；耗时的处理放到下半部，在开中断的环境里慢慢做。
- **区分中断延迟和调度延迟。** 中断进了 ISR 只是第一步，如果真正的处理在某个任务里，还要等调度器切过去——**这一段往往比中断延迟本身大得多**，而它常常被漏算。
''')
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
 example=('计算访问时间', '''
一块 7200 转的机械盘，平均寻道 9 ms，传输率 100 MB/s，读 4 KB：

```text
平均旋转延迟 = 半圈时间 = 60 ÷ 7200 ÷ 2 = 4.17 ms
传输时间     = 4 KB ÷ 100 MB/s         = 0.04 ms
平均访问时间 = 9 + 4.17 + 0.04         = 13.21 ms
```

**真正在传数据的只有 0.04 ms，占 0.3%。** 另外 99.7% 全是机械部件在动。

把它和固态盘放一起：

| | 机械盘 | 固态盘 |
| --- | --- | --- |
| 读 4 KB | 13.2 ms | 约 0.1 ms |
| 其中「定位」 | 13.17 ms（寻道 + 旋转） | 几乎为 0 |
| 随机 4 KB IOPS | 约 75 | 几十万 |
| 顺序读 1 MB | 约 23 ms | 约 0.3 ms |

注意最后两行的差距不一样大：**随机差几千倍，顺序只差几十倍**。因为顺序读时机械盘只需要一次定位，后面都是连续传输，摊薄之后机械劣势小得多。

由此得到机械盘时代所有优化的共同思路：**把随机变成顺序**。数据库的预写日志、文件系统的延迟写合并、磁盘调度的电梯算法，做的全是同一件事——减少寻道次数，而不是加快单次传输。

到了固态盘，这条前提消失了，所以很多老优化在 SSD 上收益很小甚至为负（比如为了顺序化而额外做的数据搬移）。
'''),
 advanced=('NVMe 队列', '''
固态盘把定位时间消掉之后，瓶颈换了地方——变成了「命令怎么递进去」：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：AHCI 与 NVMe 在队列数量和深度上的差距">
<text class="th" x="380" y="28" text-anchor="middle">瓶颈从盘片转到了命令通道</text>
<rect class="bg" x="30" y="52" width="330" height="140" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">AHCI，为机械盘设计</text>
<text class="ts" x="195" y="102" text-anchor="middle">1 条队列</text>
<text class="ts" x="195" y="126" text-anchor="middle">每条队列 32 个命令</text>
<text class="ts" x="195" y="150" text-anchor="middle">多核共用一条，要加锁</text>
<text class="ta" x="195" y="176" text-anchor="middle">机械盘时代够用</text>
<rect class="bg" x="400" y="52" width="330" height="140" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">NVMe，为固态盘设计</text>
<text class="ts" x="565" y="102" text-anchor="middle">最多 65535 条队列</text>
<text class="ts" x="565" y="126" text-anchor="middle">每条深度最多 65536</text>
<text class="ts" x="565" y="150" text-anchor="middle">每个核一条，不用抢锁</text>
<text class="ta" x="565" y="176" text-anchor="middle">才喂得饱固态盘</text>
<text class="ta" x="380" y="216" text-anchor="middle">机械盘一次只能服务一个请求，排再多队也没用</text>
<rect class="bg" x="40" y="230" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="247" text-anchor="middle" dominant-baseline="middle">固态盘内部有几十个通道可以并行，队列不够就浪费了</text>
</svg>
<figcaption>图 3：接口协议是跟着存储介质的并行度走的</figcaption>
</figure>

**为什么机械盘时代 32 个命令就够？** 因为盘只有一个磁头，同一时刻只能服务一个请求。排 32 个队的作用仅仅是让磁盘调度算法有得选（电梯算法要有队列才能排序），再深也没有意义。

**固态盘不一样**：内部有几十个闪存通道，可以真正并行执行几十个请求。队列深度不够，这些通道就空着——所以 NVMe 的队列设计不是「参数堆料」，是在匹配介质本身的并行度。

「每个核一条队列」这一条同样关键。AHCI 时代单队列要加锁，核越多锁争用越严重；NVMe 让每个 CPU 核有自己的提交队列和完成队列，**从根上去掉了这把锁**。在几十核的服务器上，这一项带来的提升往往比带宽本身更明显。

这也是一条通用的规律：**当某一层的延迟降下来之后，瓶颈一定会跳到相邻的层**。磁盘快了，接口协议就成了瓶颈；接口快了，文件系统和内核路径又成了瓶颈——这正是后来出现各种内核旁路方案的背景。
''')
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
 example=('综合题示例', '''
一道把多章串起来的题，按顺序拆：

> 某机主频 2 GHz，某程序 1 亿条指令，基础 CPI 1.2。Cache 命中率 95%，命中 1 ns，缺失惩罚 100 ns，平均每条指令访存 1.3 次。求程序执行时间。

**第一步，算访存带来的额外 CPI：**

```text
每次访存的平均惩罚 = 缺失率 × 缺失惩罚 = 0.05 × 100 ns = 5 ns
时钟周期 = 1 ÷ 2 GHz = 0.5 ns
换算成周期 = 5 ÷ 0.5 = 10 个周期
每条指令访存 1.3 次 → 额外 CPI = 1.3 × 10 = 13
```

**第二步，算实际 CPI：**

```text
实际 CPI = 1.2 + 13 = 14.2
```

**第三步，算时间：**

```text
CPU 时间 = 1e8 × 14.2 × 0.5 ns = 0.71 秒
```

**这道题的价值在那个 14.2。** 基础 CPI 是 1.2，加上访存之后变成 14.2——**访存贡献了 92% 的时间**。

把命中率从 95% 提到 99%：

```text
额外 CPI = 1.3 × (0.01 × 100 ÷ 0.5) = 2.6
实际 CPI = 1.2 + 2.6 = 3.8
时间     = 1e8 × 3.8 × 0.5 ns = 0.19 秒     快了 3.7 倍
```

命中率提 4 个百分点，程序快 3.7 倍。而如果去优化基础 CPI（比如从 1.2 降到 1.0），总时间只从 0.71 降到 0.70——**几乎没有变化**。

**这就是这类综合题真正要考的东西：时间花在哪，优化就该往哪去。**
'''),
 advanced=('从公式回到机制', '''
每个公式都该能从机制推出来，推不出来就说明只是背下来了：

<figure class="fig">
<svg viewBox="0 0 760 264" class="dg" role="img" aria-label="图 3：常用公式与它们背后机制的对应关系">
<text class="th" x="380" y="28" text-anchor="middle">公式是机制的记账方式</text>
<rect class="b1" x="40" y="62" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="80" text-anchor="middle" dominant-baseline="middle">命中时间 + 缺失率 × 惩罚</text>
<text class="ta" x="310" y="85">命中走快路，缺失走慢路</text>
<rect class="b2" x="40" y="108" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="126" text-anchor="middle" dominant-baseline="middle">流水周期数 = k + n - 1</text>
<text class="ta" x="310" y="131">先填满 k 段，之后每周期出一条</text>
<rect class="b3" x="40" y="154" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="172" text-anchor="middle" dominant-baseline="middle">Amdahl 加速比</text>
<text class="ta" x="310" y="177">总时间 = 不可改的 + 可改的除以倍数</text>
<rect class="b5" x="40" y="200" width="250" height="36" rx="8"/>
<text class="ts" x="165" y="218" text-anchor="middle" dominant-baseline="middle">磁盘访问 = 寻道 + 旋转 + 传输</text>
<text class="ta" x="310" y="223">磁头移动、盘片转到、读出数据</text>
<text class="ta" x="380" y="256" text-anchor="middle">能从右边推出左边，题目怎么变形都不怕</text>
</svg>
<figcaption>图 3：右边那一列是左边的来源，不是对它的解释</figcaption>
</figure>

检验自己是不是真懂，有个很简单的办法：**把公式里的某一项改掉，看能不能解释结果会怎么变**。

```text
如果 Cache 换成两级，公式变成什么？
  → 命中时间 + L1 缺失率 × (L2 命中时间 + L2 缺失率 × 主存惩罚)
    因为 L1 没命中时走的是「L2 这条路」，而不是直接到主存

如果流水线中间停了 s 个周期，公式变成什么？
  → k + n - 1 + s
    因为停顿只是在中间插了 s 个空周期，不影响填充和流出的结构

如果磁盘用的是固态盘，公式变成什么？
  → 控制器开销 + 传输，寻道和旋转两项消失
```

三道都能答上来，说明公式确实是从机制里长出来的。答不上来的那一个，回去把对应的那一节重看——**比把公式再抄十遍有用得多**。
''')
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
 example=('快速判断练习', '''
看到描述就说出是哪个概念，每题五秒：

| 题目 | 答案 | 判断依据 |
| --- | --- | --- |
| 程序从磁盘读 1 MB 到内存，用什么方式 | DMA 搬运，完成后中断通知 | 数据量大、事件少 |
| 有符号 127 + 1 结果异常，看哪个标志 | OF，而 CF 此时为 0 | 有符号看 OF |
| 无符号 255 + 1 结果变 0，看哪个标志 | CF，而 OF 为 0 | 无符号看 CF |
| 缓存的是「地址映射」还是「数据」 | 地址映射是 TLB，数据是 Cache | 看缓存的内容 |
| 由硬件自动管理，程序员看不见 | Cache | 虚存要 OS 参与 |
| 一条指令执行一半能不能被中断 | 不能，中断在指令边界检查 | 原子性的来源 |
| 加大 Cache 能不能减少强制失效 | 不能，只有预取和加大块能 | 第一次访问躲不掉 |
| 提高相联度能不能减少容量失效 | 不能，只对冲突失效有效 | 三类失效各有解法 |

**做错的那几题要记下来，但记的不是答案，是「判断依据」那一列。** 答案会随题目变形，依据不会。

比如第 2、3 题，下次题目可能换成「8 位有符号 -128 - 1」，但依据还是同一条：**先问这些位被当成有符号还是无符号看，再决定看哪个标志**。

第 7、8 题是同一类：**失效类型和解法是一一对应的**，背下这张对应关系，所有「某某手段能不能解决某某问题」的题都能秒答。
'''),
 advanced=('建立概念地图', '''
把全书的易混点挂到一张四层的图上，复习时从任意一点出发都能走通：

<figure class="fig">
<svg viewBox="0 0 760 272" class="dg" role="img" aria-label="图 3：四层概念地图以及层间的对应关系">
<text class="th" x="380" y="28" text-anchor="middle">四层概念地图，层内对比、层间串联</text>
<rect class="b1" x="40" y="56" width="680" height="44" rx="9"/>
<text class="ts" x="380" y="72" text-anchor="middle" dominant-baseline="middle">运算层</text>
<text class="ts" x="380" y="90" text-anchor="middle" dominant-baseline="middle">补码与原码、CF 与 OF、定点与浮点</text>
<rect class="b2" x="40" y="106" width="680" height="44" rx="9"/>
<text class="ts" x="380" y="122" text-anchor="middle" dominant-baseline="middle">存储层</text>
<text class="ts" x="380" y="140" text-anchor="middle" dominant-baseline="middle">Cache 与虚存、TLB 与 Cache、三类失效</text>
<rect class="b3" x="40" y="156" width="680" height="44" rx="9"/>
<text class="ts" x="380" y="172" text-anchor="middle" dominant-baseline="middle">执行层</text>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">单周期与流水、三类冒险、CPI 与 MIPS</text>
<rect class="b5" x="40" y="206" width="680" height="44" rx="9"/>
<text class="ts" x="380" y="222" text-anchor="middle" dominant-baseline="middle">系统层</text>
<text class="ts" x="380" y="240" text-anchor="middle" dominant-baseline="middle">查询与中断与 DMA、仲裁策略、接口握手</text>
</svg>
<figcaption>图 3：每一层内部是「对比关系」，层与层之间是「支撑关系」</figcaption>
</figure>

地图的用法是**从任意一点出发，向上和向下各走一步**：

```text
从「Cache 三类失效」出发
  向下：失效要去主存取，而主存的行缓冲命中率又决定了取多快
  向上：失效会让流水线停顿，表现为 CPI 上升
  横向：三类失效各对应一种解法，不能混用
```

```text
从「CF 与 OF」出发
  向下：它们在 ALU 里是两个独立的进位判断电路
  向上：条件跳转指令读的就是它们，所以指令顺序会影响判断
  横向：无符号看 CF，有符号看 OF，同一次加法两个都有值
```

**三个方向都能说出一句话，这个概念就算真掌握了。** 只能横向对比（「CF 和 OF 的区别是……」）说明还停在背诵阶段——考试里一旦把概念放进具体情境，就答不上来。

复习时间紧的话，优先走**纵向**：从一条指令的执行过程串下来，能把四层全部带过一遍，比按章节复习效率高得多。
''')
)

print('coa io done')
