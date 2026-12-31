# Chapter 18 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L164-L168)

**Status:** Solved

(i) Write $u_a(z)=1/(z-a)$ for $a\notin K$. The map $a\mapsto u_a$ is continuous into $C(K)$, since $\|u_a-u_b\|_K\le|a-b|/[d(a,K)d(b,K)]$. Hence $V$ is relatively closed by closedness of $P(K)$. For $a\in V$ and $|b-a|<d(a,K)$ the geometric series

$$u_b(z)=\sum_{n\ge0}(b-a)^nu_a(z)^{n+1}$$

converges uniformly on $K$. Its terms belong to $P(K)$, hence so does $u_b$. Thus $V$ is relatively open and each complementary component lies wholly inside or outside it. For $|a|>\max_K|z|$, $u_a(z)=-\sum_{n\ge0}z^n/a^{n+1}$ uniformly, proving membership of the unbounded component. The sign of this expansion is negative for the denominator $z-a$.

Apply the result to $\widehat K$, whose complement is the single unbounded component. Every rational function with poles off $\widehat K$ is a polynomial plus a finite sum of powers of these reciprocal functions by partial fractions. Therefore all such restrictions belong to $P(\widehat K)$, so $R(\widehat K)=P(\widehat K)$. In fact no pole inside a hole of the original $K$ can lie in $V$, since otherwise $(z-a)p_n(z)-1$ would approach zero on the hole boundary and contradict its value at $a$ by the maximum modulus principle.

(ii) Let $U$ be simply connected and $K\subset U$ compact. The connected spherical complement of $U$ contains infinity and is contained in the spherical complement of $K$, so it lies in the component containing infinity. Hence $\widehat K\subset U$. For analytic $f$ on $U$, the Cauchy-sum argument after Corollary 18.15 approximates $f$ uniformly on $\widehat K$ by rational functions with poles outside $\widehat K$. Part (i) then approximates these by polynomials there, hence on $K$. Choose an increasing compact exhaustion $K_n$ of $U$ whose interiors cover $U$, for example the sets in Proposition 18.16. Choose a polynomial with error below $1/n$ on each $K_n$. Every compact subset eventually lies in all $K_n$, proving compact-uniform polynomial approximation without using Runge's theorem itself.
