---
level: 进阶
tags: [CISC, RISC, 指令集, 流水线]
summary: CISC 与 RISC 的设计哲学差异，以及为什么现代 x86 与 ARM 在微架构上互相借鉴。
---

# CISC 与 RISC

> [!ABSTRACT] 一句话版本
> - CISC 用复杂指令减少程序指令数，译码复杂；RISC 用简单指令与更多寄存器，便于流水线。
> - RISC 通常定长指令、load/store 架构、少量寻址方式；CISC 指令长度可变、寻址方式丰富。
> - 现代实现已趋同：x86 内部译码成微操作，ARM 也加入复杂扩展。

## 一、对比表

| 维度 | CISC | RISC |
| --- | --- | --- |
| 指令数 | 多而复杂 | 少而简单 |
| 指令长度 | 可变 | 定长（常见 32 位） |
| 访存 | 多数指令可访存 | 只有 load/store |
| 寄存器 | 较少 | 较多 |
| 硬件控制 | 微程序为主 | 硬布线为主 |
| 代码密度 | 高 | 较低（但 Thumb 等改善） |

<figure class="fig">
<svg viewBox="0 0 760 230" class="dg" role="img" aria-label="图 1：现代 x86 把 CISC 指令译码成微操作，再用 RISC 式流水线执行">
<text class="th" x="380" y="34" text-anchor="middle">现代 x86：外面 CISC，里面 RISC</text>
<rect class="b3" x="40" y="80" width="170" height="50" rx="9"/>
<text class="tb" x="125" y="96" text-anchor="middle" dominant-baseline="middle">CISC 指令</text>
<text class="ts" x="125" y="116" text-anchor="middle" dominant-baseline="middle">变长、复杂</text>
<line class="l" x1="210" y1="105" x2="250" y2="105" marker-end="url(#arr)"/>
<rect class="b5" x="250" y="80" width="180" height="50" rx="9"/>
<text class="tb" x="340" y="96" text-anchor="middle" dominant-baseline="middle">译码器</text>
<text class="ts" x="340" y="116" text-anchor="middle" dominant-baseline="middle">拆成微操作</text>
<line class="la" x1="430" y1="95" x2="470" y2="72" marker-end="url(#arr-a)"/>
<line class="la" x1="430" y1="105" x2="470" y2="110" marker-end="url(#arr-a)"/>
<line class="la" x1="430" y1="115" x2="470" y2="148" marker-end="url(#arr-a)"/>
<rect class="b2" x="470" y="56" width="130" height="32" rx="7"/>
<text class="ts" x="535" y="72" text-anchor="middle" dominant-baseline="middle">μop 1</text>
<rect class="b2" x="470" y="94" width="130" height="32" rx="7"/>
<text class="ts" x="535" y="110" text-anchor="middle" dominant-baseline="middle">μop 2</text>
<rect class="b2" x="470" y="132" width="130" height="32" rx="7"/>
<text class="ts" x="535" y="148" text-anchor="middle" dominant-baseline="middle">μop 3</text>
<line class="l" x1="600" y1="105" x2="630" y2="105" marker-end="url(#arr)"/>
<rect class="b1" x="630" y="80" width="110" height="50" rx="9"/>
<text class="ts" x="685" y="105" text-anchor="middle" dominant-baseline="middle">流水线执行</text>
<rect class="bg" x="40" y="176" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="194" text-anchor="middle" dominant-baseline="middle">所以「CISC 还是 RISC」在今天更多是指令集层面的区别</text>
<text class="ts" x="380" y="214" text-anchor="middle" dominant-baseline="middle">微架构上，x86 和 ARM 内部都是流水线化的 RISC 风格执行引擎</text>
</svg>
<figcaption>图 1：复杂指令被拆成简单微操作，流水线才跑得起来</figcaption>
</figure>

这张表描述的是**指令集层面**的差异。但现代 x86 在微架构上早就不是传统 CISC 了：取指之后先由译码器把一条复杂指令**拆成若干条微操作（μop）**，后端再用典型的 RISC 式流水线执行。

