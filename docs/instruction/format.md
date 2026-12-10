---
level: 基础
tags: [指令格式, 寻址方式, 操作码, 地址码]
summary: 指令字长、操作码与地址码的组织方式，以及立即数、直接、间接、寄存器、变址等常见寻址方式。
---

# 指令格式与寻址方式

> [!ABSTRACT] 一句话版本
> - 指令由操作码和地址码组成：操作码说明做什么，地址码说明操作数在哪。
> - 寻址方式决定「形式地址如何变成有效地址」，直接影响指令长度与灵活性。
> - 寄存器寻址最快，间接寻址最灵活但多次访存。

## 一、指令格式

```text
操作码 OP | 地址码 A1 | A2 | A3
```

- 零地址：隐含操作数（如栈操作）；
- 一地址：另一个操作数隐含在累加器；
- 二地址：`A1 ← A1 op A2`；
- 三地址：`A1 ← A2 op A3`，不破坏源操作数。

地址数越多，表达力越强，但指令字越长。

<figure class="fig">
<svg viewBox="0 0 760 250" class="dg" role="img" aria-label="图 1：几种寻址方式取到操作数需要的访存次数">
<text class="th" x="380" y="34" text-anchor="middle">寻址方式的差别，就是「取到操作数要访存几次」</text>
<text class="ts" x="40" y="75" dominant-baseline="middle">立即数</text>
<rect class="b2" x="170" y="60" width="200" height="30" rx="7"/>
<text class="tm" x="270" y="75" text-anchor="middle" dominant-baseline="middle">操作数就在指令里</text>
<text class="ta" x="400" y="75" dominant-baseline="middle">0 次访存</text>
<text class="ts" x="40" y="111" dominant-baseline="middle">寄存器</text>
<rect class="b2" x="170" y="96" width="200" height="30" rx="7"/>
<text class="tm" x="270" y="111" text-anchor="middle" dominant-baseline="middle">操作数在寄存器</text>
<text class="ta" x="400" y="111" dominant-baseline="middle">0 次访存</text>
<text class="ts" x="40" y="147" dominant-baseline="middle">直接</text>
<rect class="b3" x="170" y="132" width="200" height="30" rx="7"/>
<text class="tm" x="270" y="147" text-anchor="middle" dominant-baseline="middle">EA = A</text>
<text class="ta" x="400" y="147" dominant-baseline="middle">1 次访存</text>
<text class="ts" x="40" y="183" dominant-baseline="middle">间接</text>
<rect class="b4" x="170" y="168" width="200" height="30" rx="7"/>
<text class="tm" x="270" y="183" text-anchor="middle" dominant-baseline="middle">EA = M[A]</text>
<text class="ta" x="400" y="183" dominant-baseline="middle">2 次访存</text>
<rect class="bg" x="40" y="196" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">访存次数直接决定指令执行时间，这是寻址方式选型的核心权衡</text>
<text class="ts" x="380" y="234" text-anchor="middle" dominant-baseline="middle">变址/基址多一次加法但不多访存，所以常用于数组和重定位</text>
</svg>
<figcaption>图 1：间接寻址最灵活也最慢——每多一层间接就多一次访存</figcaption>
</figure>

**寻址方式之间的真正差别，是取到操作数要访存几次。** 立即数和寄存器寻址不访存，直接寻址访存一次，间接寻址两次——每多一层间接就多一次访存，这是实打实的时间代价。

