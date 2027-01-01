# 7.4

**Label:** 7.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch07-s06-ex01-exercises.tex#L30)

## Solution

**(a)** In Theorem 7.10 take the second-kind character trivial and $s=0$. The argument of the series is zero. Theorem 5.11 therefore gives $f(0,\chi)=L_p(0,\chi)=-(1-(\chi\omega^{-1})(p))B_{1,\chi\omega^{-1}}$.

**(b)** For odd regular $p$ the relevant nontrivial even characters at the base of the cyclotomic tower are $\omega^i$, $2\le i\le p-3$ even. Theorem 5.12 gives $f(0,\omega^i)\equiv L_p(1-i,\omega^i)\equiv-B_i/i\not\equiv0\pmod p$. Thus each integral series is a unit and remains a unit at every $\zeta-1$ of positive valuation. Theorem 7.13 gives constant $p$-valuation of the relative class numbers, zero at the base by regularity. At two the product is empty and the base $\mathbb Q(i)$ has class number one. The rational initial field is harmless.

**(c)** If an odd character $\eta$ of $K$ satisfies $\eta(p)=1$, its conductor is prime to $p$, so it is of the first kind. The character $\theta=\eta\omega$ is even and nontrivial, and belongs to the set indexing the product of Exercise 7.3. By (a) its series has zero constant term. Thus $f(T,\theta)/2$ is divisible by $T$, so its distinguished polynomial has degree at least one. Distinct $\eta$ give distinct factors. The proof of Exercise 7.3 shows that these degrees add to $\lambda^-$ and that shifting the tower does not change $\lambda^-$. This proves the inequality.

**(d)** Let $K_0=\mathbb Q(\sqrt{-5})$. Its odd quadratic character $\eta$ has conductor 20 and $\eta(3)=1$. Thus $f(T,\eta\omega)/2$ is an integral multiple of $T$ in the coefficient ring. At level $n\ge1$ the product of the $\zeta-1$ factors over nonidentity $3^n$th roots has valuation $n$. The other factors are integral, and the unit-index quotient is a 3-adic unit. Exercise 7.3 therefore gives $v_3(h^-(K_n))\ge n$. Since the full class number is the product of the relative and real class numbers, $3\mid h(K_n)$ for every $n\ge1$.

## Source note

Part (d) should say $3\nmid h(K_0)$, since the stated class number is two. The tower used is the cyclotomic $\mathbb Z_3$-extension.
