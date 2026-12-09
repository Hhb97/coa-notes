---
level: 基础
tags: [总线仲裁, 同步时序, 异步时序, 总线周期]
summary: 总线仲裁的集中式与分布式方式，同步与异步时序差异，以及总线周期的基本组成。
---

# 总线仲裁与时序

> [!ABSTRACT] 一句话版本
> - 总线是多个部件共享的传输通路，必须解决「谁先用」的仲裁问题。
> - 同步总线由统一时钟控制，时序简单；异步总线靠握手信号，适应不同速度设备。
> - 总线周期通常包括申请、寻址、数据传输与结束阶段。

## 一、仲裁方式

| 方式 | 特点 |
| --- | --- |
| 链式查询 | 硬件简单，优先级固定，靠近仲裁器优先 |
| 计数器查询 | 优先级可调整，速度较慢 |
| 独立请求 | 速度快，控制线多 |
| 分布式（CSMA/CD 等） | 无中心仲裁，冲突需检测与重传 |

<figure class="fig">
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
</figure>

三种集中式方式的差别，归根到底是**愿意为仲裁拉多少根控制线**：链式查询只要一根链式信号线，代价是优先级被物理位置写死；独立请求给每个设备一对请求/响应线，最快最灵活，但设备一多线就爆炸。

> [!NOTE] 公平性与优先级
> 固定优先级可能让低优先级设备长期饿死，需要轮询或老化机制。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：一次总线事务的基本阶段">
<text class="ts" x="380" y="24" text-anchor="middle">总线是共享资源，仲裁决定顺序</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">设备请求</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">BR/BG</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">仲裁</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">谁获得总线</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">地址阶段</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">送地址</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">数据阶段</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">传输数据</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">释放</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">交给下一设备</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">同步看时钟 · 异步看握手 · 突发传多个数据</text>
</svg>
<figcaption>图 1：一次总线事务的基本阶段</figcaption>
</figure>

## 二、同步与异步时序

同步总线：所有设备按同一时钟，传输在固定时钟周期内完成。优点简单高速；缺点慢设备要插入等待周期。

异步总线：用请求/应答握手，双方各自按速度推进。优点兼容不同速度设备；缺点控制复杂。

## 三、总线周期

```text
申请总线 → 地址阶段 → 数据阶段 → 释放总线
```

突发传输（burst）在一个地址后连续传多个数据，减少地址阶段开销。

## 四、总线带宽

```text
带宽 = 总线位宽 × 总线频率 × 每周期传输次数
```

32 位、100 MHz、每周期传一次 → 100 MB/s（注意 bit 与 Byte 换算）。

## 例子：带宽计算

```text
总线位宽 32 bit = 4 B
时钟 100 MHz，1 传输/周期
带宽 = 4 B × 100M = 400 MB/s

若突发长度 4，地址阶段占 1 周期、数据 4 周期：
有效带宽 = 16 B / 5 周期 × 100M = 320 MB/s
```

## 深化：总线不是越快越好

- 宽总线提高带宽但增加引脚与成本。
- 长总线受信号完整性限制，频率上不去。
- 现代高速接口改用串行点对点，避免共享总线瓶颈。

> [!TIP] 单位换算
> 总线频率单位 MHz，位宽是 bit；带宽常用 B/s，要除以 8。

## 进阶：仲裁与 QoS

总线仲裁本质上就是资源调度。高性能 SoC 中会给不同主设备（CPU、GPU、DMA）设置 QoS 优先级与带宽配额：

- 低延迟请求（CPU 取指）优先；
- 大块 DMA 传输可延后但保证带宽；
- 避免某个主设备长期霸占总线。

这与操作系统中的调度问题很像，只是发生在硬件层面。

## 常见坑

1. 把 bit 与 Byte 混算
2. 认为链式查询最公平
3. 同步总线不插等待周期
4. 忽略突发传输的作用
5. 把总线带宽当实际吞吐

## 自测题

> [!QUESTION] 常见总线仲裁方式有哪些？
> 链式查询、计数器查询、独立请求与分布式仲裁。

> [!QUESTION] 同步总线与异步总线的区别是什么？
> 同步总线由统一时钟控制，简单高速；异步总线用请求/应答握手，兼容不同速度设备。

> [!QUESTION] 总线带宽如何计算？
> 总线位宽 × 频率 × 每周期传输次数；注意 bit 与 Byte 换算。

> [!QUESTION] 突发传输的好处是什么？
> 一次地址阶段后连续传多个数据，减少地址开销，提高有效带宽。
