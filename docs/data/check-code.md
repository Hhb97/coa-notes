---
level: 基础
tags: [奇偶校验, 海明码, CRC, 字符编码]
summary: 奇偶校验、海明码与 CRC 的检错纠错能力，以及 ASCII、Unicode 等字符编码的基本思路。
---

# 校验码与字符编码

> [!ABSTRACT] 一句话版本
> - 校验码通过增加冗余位发现（或纠正）传输与存储中的错误。
> - 奇偶校验只能检 1 位错；海明码可纠 1 位错；CRC 检错能力强，广泛用于网络与存储。
> - 字符编码解决「文字如何变成二进制」：ASCII → Unicode → UTF-8。

## 一、奇偶校验

在数据后加 1 位，使 1 的个数为奇数（奇校验）或偶数（偶校验）。

检错能力：能发现奇数位错误；偶数位错误检测不到。实现简单，常用于低要求场景。

<figure class="fig">
<svg viewBox="0 0 760 210" class="dg" role="img" aria-label="图 1：校验码的基本思路——用冗余换可靠">
<text class="ts" x="380" y="24" text-anchor="middle">冗余位是检错纠错的成本</text>
<rect class="b1" x="25" y="66" width="130" height="44" rx="9"/>
<rect class="b2" x="180" y="66" width="130" height="44" rx="9"/>
<rect class="b3" x="335" y="66" width="130" height="44" rx="9"/>
<rect class="b5" x="490" y="66" width="120" height="44" rx="9"/>
<rect class="b1" x="635" y="66" width="100" height="44" rx="9"/>
<line class="l" x1="155" y1="88" x2="180" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="310" y1="88" x2="335" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="465" y1="88" x2="490" y2="88" marker-end="url(#arr)"/>
<line class="l" x1="610" y1="88" x2="635" y2="88" marker-end="url(#arr)"/>
<text class="ts" x="90" y="79" text-anchor="middle" dominant-baseline="middle">原始数据</text>
<text class="ts" x="90" y="98" text-anchor="middle" dominant-baseline="middle">k 位</text>
<text class="ts" x="245" y="79" text-anchor="middle" dominant-baseline="middle">加冗余</text>
<text class="ts" x="245" y="98" text-anchor="middle" dominant-baseline="middle">奇偶/海明/CRC</text>
<text class="ts" x="400" y="79" text-anchor="middle" dominant-baseline="middle">传输/存储</text>
<text class="ts" x="400" y="98" text-anchor="middle" dominant-baseline="middle">可能出错</text>
<text class="ts" x="550" y="79" text-anchor="middle" dominant-baseline="middle">校验</text>
<text class="ts" x="550" y="98" text-anchor="middle" dominant-baseline="middle">检错/纠错</text>
<text class="ts" x="685" y="79" text-anchor="middle" dominant-baseline="middle">结果</text>
<text class="ts" x="685" y="98" text-anchor="middle" dominant-baseline="middle">接受/重传</text>
<rect class="bg" x="20" y="178" width="720" height="24" rx="7"/>
<text class="ts" x="380" y="190" text-anchor="middle" dominant-baseline="middle">奇偶检 1 位 · 海明纠 1 位 · CRC 强检错</text>
</svg>
<figcaption>图 1：校验码的基本思路——用冗余换可靠</figcaption>
</figure>

## 二、海明码

在 k 位数据中插入 r 位校验位，满足：`2^r ≥ k + r + 1`。

校验位放在 2ⁱ 位置（1、2、4、8…），每个校验位覆盖一组特定位置。