所以今天说"x86 是 CISC、ARM 是 RISC"，指的是**对外暴露的指令集**；两者内部的执行引擎长得相当像。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 2：现代 x86 把 CISC 指令翻译为 RISC 风格微操作">
<text class="ts" x="380" y="24" text-anchor="middle">ISA 影响软件，微架构决定实现</text>
<rect class="b1" x="25" y="66" width="150" height="44" rx="9"/>
<rect class="b2" x="195" y="66" width="150" height="44" rx="9"/>
<rect class="b3" x="365" y="66" width="150" height="44" rx="9"/>
<rect class="b5" x="535" y="66" width="200" height="44" rx="9"/>
<line class="l" x1="175" y1="88" x2="195" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="345" y1="88" x2="365" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="515" y1="88" x2="535" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="100" y="79" text-anchor="middle" dominant-baseline="middle">CISC</text>
<text class="ts" x="100" y="98" text-anchor="middle" dominant-baseline="middle">复杂指令/变长</text>
<text class="ts" x="270" y="79" text-anchor="middle" dominant-baseline="middle">微操作译码</text>
<text class="ts" x="270" y="98" text-anchor="middle" dominant-baseline="middle">x86 做法</text>
<text class="ts" x="440" y="79" text-anchor="middle" dominant-baseline="middle">RISC 风格</text>
<text class="ts" x="440" y="98" text-anchor="middle" dominant-baseline="middle">简单/定长</text>
<text class="ts" x="635" y="79" text-anchor="middle" dominant-baseline="middle">现代实现</text>
<text class="ts" x="635" y="98" text-anchor="middle" dominant-baseline="middle">超标量/乱序</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">CISC 重功能 · RISC 重规整 · 现代趋向融合</text>
</svg>
<figcaption>图 2：现代 x86 把 CISC 指令翻译为 RISC 风格微操作</figcaption>
</figure>

## 二、为什么 RISC 便于流水线

定长指令让取指与译码阶段规整；load/store 让访存集中在特定阶段；大量寄存器减少访存冲突。

这些特点降低了控制复杂度，为提高主频与深流水线创造条件。

## 三、现代融合

x86 把复杂指令译码为若干微操作（uops），后端按 RISC 风格执行；ARM 增加 SIMD、加密等复杂指令。

> [!NOTE] 别把 ISA 与微架构混为一谈
> x86 是 ISA，是否超标量、乱序执行是实现（微架构）问题。

## 四、考点提示

- 判断某种特征属于 CISC 还是 RISC；
- 解释 RISC 为什么适合流水线；
- 区分「指令条数少」与「程序执行快」。

## 例子：同一操作的对比

C 语句 `a[i] = a[i] + 1`，其中 `a` 的基址在寄存器、`i` 在寄存器：

**RISC（如 RISC-V）要四条：**

```text
slli  t0, i, 2        # i × 4，算字节偏移
add   t0, a, t0       # 基址 + 偏移
lw    t1, 0(t0)       # 取
addi  t1, t1, 1       # 加
sw    t1, 0(t0)       # 存
```

五条指令，每条 4 字节，共 20 字节。

**CISC（如 x86）一条就够：**

```text
add  dword [rax + rbx*4], 1
```

一条指令，约 4 字节。

| | RISC | CISC |
| --- | --- | --- |
| 指令条数 | 5 | 1 |
| 代码字节数 | 20 | 4 |
| 实际执行的微操作 | 5 | **约 4**（内部仍要拆） |
| 译码复杂度 | 低 | 高 |

**最关键的是第三行**：x86 那一条指令在芯片内部会被拆成「取地址、读内存、加、写内存」几个微操作，执行的工作量和 RISC 差不多。

所以「CISC 一条顶五条所以更快」是错的——**省下来的是代码体积和取指带宽，不是执行时间**。

## 深化：代码密度与性能

- CISC 单条指令功能强，程序 smaller，但单条指令周期可能多。
- RISC 单条简单，但指令数多；靠流水线与主频取胜。
- Thumb/压缩指令集是 RISC 提升代码密度的做法。

> [!TIP] 考试别走极端
> 不要说「RISC 一定比 CISC 快」；性能取决于实现与程序特征。

## 进阶：ISA 的生命周期

