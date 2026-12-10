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

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 2：转发能消除普通数据冒险，但 load-use 冒险仍需停顿一拍">
<text class="th" x="380" y="34" text-anchor="middle">转发能救普通数据冒险，救不了 load-use</text>
<text class="ts" x="40" y="78" dominant-baseline="middle">普通 RAW</text>
<rect class="b2" x="150" y="60" width="120" height="36" rx="7"/>
<text class="tm" x="210" y="78" text-anchor="middle" dominant-baseline="middle">EX 出结果</text>
<text class="ta" x="295" y="66" text-anchor="middle">转发</text>
<line class="la" x1="270" y1="78" x2="330" y2="78" marker-end="url(#arr-a)"/>
<rect class="b2" x="330" y="60" width="120" height="36" rx="7"/>
<text class="tm" x="390" y="78" text-anchor="middle" dominant-baseline="middle">下条 EX</text>
<text class="ts" x="470" y="78" dominant-baseline="middle">不用停顿</text>
<text class="ts" x="40" y="148" dominant-baseline="middle">load-use</text>
<rect class="b4" x="150" y="130" width="120" height="36" rx="7"/>
<text class="tm" x="210" y="148" text-anchor="middle" dominant-baseline="middle">MEM 才出</text>
<line class="l" x1="270" y1="148" x2="330" y2="148" marker-end="url(#arr)"/>
<rect class="b4" x="330" y="130" width="120" height="36" rx="7"/>
<text class="tm" x="390" y="148" text-anchor="middle" dominant-baseline="middle">下条 EX</text>
<text class="ta" x="470" y="148" dominant-baseline="middle">必须停 1 拍</text>
<rect class="bg" x="40" y="186" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="204" text-anchor="middle" dominant-baseline="middle">转发是把结果从流水线寄存器直接送回 ALU 输入，不等写回</text>
<text class="ts" x="380" y="224" text-anchor="middle" dominant-baseline="middle">但 load 的数据要到 MEM 末尾才有，时间上来不及，只能插气泡</text>
</svg>
<figcaption>图 2：转发解决的是"等写回"，解决不了"数据还没算出来"</figcaption>
</figure>

两者的区别值得想清楚：**转发解决的是"结果已经算出来了，只是还没写回寄存器"**——把它从流水线寄存器直接旁路到 ALU 输入即可。

而 load-use 的问题是**数据压根还没取回来**：load 要到 MEM 阶段末尾才拿到数据，而下一条指令的 EX 阶段在同一个周期就需要它，时间上根本来不及。所以只能插一个气泡（或由编译器调度一条无关指令填进去）。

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
lw   $t0, 0($s0)
add  $t1, $t0, $s1     ← 要用 $t0
```

5 段流水线里，`lw` 的数据到 MEM 段末尾才拿到，而 `add` 在 EX 段开头就要用。**即使有数据前递，也必须停 1 个周期**——这是前递救不了的唯一一种数据冒险。

把三类冒险的代价加起来算一次 CPI：

```text
数据冒险  load 占 25%，其中 40% 紧跟着用  → 0.25 × 0.40 × 1 = 0.10
控制冒险  分支占 20%，预测失败 10%，罚 2 周期 → 0.20 × 0.10 × 2 = 0.04
结构冒险  哈佛结构已分开取指与访存          → 0
                                          ─────
