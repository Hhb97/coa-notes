---
level: 基础
tags: [I/O 接口, 端口编址, 程序查询, 接口电路]
summary: I/O 接口的作用、统一编址与独立编址，以及程序查询方式的工作流程。
---

# I/O 接口与编址方式

> [!ABSTRACT] 一句话版本
> - I/O 接口是 CPU 与外设之间的桥梁，负责速度匹配、信号转换与地址译码。
> - 统一编址把 I/O 端口当内存地址；独立编址用专门的 I/O 指令。
> - 程序查询最简单但 CPU 要不断轮询，效率低。

## 一、接口功能

- 地址译码与设备选择；
- 数据缓冲与格式转换；
- 状态寄存与命令解释；
- 速度匹配（缓冲、中断、DMA）。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：CPU 通过接口中的端口与外设交互">
<text class="ts" x="380" y="24" text-anchor="middle">接口是桥梁，端口是访问点</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="310" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="460" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="610" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">CPU</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">地址/数据/控制</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">I/O 接口</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">译码/缓冲</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">状态端口</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">就绪/忙</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">数据端口</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">读写数据</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">外设</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">键盘/磁盘</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">统一编址用访存指令 · 独立编址用 IN/OUT</text>
</svg>
<figcaption>图 1：CPU 通过接口中的端口与外设交互</figcaption>
</figure>

## 二、两种编址

| 方式 | 特点 |
| --- | --- |
| 统一编址 | I/O 端口占用内存地址空间，访存指令即可操作 |
| 独立编址 | I/O 地址空间独立，需要 IN/OUT 指令 |

统一编址指令简单但占用地址空间；独立编址译码简单但指令集增加。

<figure class="fig">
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
</figure>

取舍很直接：**统一编址**下 I/O 端口就是一段特殊的内存地址，用普通访存指令就能操作，指令集不用增加；代价是这段地址被占掉，在地址空间紧张的系统上是实实在在的损失。

**独立编址**把 I/O 单列一个空间，内存地址一分不少，但需要专门的 `IN` / `OUT` 指令，而且 CPU 要多一根信号线区分这次访问的是内存还是 I/O。

## 三、程序查询方式

CPU 读状态端口 → 判断设备是否就绪 → 未就绪继续查询 → 就绪则传数据。

优点：实现简单；缺点：CPU 空转，无法处理其他任务。

## 四、接口与端口

一个接口电路可能包含多个端口：数据端口、状态端口、控制端口。

> [!NOTE] 端口 ≠ 接口
> 端口是接口中可被 CPU 访问的寄存器地址；接口是完整的功能电路。

## 例子：查询式输入流程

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

## 深化：查询方式的适用面

- 简单嵌入式系统或设备初始化阶段仍常用查询。
- 多任务系统中应使用中断或 DMA 避免 CPU 空转。
- 查询间隔设置不当会造成响应延迟或错过事件。

> [!TIP] 状态位要清零
> 某些状态寄存器读后自动清零，重复读取会得到不同结果。

## 进阶：接口中的握手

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

## 常见坑

1. 把端口当整个接口
2. 查询方式不设超时退出
3. 统一编址与独立编址混淆
4. 忽略电平/时序转换
5. 让 CPU 长期轮询高速设备

## 自测题

> [!QUESTION] I/O 接口的主要功能是什么？
> 地址译码、数据缓冲、信号转换、状态保存与速度匹配。

> [!QUESTION] 统一编址与独立编址的区别是什么？
> 统一编址把端口映射进内存地址空间，用访存指令；独立编址有单独 I/O 空间，用 IN/OUT 指令。

> [!QUESTION] 程序查询方式的缺点是什么？
> CPU 需要不断轮询状态，造成空转，无法有效处理其他任务。

> [!QUESTION] 端口与接口的关系是什么？
> 接口是完整电路，端口是接口中可被 CPU 读写的寄存器地址。
