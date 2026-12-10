---
level: 进阶
tags: [中断, DMA, 中断向量, 周期窃取]
summary: 中断响应流程与 DMA 传输机制，对比两者在 CPU 参与程度、响应速度与数据量方面的差异。
---

# 中断与 DMA

> [!ABSTRACT] 一句话版本
> - 中断让外设主动通知 CPU，避免轮询；DMA 让外设直接与内存交换数据，绕过 CPU。
> - 中断适合少量、随机事件；DMA 适合大块连续数据。
> - 中断响应要保护现场，DMA 传输要占用总线周期。

## 一、中断响应流程

1. 外设发中断请求；
2. CPU 在指令边界采样并判优；
3. 若允许中断，关中断、保存 PC/PSW；
4. 取中断向量，转入服务程序；
5. 保护现场 → 处理 → 恢复现场 → 开中断 → 返回。

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 1：中断方式每传一次都要 CPU 介入，DMA 只在首尾介入">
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
<figcaption>图 1：DMA 省的是 CPU 时间，不是传输时间</figcaption>
</figure>

**中断和 DMA 的根本差别是 CPU 要介入几次。** 中断方式下每传一次数据都要打断 CPU、保存现场、执行服务程序、恢复现场——传 1 KB 就是上千次这样的来回。

DMA 则只在**开头**（设置源地址、目的地址、长度）和**结尾**（传完发中断）各介入一次，中间整块数据的搬运由 DMA 控制器独立完成。

> [!NOTE] DMA 快的不是传输，是省下的 CPU 时间
> 外设本身的速度并没有变。DMA 的价值在于让 CPU 在这段时间里能去干别的事，所以它适合**大块、连续**的数据；少量零散数据用中断反而更划算，不值得为它配置一次 DMA。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：中断与 DMA 都从外设请求开始，但数据搬运者不同">
<text class="ts" x="380" y="24" text-anchor="middle">中断通知事件，DMA 搬运数据</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">外设请求</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">IRQ / DRQ</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">CPU/DMA</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">响应或接管</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">保存现场</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">PC/PSW/寄存器</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">数据传输</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">服务程序/DMA</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">返回</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">恢复现场</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">中断在指令边界响应 · DMA 需总线控制权</text>
</svg>
<figcaption>图 2：中断与 DMA 都从外设请求开始，但数据搬运者不同</figcaption>
</figure>

## 二、中断向量与优先级

中断向量表存放服务程序入口地址。优先级可由硬件排队或软件屏蔽字决定。

> [!TIP] 中断嵌套
> 高优先级中断可打断低优先级服务程序，但要多保存一层现场。

## 三、DMA 过程

CPU 设置 DMA 控制器（源/目的地址、长度、方向）→ 外设就绪后请求 DMA → DMA 控制器接管总线 → 传输完成发中断通知 CPU。

DMA 传输方式：

- 停止 CPU 访问内存；
- 周期窃取（cycle stealing）：穿插占用总线周期；
- 交替访问：适合 CPU 与 DMA 分时。

## 四、对比

| 维度 | 中断 | DMA |
| --- | --- | --- |
| CPU 参与 | 每事件执行服务程序 | 仅初始化与结束 |
| 数据搬运 | CPU 执行 | DMA 控制器 |
| 适用 | 少量随机事件 | 大块数据 |
| 开销 | 上下文切换 | 总线占用 |

## 例子：一次磁盘读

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

## 深化：中断响应时机

- CPU 在一条指令执行完、下一条开始前响应中断。
- 关中断期间到来的请求会被锁存，开中断后处理。
- 现场保存不完整会导致返回后程序行为异常。

> [!TIP] DMA 也要中断
> DMA 传输完成通常仍发中断通知 CPU，所以两者常配合使用。

## 进阶：中断延迟与实时性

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

## 常见坑

1. 认为 DMA 完全不需要 CPU
2. 中断在指令中间随意插入
3. 忘记保存 PSW
4. DMA 不检查总线占用
5. 把中断向量表当数据结构缓存

## 自测题

> [!QUESTION] 中断响应发生在什么时候？
> 在一条指令执行完成、下一条指令开始之前。

> [!QUESTION] DMA 与中断的主要区别是什么？
> 中断由 CPU 执行服务程序处理事件；DMA 由控制器直接搬运数据，CPU 只参与初始化和结束处理。

> [!QUESTION] 什么是周期窃取？
> DMA 控制器在 CPU 不使用总线的周期插入自己的传输，减少 CPU 阻塞。

> [!QUESTION] 为什么 DMA 传输完成还要发中断？
> 需要通知 CPU 传输结束，以便处理结果、释放缓冲区或启动下一步操作。
