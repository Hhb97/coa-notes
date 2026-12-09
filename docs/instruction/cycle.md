---
level: 基础
tags: [指令周期, 机器周期, 时钟周期, 数据通路]
summary: 取指—译码—执行—访存—写回的完整指令周期，以及单周期、多周期与流水线实现的区别。
---

# 指令周期与数据通路

> [!ABSTRACT] 一句话版本
> - 指令周期是取出并执行一条指令所需时间，通常由若干机器周期组成。
> - 机器周期以访存周期为基准，包含若干时钟周期。
> - 单周期处理器简单但时钟受最慢指令限制；多周期与流水线是主要优化方向。

## 一、周期层级

```text
指令周期 > 机器周期 > 时钟周期
```

一个指令周期包含：取指周期 → 间址周期（若需）→ 执行周期 → 中断周期（若有）。

<figure class="fig">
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
</figure>

**同样是这五个阶段，三种实现对时钟的利用完全不同**：

- **单周期**：所有指令共用一个长周期，时钟频率被最慢的那条指令卡死；
- **多周期**：拆成多个短周期，时钟能提上去，但一条指令要占好几个周期；
- **流水线**：五条指令同时在不同阶段，理想情况下每个周期出一个结果。

要特别注意：**流水线并不缩短单条指令的执行时间**（它走完五个阶段的时间没变，甚至因为加了流水线寄存器而略有增加），它提高的是**吞吐**。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：经典五级指令执行通路">
<text class="ts" x="380" y="24" text-anchor="middle">指令周期由多个阶段串联</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">IF</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">取指 PC+4</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">ID</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">译码读寄存器</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">EX</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">ALU 运算</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">MEM</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">访存</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">WB</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">写回寄存器</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">时钟周期由最慢阶段决定（流水线中）</text>
</svg>
<figcaption>图 1：经典五级指令执行通路</figcaption>
</figure>

## 二、五阶段通路

1. **IF** 取指：PC → 指令存储器，PC+4；
2. **ID** 译码/读寄存器：解析 opcode，读 Rs/Rt；
3. **EX** 执行/地址计算：ALU 运算；
4. **MEM** 访存：load/store 读写数据存储器；
5. **WB** 写回：结果写回寄存器堆。

## 三、三种实现

| 实现 | 特点 | 问题 |
| --- | --- | --- |
| 单周期 | 每条指令一个长周期 | 时钟受最慢指令限制 |
| 多周期 | 每条指令多个短周期 | 控制复杂，吞吐低 |
| 流水线 | 多条指令重叠执行 | 需要处理冒险 |

> [!TIP] 关键区别
> 单周期优化的是「一条指令延迟」，流水线优化的是「单位时间完成多少条」。

## 四、控制信号

控制器根据 opcode 与时序产生控制信号：PC 是否更新、ALU 操作类型、寄存器写使能、存储器读写使能等。

## 例子：单周期时间估算

```text
各指令延迟：
R 型 200 ps，Load 350 ps，Store 300 ps，Branch 250 ps

单周期处理器的时钟周期 ≥ 350 ps（最慢指令）
若改成多周期，每阶段约 100 ps，时钟可提升到 10 GHz 级别
```

## 深化：PC 何时更新

- IF 阶段通常就计算 PC+4，分支结果在 EX/MEM 阶段确认。
- 分支预测错误时需要冲刷流水线并改 PC。
- 中断通常在指令边界处理，不在阶段中间。

> [!TIP] 数据通路与控制通路
> 数据通路是数据流动路径，控制通路决定每个阶段做什么；两者配合完成指令。

## 进阶：指令周期与中断

中断响应发生在一条指令执行完成、下一条指令开始之前。CPU 在该点：

1. 关中断并保存断点（PC）；
2. 识别中断源并取得中断向量；
3. 转入中断服务程序；
4. 结束后恢复现场并返回。

所以中断不会在五级流水线的某个中间阶段随意插入，而是在指令边界生效。

## 常见坑

1. 把机器周期与时钟周期混淆
2. 认为单周期时钟可以很短
3. 忽略间址周期
4. 把 IF 阶段 PC 更新放到 WB
5. 混淆数据通路与控制信号

## 自测题

> [!QUESTION] 指令周期、机器周期与时钟周期的关系是什么？
> 指令周期由若干机器周期组成，机器周期由若干时钟周期组成。

> [!QUESTION] 经典五级流水线的阶段是什么？
> IF 取指、ID 译码/读寄存器、EX 执行、MEM 访存、WB 写回。

> [!QUESTION] 单周期处理器的问题是什么？
> 时钟周期必须由最慢指令决定，导致简单指令也浪费时间。

> [!QUESTION] 流水线主要优化什么指标？
> 吞吐率（单位时间完成的指令数），而不一定是单条指令延迟。