<figure class="fig">
<svg viewBox="0 0 760 240" class="dg" role="img" aria-label="图 2：海明码把校验位放在 2 的幂次位置上">
<text class="th" x="380" y="34" text-anchor="middle">海明码：校验位放在 2 的幂次位置</text>
<rect class="b4" x="50" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="77" y="88" text-anchor="middle" dominant-baseline="middle">P1</text>
<text class="ts" x="77" y="122" text-anchor="middle">1</text>
<rect class="b4" x="110" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="137" y="88" text-anchor="middle" dominant-baseline="middle">P2</text>
<text class="ts" x="137" y="122" text-anchor="middle">2</text>
<rect class="b2" x="170" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="197" y="88" text-anchor="middle" dominant-baseline="middle">D1</text>
<text class="ts" x="197" y="122" text-anchor="middle">3</text>
<rect class="b4" x="230" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="257" y="88" text-anchor="middle" dominant-baseline="middle">P4</text>
<text class="ts" x="257" y="122" text-anchor="middle">4</text>
<rect class="b2" x="290" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="317" y="88" text-anchor="middle" dominant-baseline="middle">D2</text>
<text class="ts" x="317" y="122" text-anchor="middle">5</text>
<rect class="b2" x="350" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="377" y="88" text-anchor="middle" dominant-baseline="middle">D3</text>
<text class="ts" x="377" y="122" text-anchor="middle">6</text>
<rect class="b2" x="410" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="437" y="88" text-anchor="middle" dominant-baseline="middle">D4</text>
<text class="ts" x="437" y="122" text-anchor="middle">7</text>
<rect class="b4" x="470" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="497" y="88" text-anchor="middle" dominant-baseline="middle">P8</text>
<text class="ts" x="497" y="122" text-anchor="middle">8</text>
<rect class="b2" x="530" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="557" y="88" text-anchor="middle" dominant-baseline="middle">D5</text>
<text class="ts" x="557" y="122" text-anchor="middle">9</text>
<rect class="b2" x="590" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="617" y="88" text-anchor="middle" dominant-baseline="middle">D6</text>
<text class="ts" x="617" y="122" text-anchor="middle">10</text>
<rect class="b2" x="650" y="70" width="55" height="36" rx="6"/>
<text class="tm" x="677" y="88" text-anchor="middle" dominant-baseline="middle">D7</text>
<text class="ts" x="677" y="122" text-anchor="middle">11</text>
<text class="ts" x="380" y="152" text-anchor="middle">P1 管 1,3,5,7,9,11　P2 管 2,3,6,7,10,11　P4 管 4,5,6,7　P8 管 8,9,10,11</text>
<rect class="bg" x="40" y="168" width="680" height="46" rx="9"/>
<text class="ts" x="380" y="186" text-anchor="middle" dominant-baseline="middle">校验位 P_k 负责：位置编号的二进制里第 k 位为 1 的那些位</text>
<text class="ts" x="380" y="206" text-anchor="middle" dominant-baseline="middle">所以出错时，把报错的校验位编号加起来，就是出错的位置</text>
</svg>
<figcaption>图 2：校验位的位置不是随便选的，它让"错在哪"能被直接算出来</figcaption>
</figure>

**位置为什么这么选，是整个海明码最值得想明白的一点。** 规则是：校验位 `P_k` 负责所有「位置编号的二进制里第 k 位为 1」的位。比如位置 7 = `0111`，它同时被 P1、P2、P4 覆盖。

这样安排之后，**出错位置可以被直接算出来**：把所有报错的校验位编号加起来就是错误位置。比如 P1 和 P4 报错而 P2 正常，说明出错位置是 `1 + 4 = 5`。不需要逐位比对，这就是校验位必须放在 2 的幂次位置的原因。

> [!TIP] 纠错一位，检错两位
> 常用海明码可纠正 1 位错误；增加一个总校验位可检测 2 位错误。

## 三、CRC

循环冗余校验把数据看作多项式，除以生成多项式 G(x)，把余数作为校验码。

接收端重新计算余数：为 0 则认为无错。

特点：检错能力强、实现简单（移位寄存器），广泛用于以太网、磁盘与压缩软件。

## 四、字符编码

| 编码 | 特点 |
| --- | --- |
| ASCII | 7 位，128 个字符 |
| GB2312/GBK | 中文扩展，兼容 ASCII |
| Unicode | 统一码点空间 |
| UTF-8 | 变长 1～4 字节，兼容 ASCII |

## 例子：海明码校验位数

```text
数据 8 位：k = 8
找 r 使 2^r ≥ 8 + r + 1
r=4: 16 ≥ 13 ✔

所以 8 位数据至少需要 4 位校验位，构成 12 位海明码。
```

## 深化：编码兼容很重要

- UTF-8 兼容 ASCII，是互联网主流编码。
- 乱码通常来自编码与解码方式不一致。
- 中文在不同编码下一个字符占 2～4 字节，计算长度时要明确编码。

> [!TIP] CRC 不是加密
> CRC 能检测随机错误，但不能防止恶意篡改；安全场景需要哈希或签名。

## 进阶：检错码与纠错码的取舍

纠错需要更多冗余与更复杂电路：

- 存储系统常用 ECC 内存，可纠 1 位、检 2 位；
- 网络协议多用 CRC 检测，出错重传而不是就地纠正；
- 深空通信用更强的纠错码，因为重传代价极高。

选择依据是「重传成本」与「冗余成本」的比较。

## 常见坑

1. 认为偶校验能检测所有错误
2. 海明码校验位随便放
3. 把 CRC 当加密
4. 混淆 Unicode 与 UTF-8
5. 默认所有中文占 2 字节

## 自测题

> [!QUESTION] 奇偶校验能检测什么错误？
> 能检测奇数位错误，无法检测偶数位错误。

> [!QUESTION] 海明码校验位数如何确定？
> 满足 2^r ≥ k + r + 1，其中 k 是数据位数、r 是校验位数。

> [!QUESTION] CRC 的原理是什么？
> 把数据多项式除以生成多项式，余数作为校验码；接收端重算余数为 0 则认为无错。

> [!QUESTION] Unicode 与 UTF-8 的关系是什么？
> Unicode 定义字符与码点，UTF-8 是码点的一种变长字节编码方式。
