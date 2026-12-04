---
level: 进阶
tags: [流水线冒险, 结构冒险, 数据冒险, 控制冒险, 转发]
summary: 三类流水线冒险的成因与解决：结构冲突、数据相关与控制冒险，重点掌握转发与分支预测。
---

# 流水线冒险与解决

> [!ABSTRACT] 一句话版本
> - 冒险是流水线中「下一条指令不能按预期进入某阶段」的情况，会导致停顿。
> - 结构冒险：硬件资源不足；数据冒险：后继指令需要前指令结果；控制冒险：分支方向未定。
> - 解决方法包括增加资源、转发、暂停、分支预测与延迟槽。

## 一、结构冒险

同一周期两条指令要使用同一硬件资源。例如单端口存储器同时取指与取数据。

解决：分开指令 Cache 与数据 Cache，或增加功能部件。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：三类冒险与常见解决手段">
<text class="ts" x="380" y="24" text-anchor="middle">冒险的本质是「还没准备好」</text>
<rect class="b1" x="25" y="66" width="125" height="44" rx="9"/>
<rect class="b2" x="175" y="66" width="125" height="44" rx="9"/>
<rect class="b3" x="325" y="66" width="125" height="44" rx="9"/>
<rect class="b5" x="475" y="66" width="125" height="44" rx="9"/>
<rect class="b1" x="625" y="66" width="110" height="44" rx="9"/>
<line class="l" x1="150" y1="88" x2="175" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="300" y1="88" x2="325" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="450" y1="88" x2="475" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="600" y1="88" x2="625" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="87" y="79" text-anchor="middle" dominant-baseline="middle">结构冒险</text>
<text class="ts" x="87" y="98" text-anchor="middle" dominant-baseline="middle">资源冲突</text>
<text class="ts" x="237" y="79" text-anchor="middle" dominant-baseline="middle">数据冒险</text>
<text class="ts" x="237" y="98" text-anchor="middle" dominant-baseline="middle">RAW/WAR/WAW</text>
<text class="ts" x="387" y="79" text-anchor="middle" dominant-baseline="middle">控制冒险</text>
<text class="ts" x="387" y="98" text-anchor="middle" dominant-baseline="middle">分支未定</text>
<text class="ts" x="537" y="79" text-anchor="middle" dominant-baseline="middle">解决</text>
<text class="ts" x="537" y="98" text-anchor="middle" dominant-baseline="middle">转发/预测/暂停</text>
<text class="ts" x="680" y="79" text-anchor="middle" dominant-baseline="middle">结果</text>
<text class="ts" x="680" y="98" text-anchor="middle" dominant-baseline="middle">减少停顿</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">转发解决多数 RAW · 分支预测缓解控制冒险</text>
</svg>
<figcaption>图 1：三类冒险与常见解决手段</figcaption>
</figure>

## 二、数据冒险

经典例子：`ADD R1,R2,R3` 后紧跟 `SUB R4,R1,R5`。

| 类型 | 含义 |
| --- | --- |
| RAW | 写后读，最常见 |
| WAR | 读后写，乱序中需处理 |
| WAW | 写后写，乱序中需处理 |

**转发（旁路）**：把 ALU 结果直接送到下一条指令的输入，不必等写回。

**Load-use 冒险**：load 的数据在 MEM 阶段末才可用，转发也无法完全消除，通常需暂停一个周期。

## 三、控制冒险

分支结果未确定时不知道下一条取哪条指令。

解决：

- 暂停流水线；
- 静态预测（总跳/总不跳）；
- 动态分支预测（历史表）；
- 延迟槽：分支后一条指令总执行。

> [!WARNING] 预测失败的代价
> 深流水线中预测失败会冲刷多条已取指令，损失可达十几周期。

## 四、性能影响

实际 CPI = 理想 CPI + 冒险停顿周期/指令数。减少停顿是提高流水线效率的关键。

## 例子：load-use 停顿

```text
LW   R1, 0(R2)     # IF ID EX MEM WB
ADD  R3, R1, R4    #    IF ID EX  ... 需要 R1

ADD 的 EX 比 LW 的 MEM 早，必须插入一个 bubble：
LW   IF ID EX MEM WB
ADD     IF ID -- EX MEM WB
```

## 深化：转发不是万能的

- load 后紧跟使用其结果的指令必须暂停。
- 跨功能部件延迟不同时，转发路径也更复杂。
- 乱序执行中还要处理 WAR/WAW，通过寄存器重命名消除。

> [!TIP] 考试重点
> 画时空图标出停顿周期、判断能否转发、计算含停顿的吞吐率。

## 进阶：从流水线到乱序

静态流水线按程序顺序发射指令，遇到冒险就停顿。乱序执行把「发射」与「提交」解耦：

- 发射阶段检查操作数是否就绪，就绪就先执行；
- 重排序缓冲（ROB）保证按程序顺序提交结果；
- 寄存器重命名消除 WAR/WAW 假相关。

这是现代高性能 CPU 的核心，也是 [流水线冒险](#/cpu/hazard) 思想的延伸。

## 常见坑

1. 把转发当成消除所有数据冒险
2. load-use 不插入停顿
3. 混淆 RAW 与 WAR
4. 认为分支预测失败只损失一个周期
5. 忽略结构冒险

## 自测题

> [!QUESTION] 三类流水线冒险是什么？
> 结构冒险（资源冲突）、数据冒险（操作数未就绪）与控制冒险（分支方向未定）。

> [!QUESTION] 转发能解决什么？
> 把 ALU 或前序阶段的结果直接送给后继指令，避免等待写回；但 load-use 仍需停顿。

> [!QUESTION] 为什么 load-use 冒险不能只靠转发？
> load 数据在 MEM 阶段末才从存储器读出，后继 EX 阶段需要时数据尚未到位。

> [!QUESTION] 动态分支预测的作用是什么？
> 根据历史行为预测分支方向，提前取指，减少控制冒险造成的流水线停顿。