变址和基址寻址则是个折中：它们多做一次加法（EA = 基址 + 偏移），但**不增加访存次数**，所以特别适合数组遍历和程序重定位。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：寻址方式把形式地址变成有效地址">
<text class="ts" x="380" y="24" text-anchor="middle">寻址方式解决「操作数在哪」</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="180" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="335" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="490" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="635" y="66" width="100" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="180" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="310" y1="88" x2="335" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="465" y1="88" x2="490" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="610" y1="88" x2="635" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">形式地址 A</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">指令字段</text>
<text class="ts" x="245" y="79" text-anchor="middle" dominant-baseline="middle">寻址方式</text>
<text class="ts" x="245" y="98" text-anchor="middle" dominant-baseline="middle">变换规则</text>
<text class="ts" x="400" y="79" text-anchor="middle" dominant-baseline="middle">有效地址 EA</text>
<text class="ts" x="400" y="98" text-anchor="middle" dominant-baseline="middle">实际位置</text>
<text class="ts" x="550" y="79" text-anchor="middle" dominant-baseline="middle">取操作数</text>
<text class="ts" x="550" y="98" text-anchor="middle" dominant-baseline="middle">访存/寄存器</text>
<text class="ts" x="685" y="79" text-anchor="middle" dominant-baseline="middle">运算</text>
<text class="ts" x="685" y="98" text-anchor="middle" dominant-baseline="middle">ALU</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">寄存器最快 · 间接最灵活 · 变址适合数组</text>
</svg>
<figcaption>图 2：寻址方式把形式地址变成有效地址</figcaption>
</figure>

## 二、常见寻址方式

| 方式 | 有效地址 EA | 特点 |
| --- | --- | --- |
| 立即数 | 操作数在指令中 | 最快，范围受限 |
| 直接 | EA = A | 一次访存 |
| 间接 | EA = M[A] | 多次访存，灵活 |
| 寄存器 | EA = R | 不访存，最快 |
| 变址 | EA = A + (R) | 数组访问 |
| 基址 | EA = (B) + A | 重定位 |
| 相对 | EA = PC + A | 分支跳转 |

## 三、扩展操作码

当地址数减少时，可把腾出的位用于扩展操作码，从而在固定字长内表示更多指令。

> [!TIP] 常考题型
> 给定指令字长与地址位数，计算最多可有多少条零地址/一地址/二地址指令。

## 四、设计取舍

- 指令长度固定：译码简单，流水线好做；
- 指令长度可变：代码密度高，但译码复杂；
- 更多寄存器能减少访存，但增加指令位数与上下文切换成本。

## 例子：EA 计算

设 `R1 = 2000`，变址寄存器 `X = 50`，指令中形式地址 `A = 1000`，内存 `(2000) = 3000`：

| 寻址方式 | 有效地址 EA | 访存次数 | 操作数 |
| --- | --- | --- | --- |
| 立即寻址 | — | 0 | 1000（就是 A 本身） |
| 直接寻址 | 1000 | 1 | (1000) |
| 寄存器寻址 | — | 0 | 2000（R1 的值） |
| 寄存器间接 | 2000 | 1 | 3000 |
| 间接寻址 | (1000) | 2 | ((1000)) |
| 变址寻址 | 1000 + 50 = 1050 | 1 | (1050) |
| 相对寻址 | PC + 1000 | 1 | 按当前 PC 算 |

**访存次数那一列才是性能上的关键。** 间接寻址要两次访存：一次取地址、一次取数据。在 Cache 都命中的情况下这是 2 ns，一旦第一次就缺失，代价直接到 100 ns 以上。

这解释了为什么 RISC 架构大多**只保留寄存器间接和变址两种**：

- 立即数和寄存器寻址不访存，零成本；
- 寄存器间接、变址各一次访存，可预测；
- 间接寻址两次访存，而且第二次的地址要等第一次的结果——这在流水线里是实打实的停顿，编译器也没法提前调度。

**少掉的那几种寻址方式，编译器都能用两三条简单指令拼出来**，而且拼出来的版本还能被流水线更好地调度。

## 深化：相对寻址与 PC

- 相对寻址的基准是当前 PC（通常指向下一条指令），不是当前指令地址。
- 分支范围由地址字段位数决定，短跳转用 8 位偏移很常见。
- 位置无关代码大量使用相对寻址。

