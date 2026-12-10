---
level: 进阶
tags: [CPU 结构, 寄存器, 数据通路, ALU, 控制器]
summary: CPU 的运算器、控制器与寄存器组织，理解用户可见寄存器与控制状态寄存器的区别。
---

# CPU 结构与寄存器组织

> [!ABSTRACT] 一句话版本
> - CPU = 运算器 + 控制器 + 寄存器组 + 内部总线。
> - 寄存器分用户可见（通用寄存器、PC、PSW）与控制状态寄存器（IR、MAR、MDR）。
> - 数据通路决定数据怎么流动，控制器决定何时流动。

## 一、主要功能

- **指令控制**：取指、译码、决定下一条指令；
- **操作控制**：产生控制信号；
- **时间控制**：时序与节拍；
- **数据加工**：ALU 执行算术逻辑运算；
- **中断处理**：异常与外部事件响应。

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 1：取指过程中 PC、MAR、主存、MDR、IR 的接力">
<text class="th" x="380" y="34" text-anchor="middle">取指：五个寄存器的接力</text>
<rect class="b1" x="30" y="80" width="120" height="46" rx="9"/>
<text class="tb" x="90" y="96" text-anchor="middle" dominant-baseline="middle">PC</text>
<text class="ts" x="90" y="116" text-anchor="middle" dominant-baseline="middle">指令地址</text>
<line class="l" x1="150" y1="103" x2="175" y2="103" marker-end="url(#arr)"/>
<rect class="b2" x="175" y="80" width="120" height="46" rx="9"/>
<text class="tb" x="235" y="96" text-anchor="middle" dominant-baseline="middle">MAR</text>
<text class="ts" x="235" y="116" text-anchor="middle" dominant-baseline="middle">送地址</text>
<line class="l" x1="295" y1="103" x2="320" y2="103" marker-end="url(#arr)"/>
<rect class="b3" x="320" y="80" width="130" height="46" rx="9"/>
<text class="tb" x="385" y="96" text-anchor="middle" dominant-baseline="middle">主存</text>
<text class="ts" x="385" y="116" text-anchor="middle" dominant-baseline="middle">按地址读</text>
<line class="l" x1="450" y1="103" x2="475" y2="103" marker-end="url(#arr)"/>
<rect class="b2" x="475" y="80" width="120" height="46" rx="9"/>
<text class="tb" x="535" y="96" text-anchor="middle" dominant-baseline="middle">MDR</text>
<text class="ts" x="535" y="116" text-anchor="middle" dominant-baseline="middle">接数据</text>
<line class="la" x1="595" y1="103" x2="620" y2="103" marker-end="url(#arr-a)"/>
<rect class="b5" x="620" y="80" width="110" height="46" rx="9"/>
<text class="tb" x="675" y="96" text-anchor="middle" dominant-baseline="middle">IR</text>
<text class="ts" x="675" y="116" text-anchor="middle" dominant-baseline="middle">存指令</text>
<text class="ta" x="380" y="158" text-anchor="middle">之后 PC 自动加一个指令长度，指向下一条</text>
<rect class="bg" x="40" y="176" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="194" text-anchor="middle" dominant-baseline="middle">MAR 和 MDR 是 CPU 与主存之间的唯一接口，所有访存都走它们</text>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">IR 里的操作码送译码器，地址码参与后续的有效地址计算</text>
</svg>
<figcaption>图 1：每条指令的开头都是这五步，区别只在后面怎么执行</figcaption>
</figure>

取指是每条指令都要走的开头，正好能看清几个关键寄存器的分工：`PC` 给出地址 → `MAR` 把地址送上地址总线 → 主存读出内容 → `MDR` 接住数据 → 送进 `IR`。

**`MAR` 和 `MDR` 是 CPU 与主存之间的唯一接口**，所有访存都要经过它们，这也是为什么它们的位宽分别决定了**可寻址空间**和**一次能取多少数据**。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：CPU 主要组成，控制器与数据通路协同工作">
<text class="ts" x="380" y="24" text-anchor="middle">CPU 不只做计算，还要控制时序</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="180" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="335" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="490" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="635" y="66" width="100" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="180" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="310" y1="88" x2="335" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="465" y1="88" x2="490" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="610" y1="88" x2="635" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">PC/IR</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">取指控制</text>
<text class="ts" x="245" y="79" text-anchor="middle" dominant-baseline="middle">控制器</text>
<text class="ts" x="245" y="98" text-anchor="middle" dominant-baseline="middle">译码/时序</text>
<text class="ts" x="400" y="79" text-anchor="middle" dominant-baseline="middle">寄存器组</text>
<text class="ts" x="400" y="98" text-anchor="middle" dominant-baseline="middle">通用/状态</text>
<text class="ts" x="550" y="79" text-anchor="middle" dominant-baseline="middle">ALU</text>
<text class="ts" x="550" y="98" text-anchor="middle" dominant-baseline="middle">算术逻辑</text>
<text class="ts" x="685" y="79" text-anchor="middle" dominant-baseline="middle">内部总线</text>
<text class="ts" x="685" y="98" text-anchor="middle" dominant-baseline="middle">数据传送</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">PC/IR/MAR/MDR 各司其职 · PSW 记录状态</text>
</svg>
<figcaption>图 2：CPU 主要组成，控制器与数据通路协同工作</figcaption>
</figure>

## 二、关键寄存器

| 寄存器 | 作用 |
| --- | --- |
| PC | 下一条指令地址 |
| IR | 当前指令 |
| MAR | 主存地址 |
| MDR | 主存数据缓冲 |
| ACC | 累加器 |
| PSW | 状态标志（Z/C/V/N） |

> [!NOTE] 可见与不可见
> 通用寄存器与 PC 对程序员可见；MAR/MDR/IR 属于微架构内部。

