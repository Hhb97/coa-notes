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
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 1：三种集中式总线仲裁方式的控制线数量与灵活性对比">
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
<figcaption>图 1：三种方式的差别，归根到底是愿意为仲裁拉多少根线</figcaption>
</figure>

三种集中式方式的差别，归根到底是**愿意为仲裁拉多少根控制线**：链式查询只要一根链式信号线，代价是优先级被物理位置写死；独立请求给每个设备一对请求/响应线，最快最灵活，但设备一多线就爆炸。

> [!NOTE] 公平性与优先级
> 固定优先级可能让低优先级设备长期饿死，需要轮询或老化机制。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：一次总线事务的基本阶段">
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
<figcaption>图 2：一次总线事务的基本阶段</figcaption>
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

同步总线，位宽 32 位、时钟 100 MHz、每个总线周期传一次：

```text
最大带宽 = 32 bit × 100 MHz ÷ 8 = 400 MB/s
```

但实际用不满，因为每次传输前要先仲裁、发地址：

```text
一次典型传输：仲裁 1 周期 + 地址 1 周期 + 数据 1 周期 = 3 周期
有效带宽 = 400 / 3 ≈ 133 MB/s
```

**利用率只有三分之一。** 改成突发传输（一次地址带 8 个数据）：

```text
一次传输：仲裁 1 + 地址 1 + 数据 8 = 10 周期，传 32 字节
有效带宽 = 32 B × 100 MHz / 10 = 320 MB/s，利用率 80%
```

突发长度从 1 加到 8，带宽涨了 1.4 倍——**而总线宽度和频率一个字没改**。

这就是为什么现代总线协议都以突发为基本单位。代价是延迟：短小的随机访问要等整个突发走完，所以总线上混着大块传输和小块控制命令时，后者的延迟会被前者顶得很高。这正好引出下一节的仲裁问题。

## 深化：总线不是越快越好

- 宽总线提高带宽但增加引脚与成本。
- 长总线受信号完整性限制，频率上不去。
- 现代高速接口改用串行点对点，避免共享总线瓶颈。

> [!TIP] 单位换算
> 总线频率单位 MHz，位宽是 bit；带宽常用 B/s，要除以 8。

## 进阶：仲裁与 QoS

仲裁策略决定的不是平均带宽，是**最低优先级设备的最坏等待时间**：

<figure class="fig">
<svg viewBox="0 0 760 270" class="dg" role="img" aria-label="图 3：三种仲裁策略下最低优先级设备的最坏等待时间">
<text class="th" x="380" y="28" text-anchor="middle">最低优先级的设备，最坏要等多久</text>
<rect class="b4" x="40" y="62" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="81" text-anchor="middle" dominant-baseline="middle">固定优先级</text>
<text class="ta" x="250" y="86">理论上可能饿死，等待没有上限</text>
<rect class="b3" x="40" y="108" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="127" text-anchor="middle" dominant-baseline="middle">轮询</text>
<text class="ta" x="250" y="132">最坏等其余设备各一次，上限确定</text>
<rect class="b2" x="40" y="154" width="190" height="38" rx="8"/>
<text class="ts" x="135" y="173" text-anchor="middle" dominant-baseline="middle">带时限的优先级</text>
<text class="ta" x="250" y="178">高优先级先走，但超时强制让出</text>
<text class="ta" x="380" y="214" text-anchor="middle">8 个设备、每次传输 1 微秒：轮询最坏等 7 微秒，固定优先级无上限</text>
<rect class="bg" x="40" y="228" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="245" text-anchor="middle" dominant-baseline="middle">实时系统要的是「上限确定」，而不是「平均最快」</text>
</svg>
<figcaption>图 3：平均吞吐最高的策略，往往是最坏延迟最差的那一个</figcaption>
</figure>

三者的取舍很清楚：

| 策略 | 平均吞吐 | 最坏延迟 | 适合 |
| --- | --- | --- | --- |
| 固定优先级 | 高 | **无上限** | 优先级差异大且低优先级可等 |
| 轮询 | 中 | 确定（n-1 次） | 设备地位接近 |
| 带时限的优先级 | 较高 | 确定（时限 × n） | 既有实时要求又有性能要求 |

**第三种是实际系统里最常见的**，因为前两种各自的缺点都致命：固定优先级下，一个高频的高优先级设备能把低优先级设备完全挤死；纯轮询下，紧急请求也要排队等一轮。

现代片上总线（如 AXI）更进一步，把这件事做成了 QoS 等级加权：每个主设备有一个权重，仲裁器按权重分配带宽份额，同时给每个请求一个「最晚服务时间」。这样既保证了份额，也保证了上限——**本质上还是上面第三行那个思路**。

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