实际 CPI = 1 + 0.14 = 1.14
```

**性能比理想低 12%，而其中数据冒险占了七成。**

编译器能把这 0.10 降下来：在 `lw` 和 `add` 之间插一条无关指令（指令调度），停顿就消失了。实测下来，开了调度的编译器能把 load-use 的占比从 40% 降到 15% 左右，CPI 从 1.14 回到 1.08。

这也说明一件事：**流水线的实际性能是硬件和编译器一起决定的**。只看硬件设计算出来的 CPI，总会比实测乐观。

## 深化：转发不是万能的

- load 后紧跟使用其结果的指令必须暂停。
- 跨功能部件延迟不同时，转发路径也更复杂。
- 乱序执行中还要处理 WAR/WAW，通过寄存器重命名消除。

> [!TIP] 考试重点
> 画时空图标出停顿周期、判断能否转发、计算含停顿的吞吐率。

## 进阶：从流水线到乱序

顺序流水线遇到一条长延迟指令时，后面即使有不相关的指令也只能干等：

<figure class="fig">
<svg viewBox="0 0 760 274" class="dg" role="img" aria-label="图 3：顺序执行与乱序执行在遇到长延迟指令时的周期对比">
<text class="th" x="380" y="28" text-anchor="middle">一条长延迟指令，后面能不能继续走</text>
<text class="ts" x="24" y="79" dominant-baseline="middle">顺序执行</text>
<rect class="b2" x="120" y="62" width="66" height="34" rx="5"/>
<text class="ts" x="153" y="79" text-anchor="middle" dominant-baseline="middle">lw</text>
<rect class="b4" x="190" y="62" width="66" height="34" rx="5"/>
<text class="ts" x="223" y="79" text-anchor="middle" dominant-baseline="middle">停</text>
<rect class="b4" x="260" y="62" width="66" height="34" rx="5"/>
<text class="ts" x="293" y="79" text-anchor="middle" dominant-baseline="middle">停</text>
<rect class="b4" x="330" y="62" width="66" height="34" rx="5"/>
<text class="ts" x="363" y="79" text-anchor="middle" dominant-baseline="middle">停</text>
<rect class="b2" x="400" y="62" width="66" height="34" rx="5"/>
<text class="ts" x="433" y="79" text-anchor="middle" dominant-baseline="middle">add</text>
<rect class="b2" x="470" y="62" width="66" height="34" rx="5"/>
<text class="ts" x="503" y="79" text-anchor="middle" dominant-baseline="middle">sub</text>
<rect class="b2" x="540" y="62" width="66" height="34" rx="5"/>
<text class="ts" x="573" y="79" text-anchor="middle" dominant-baseline="middle">or</text>
<rect class="b2" x="610" y="62" width="66" height="34" rx="5"/>
<text class="ts" x="643" y="79" text-anchor="middle" dominant-baseline="middle">and</text>
<text class="ts" x="24" y="129" dominant-baseline="middle">乱序执行</text>
<rect class="b2" x="120" y="112" width="66" height="34" rx="5"/>
<text class="ts" x="153" y="129" text-anchor="middle" dominant-baseline="middle">lw</text>
<rect class="b3" x="190" y="112" width="66" height="34" rx="5"/>
<text class="ts" x="223" y="129" text-anchor="middle" dominant-baseline="middle">sub</text>
<rect class="b3" x="260" y="112" width="66" height="34" rx="5"/>
<text class="ts" x="293" y="129" text-anchor="middle" dominant-baseline="middle">or</text>
<rect class="b3" x="330" y="112" width="66" height="34" rx="5"/>
<text class="ts" x="363" y="129" text-anchor="middle" dominant-baseline="middle">and</text>
<rect class="b2" x="400" y="112" width="66" height="34" rx="5"/>
<text class="ts" x="433" y="129" text-anchor="middle" dominant-baseline="middle">add</text>
<text class="ta" x="380" y="172" text-anchor="middle">同样四条指令，顺序要 8 个周期，乱序 5 个</text>
<rect class="bg" x="40" y="188" width="680" height="78" rx="9"/>
<text class="th" x="380" y="208" text-anchor="middle">乱序买到的是「填空」，代价是三样东西</text>
<text class="ts" x="380" y="232" text-anchor="middle">重排序缓冲、寄存器重命名、精确异常的恢复机制</text>
<text class="ts" x="380" y="254" text-anchor="middle">芯片面积和功耗涨一大截，所以嵌入式核大多仍是顺序的</text>
</svg>
<figcaption>图 3：乱序不让任何一条指令变快，它只是把等待的空档填上</figcaption>
</figure>

**乱序执行不提高任何单条指令的速度**，它做的是在等待期间找别的活干。所以它的收益上限，取决于程序里有多少条**彼此无关**的指令可以挪上来——这个量叫指令级并行度。

现实中的指令级并行度通常在 2 到 4 之间，这就是超标量宽度做到 4 到 6 之后收益明显变缓的原因：发射宽度再宽，也找不出那么多独立指令来填。

**要继续提升，只能换维度**：同时跑两个线程（超线程，填的是另一个线程的指令）、或者干脆加核。这也是为什么单核性能在近二十年里涨得越来越慢，而核数越来越多。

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