## 三、ALU 与状态位

ALU 完成加减与逻辑运算，并输出标志：零 Z、进位 C、溢出 V、符号 N。

标志位供条件跳转使用，也用于多精度运算。

## 四、单总线与多总线

单总线结构简单但同一时刻只能传一路数据；多总线可并行传输不同数据，提高吞吐但硬件复杂。

## 例子：一次加法中的寄存器

执行 `add R1, R2, R3`（R1 ← R2 + R3），数据通路上各寄存器依次变化：

```text
周期 1  取指    MAR ← PC          ；向内存发地址
                MDR ← (MAR)       ；取回指令
                IR  ← MDR         ；放进指令寄存器
                PC  ← PC + 4      ；指向下一条
周期 2  译码    控制器解析 IR 的操作码与寄存器号
周期 3  执行    A ← R2，B ← R3    ；操作数送入 ALU 输入锁存器
                ALU 输出 ← A + B
周期 4  写回    R1 ← ALU 输出
                PSW 的 ZF / SF / CF / OF 按结果置位
```

几个容易混的点：

**`PC ← PC + 4` 发生在取指阶段，不是最后。** 这样执行阶段如果要改 PC（跳转），直接覆盖即可，不用两套逻辑。所以相对寻址里的 PC 是**已经加过 4 的值**，这是考试里很常见的一个陷阱。

**MAR 和 MDR 是 CPU 与内存之间唯一的两个接口。** 任何访存都要经过它们，这也是为什么多级 Cache 的命中与否对数据通路是透明的——从 CPU 看，它只是 MDR 什么时候拿到数据的区别。

**PSW 在写回阶段被更新。** 所以紧跟其后的条件跳转能用上它；但如果中间插了一条也会改标志位的指令，前面那条的标志就被覆盖了。这是手写汇编最常见的 bug 来源之一。

## 深化：状态位的用途

- C 用于无符号溢出与多字长加法；
- V 用于有符号溢出；
- Z/N 用于条件分支；
- 中断返回时要恢复 PSW。

> [!TIP] 不要死记寄存器数量
> 不同 ISA 寄存器数量不同，理解每类寄存器的职责更重要。

## 进阶：用户可见状态的切换

上下文切换要搬的东西，比直觉上多：

<figure class="fig">
<svg viewBox="0 0 760 282" class="dg" role="img" aria-label="图 3：上下文切换中需要保存的状态与受影响但不保存的状态">
<text class="th" x="380" y="28" text-anchor="middle">切换一次上下文，要搬动哪些状态</text>
<rect class="bg" x="30" y="52" width="330" height="150" rx="10"/>
<text class="th" x="195" y="74" text-anchor="middle">必须保存</text>
<text class="ts" x="195" y="104" text-anchor="middle">通用寄存器，16 到 32 个</text>
<text class="ts" x="195" y="128" text-anchor="middle">程序计数器 PC</text>
<text class="ts" x="195" y="152" text-anchor="middle">状态寄存器 PSW</text>
<text class="ta" x="195" y="180" text-anchor="middle">几百字节，几十个周期</text>
<rect class="bg" x="400" y="52" width="330" height="150" rx="10"/>
<text class="th" x="565" y="74" text-anchor="middle">不保存，但会受影响</text>
<text class="ts" x="565" y="104" text-anchor="middle">Cache 里的数据</text>
<text class="ts" x="565" y="128" text-anchor="middle">TLB 里的页表项</text>
<text class="ts" x="565" y="152" text-anchor="middle">分支预测器的历史</text>
<text class="ta" x="565" y="180" text-anchor="middle">要重新预热，几千个周期</text>
<text class="ta" x="380" y="226" text-anchor="middle">真正贵的不是保存寄存器，是切换之后的那段「冷启动」</text>
<rect class="bg" x="40" y="240" width="680" height="34" rx="9"/>
<text class="ts" x="380" y="257" text-anchor="middle" dominant-baseline="middle">所以频繁切换的代价，远高于「存几十个寄存器」给人的直觉</text>
</svg>
<figcaption>图 3：右边那一列不出现在任何教科书的「切换开销」公式里</figcaption>
</figure>

左边那列是**显式开销**，大约几十到一百个周期，教科书里算的就是它。右边那列是**隐式开销**：新进程开始运行时，Cache 里全是上一个进程的数据，TLB 里是上一个进程的映射，分支预测器学到的规律也不适用。把这些重新预热起来，通常要几千个周期。

两条由此而来的实际结论：

- **时间片不能太短。** 如果时间片只有一万个周期，而预热要两千个，那么 20% 的时间在做无用功。这是操作系统选择毫秒级时间片而不是微秒级的直接原因。
- **同一个进程的线程之间切换更便宜。** 它们共享地址空间，TLB 不用全刷（打了 ASID 标记的话连刷都不用），Cache 里的数据也可能还有用。这就是线程比进程「轻」的具体含义——**轻的不是创建，是切换**。

## 常见坑

1. 把 MAR/MDR 当成程序员可见寄存器
2. 混淆 C 与 V 的含义
3. 认为 ALU 只做算术
4. 忽略控制器时序作用
5. 单总线当多总线分析并行

## 自测题

> [!QUESTION] CPU 的主要功能有哪些？
> 指令控制、操作控制、时间控制、数据加工与中断处理。

> [!QUESTION] PC 与 IR 分别保存什么？
> PC 保存下一条指令地址；IR 保存当前正在执行的指令。

> [!QUESTION] PSW 中的 C 与 V 有何区别？
> C 表示无符号运算进位/借位，V 表示有符号运算溢出。

> [!QUESTION] MAR 与 MDR 的作用是什么？
> MAR 保存要访问的主存地址，MDR 暂存从主存读出或写入主存的数据。