> [!TIP] 形式地址 ≠ 有效地址
> 考试常直接考 EA 的计算，务必区分指令里的 A 与真正访问的地址。

## 进阶：寻址方式与编译器

指令长度是一道预算题——字段总宽度是固定的，想给某一项多分几位，就得从别处拿：

<figure class="fig">
<svg viewBox="0 0 760 256" class="dg" role="img" aria-label="图 3：32 位定长指令的字段划分与取舍">
<text class="th" x="380" y="28" text-anchor="middle">指令长度是一道预算题</text>
<rect class="b1" x="60" y="66" width="120" height="40" rx="6"/>
<text class="ts" x="120" y="86" text-anchor="middle" dominant-baseline="middle">操作码 6 位</text>
<rect class="b2" x="180" y="66" width="100" height="40" rx="6"/>
<text class="ts" x="230" y="86" text-anchor="middle" dominant-baseline="middle">rs 5 位</text>
<rect class="b2" x="280" y="66" width="100" height="40" rx="6"/>
<text class="ts" x="330" y="86" text-anchor="middle" dominant-baseline="middle">rt 5 位</text>
<rect class="b2" x="380" y="66" width="100" height="40" rx="6"/>
<text class="ts" x="430" y="86" text-anchor="middle" dominant-baseline="middle">rd 5 位</text>
<rect class="b3" x="480" y="66" width="220" height="40" rx="6"/>
<text class="ts" x="590" y="86" text-anchor="middle" dominant-baseline="middle">立即数 11 位</text>
<text class="ta" x="380" y="132" text-anchor="middle">64 种操作码、32 个寄存器，想加一样就得从别处拿</text>
<rect class="bg" x="40" y="148" width="680" height="100" rx="9"/>
<text class="th" x="380" y="168" text-anchor="middle">三种常见的取舍</text>
<text class="ts" x="380" y="192" text-anchor="middle">定长：译码简单、流水线好做，但编码空间紧张</text>
<text class="ts" x="380" y="214" text-anchor="middle">变长：编码紧凑、指令密度高，但译码要先确定长度</text>
<text class="ts" x="380" y="236" text-anchor="middle">折中：只允许少数几种长度，比如 2 字节与 4 字节两档</text>
</svg>
<figcaption>图 3：11 位立即数只能表示到 2047，再大就要两条指令</figcaption>
</figure>

上图那 11 位立即数带来一个很具体的后果：**想把常数 100000 装进寄存器，一条指令办不到**。编译器要生成两条——先装高位再装低位。所以在 RISC 汇编里经常看到成对出现的「取高位、或低位」指令。

变址寻址的位数也同理。数组下标超过立即数范围时，编译器要先把偏移算进一个寄存器，再用寄存器间接。**这些都不是性能问题，是编码空间不够带来的指令条数增加**，而指令条数直接影响取指带宽和指令 Cache 的命中率。

反过来看变长指令（x86）的价值也在这里：常用指令只占 2 到 3 字节，同一段程序的代码体积通常比 RISC 小两到三成，指令 Cache 能装下更多——**这是 CISC 至今仍有优势的少数几处之一**。

## 常见坑

1. 把形式地址当有效地址
2. 相对寻址基准用错
3. 间接寻址少算访存次数
4. 忽略指令字长限制
5. 混淆基址与变址的用途

## 自测题

> [!QUESTION] 指令由哪两部分组成？
> 操作码与地址码；操作码指明操作类型，地址码指明操作数位置或形式地址。

> [!QUESTION] 寄存器寻址为什么最快？
> 操作数在寄存器中，不需要访存，而寄存器访问速度远高于主存。

> [!QUESTION] 变址寻址适合什么场景？
> 数组遍历：基址 A 固定，变址寄存器内容随下标变化。

> [!QUESTION] 相对寻址的基准是什么？
> 程序计数器 PC 的内容，通常指向当前指令之后的下一条指令。
