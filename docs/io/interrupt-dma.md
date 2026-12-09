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
</figure>

**中断和 DMA 的根本差别是 CPU 要介入几次。** 中断方式下每传一次数据都要打断 CPU、保存现场、执行服务程序、恢复现场——传 1 KB 就是上千次这样的来回。

DMA 则只在**开头**（设置源地址、目的地址、长度）和**结尾**（传完发中断）各介入一次，中间整块数据的搬运由 DMA 控制器独立完成。

> [!NOTE] DMA 快的不是传输，是省下的 CPU 时间
> 外设本身的速度并没有变。DMA 的价值在于让 CPU 在这段时间里能去干别的事，所以它适合**大块、连续**的数据；少量零散数据用中断反而更划算，不值得为它配置一次 DMA。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：中断与 DMA 都从外设请求开始，但数据搬运者不同">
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
<figcaption>图 1：中断与 DMA 都从外设请求开始，但数据搬运者不同</figcaption>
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

```text
1. CPU 向磁盘控制器发读命令，设置 DMA 目标地址与长度
2. 磁盘准备好数据 → 发 DMA 请求
3. DMA 控制器占用总线，把数据写入内存
4. 传输完成 → 发中断给 CPU
5. CPU 执行中断服务程序，标记缓冲区可用
```

## 深化：中断响应时机

- CPU 在一条指令执行完、下一条开始前响应中断。
- 关中断期间到来的请求会被锁存，开中断后处理。
- 现场保存不完整会导致返回后程序行为异常。

> [!TIP] DMA 也要中断
> DMA 传输完成通常仍发中断通知 CPU，所以两者常配合使用。

## 进阶：中断延迟与实时性

中断延迟 = 关中断最长时间 + 指令边界等待 + 向量跳转 + 保存现场。

硬实时系统要给出中断延迟上界，因此：

- 尽量缩短关中断区间；
- 关键中断设置最高优先级；
- 把耗时工作放到中断下半部（任务/线程）处理。

这与操作系统中的顶半部/底半部机制直接对应。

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
