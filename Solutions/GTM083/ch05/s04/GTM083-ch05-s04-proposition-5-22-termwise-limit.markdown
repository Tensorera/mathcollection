# Proposition 5.22

**Label:** Proposition 5.22, details left to the reader

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s04-the-value-at-s-1.tex#L326)

## Solution

First suppose $p$ is odd. Choose positive multiples $n_r$ of $p-1$ tending to infinity ordinarily and to $1-s$ in $\mathbb Z_p$, using the Chinese remainder theorem. For fixed $i$ put $D_i(n)=\sum_{j=1}^i(-1)^{i-j}\binom ij j^n$. This is $i!$ times a Stirling number of the second kind, by counting surjections from an $n$-element set onto an $i$-element set. In particular it vanishes for $i>n$ and is divisible by $i!$ in every case.

Only $a$ prime to $f$ contributes. Write $d_a=v_p(\zeta^a-1)$. This is zero unless $f$ is a power of $p$, in which case the hypothesis $f\ne p$ gives $d_a\le1/(p(p-1))$. Uniformly in $r$,

$$v_p\left(\frac{D_i(n_r)}{i(\zeta^a-1)^i}\right)\ge v_p((i-1)!)-id_a\longrightarrow+\infty.$$

Indeed Legendre's formula gives $v_p((i-1)!)=i/(p-1)+O(\log i)$. Hence every tail is uniformly small by the ultrametric inequality. For fixed $j$, the limit of $j^{n_r}$ is zero when $p\mid j$ and $\langle j\rangle^{1-s}$ otherwise. Termwise passage to the limit now follows by first truncating the $i$-sum and then letting the truncation increase.

By interpolation $L_p(s,\chi)=-\lim_r B_{n_r,\chi}/n_r$, since the Euler factor tends to one and the Bernoulli quotients remain bounded by the estimate just proved. [Lemma 5.20](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s04-the-value-at-s-1.tex#L156) therefore gives

$$L_p(s,\chi)=\frac{\tau(\chi)}{f}\sum_{a=1}^{f-1}\overline\chi(a)\sum_{i\ge1}\frac{\sum_{1\le j\le i,\ p\nmid j}(-1)^{i-j}\binom ij\langle j\rangle^{1-s}}{i(\zeta^a-1)^i}.$$

For $p=2$ the same proof with even $n_r$ establishes this identity for $s\in1+2\mathbb Z_2$. For completeness, it extends to every $s\in\mathbb Z_2$ when $f\ne4$. Set $t=1-s$ and expand $\langle j\rangle^t=(1+(j^2-1))^{t/2}$ for odd $j$, using the binomial series. In the resulting inner difference the coefficient of $\binom{t/2}{k}$ is $C_{ik}=\sum_{j\text{ odd}}(-1)^{i-j}\binom ij(j^2-1)^k$. It has valuation at least $3k$. It also has valuation at least $v_2(i!)$, since it is the limit of the full differences of $j^{2^r}(j^2-1)^k$ as $r\to\infty$, each an integral combination of differences of monomials. The polynomial $\binom{t/2}{k}$ has all coefficients of valuation at least $-k-v_2(k!)\ge-2k$. Thus the coefficientwise valuation of the product is at least $\max(3k,v_2(i!))-2k\ge v_2(i!)/3$. For each fixed $i$ it also tends to infinity with $k$. When $f\ne4$, $d_a\le1/4$, so subtracting $v_2(i)+id_a$ still leaves a bound tending to infinity. The right side is consequently a convergent power series on the closed unit disk. The identity theorem extends equality from the odd $s$ to the entire disk.

## Source note

The leading minus sign in [Proposition 5.22](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch05-s04-the-value-at-s-1.tex#L313) conflicts with both Lemma 5.20 and interpolation. The corrected sign is positive. The stated argument also needs an exception at $p=2,f=4$ for the full disk. For instance take $s=0$ and $\zeta=\sqrt{-1}$. For odd $j$, $\langle j\rangle=j\sin(\pi j/2)$. The inner difference equals the coefficient of $\sqrt{-1}$ in $i\sqrt{-1}(\sqrt{-1}-1)^{i-1}$, where $i$ outside the radical denotes the summation index. For $i\equiv1\pmod4$ this has valuation $(i-1)/2$, whereas the denominator has valuation $i/2$. The terms fail to approach zero. Thus the individual infinite sums displayed in the proposition need not converge in that exceptional case.