今天的 x86 处理器，内部其实是一台 RISC 机器：

<figure class="fig">
<svg viewBox="0 0 760 246" class="dg" role="img" aria-label="图 3：复杂指令在处理器内部被拆成多个微操作">
<text class="th" x="380" y="28" text-anchor="middle">复杂指令在芯片内部仍被拆成简单操作</text>
<rect class="b1" x="30" y="66" width="190" height="46" rx="8"/>
<text class="ts" x="125" y="84" text-anchor="middle" dominant-baseline="middle">一条复杂指令</text>
<text class="ts" x="125" y="102" text-anchor="middle" dominant-baseline="middle">内存加法，一步完成</text>
<line class="l" x1="220" y1="89" x2="238" y2="89" marker-end="url(#arr)"/>
<rect class="b3" x="240" y="66" width="190" height="46" rx="8"/>
<text class="ts" x="335" y="84" text-anchor="middle" dominant-baseline="middle">译码器拆解</text>
<text class="ts" x="335" y="102" text-anchor="middle" dominant-baseline="middle">拆成三到四个微操作</text>
<line class="l" x1="430" y1="89" x2="448" y2="89" marker-end="url(#arr)"/>
<rect class="b2" x="450" y="66" width="280" height="46" rx="8"/>
<text class="ts" x="590" y="84" text-anchor="middle" dominant-baseline="middle">读内存、相加、写回</text>
<text class="ts" x="590" y="102" text-anchor="middle" dominant-baseline="middle">各自进流水线乱序执行</text>
<text class="ta" x="380" y="144" text-anchor="middle">所以「CISC 慢、RISC 快」在今天基本不成立</text>
<rect class="bg" x="40" y="160" width="680" height="78" rx="9"/>
<text class="th" x="380" y="180" text-anchor="middle">真正还在的差别只有两条</text>
<text class="ts" x="380" y="204" text-anchor="middle">译码复杂度：变长指令的译码器更大、更耗电</text>
<text class="ts" x="380" y="226" text-anchor="middle">指令密度：同一段程序，复杂指令集的代码体积更小</text>
</svg>
<figcaption>图 3：指令集是对外的接口，内部实现早就跟它分家了</figcaption>
</figure>

**指令集是一份接口契约，不是实现。** 这句话的实际后果有三条：

- **老指令永远不能删。** 为了兼容三十年前的二进制程序，x86 至今保留着实模式和一堆没人用的指令。它们不占执行资源，但占译码器的面积和验证成本。
- **新能力靠扩展加。** SIMD 从 MMX 到 SSE 到 AVX-512，每一代都是往同一个 ISA 上贴新指令。所以判断一颗 CPU 能不能跑某个程序，看的不是架构名，是支持哪些扩展。
- **同一个 ISA 可以有完全不同的实现。** 同样是 x86，服务器核做宽发射大缓存，低功耗核做窄发射顺序执行——性能差十倍，但跑同一份二进制。

这也是 RISC-V 设计时特别强调「基础指令集极小 + 模块化扩展」的原因：**它想避免的正是 x86 那种「只能加不能减」的积累**。

## 常见坑

1. 把 ISA 与微架构混为一谈
2. 认为指令少一定执行快
3. 忽略现代 x86 的微操作译码
4. 认为 RISC 不能访存（应为只有 load/store 访存）
5. 把定长指令当作 RISC 唯一特征

## 自测题

> [!QUESTION] CISC 与 RISC 的核心差异是什么？
> CISC 指令复杂、变长、寻址方式多；RISC 指令简单、定长、load/store 架构、寄存器多。

> [!QUESTION] 为什么 RISC 便于流水线？
> 定长指令便于取指译码，load/store 让访存阶段规整，大量寄存器减少访存冲突。

> [!QUESTION] 现代 x86 如何结合两者？
> 把 CISC 指令译码为 RISC 风格微操作，后端用超标量、乱序等 RISC 式技术实现。

> [!QUESTION] 代码密度与指令数哪个更重要？
> 取决于场景；CISC 代码密度高，RISC 靠流水线与主频提升吞吐，现代通过压缩指令集折中。
