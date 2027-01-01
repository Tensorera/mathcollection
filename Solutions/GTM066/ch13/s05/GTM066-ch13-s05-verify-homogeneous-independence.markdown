# Section 13.5, Homogeneous polynomial independence verification

**Label:** Section 13.5, Homogeneous polynomial independence verification

**Source:** [Proof of the Smoothness Theorem, line 14](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch13-s05-proof-of-the-smoothness-theorem.tex#L14)

**Status:** Solved

Let $A=k[x_1,\ldots,x_r]$ and $J=(x_1,\ldots,x_r)$. Use $d$ for the homogeneous degree, to distinguish it from the number of variables. Suppose $P=\sum_{|\alpha|=d}c_\alpha x^\alpha$ lies in $J^{d+1}A_J$. By the localization criterion there exists $s\in A\setminus J$ with $sP\in J^{d+1}$. The constant coefficient $s_0=s(0)$ is nonzero. The degree-$d$ homogeneous part of $sP$ is therefore $s_0P$, whereas every member of $J^{d+1}$ has all homogeneous parts of degrees at most $d$ equal to zero. Thus $s_0P=0$, hence $P=0$. Independence of the monomials in the polynomial ring gives $c_\alpha=0$ for every $\alpha$.

In the local situation of line 14, the map $A_J\to k[G]_M$ is faithfully flat and the images of the $x_i$ generate $Mk[G]_M$. Thus $M^{d+1}k[G]_M=J^{d+1}k[G]_M$, and faithful flatness gives contraction $J^{d+1}k[G]_M\cap A_J=J^{d+1}A_J$. Any homogeneous relation of degree $d$ modulo $M^{d+1}$ therefore reduces to the polynomial-ring calculation just proved. Hence the degree-$d$ monomials in the chosen cotangent basis are independent in $M^d/M^{d+1}$. Translation taking the chosen rational point to the identity identifies the corresponding ideal powers and gives the same independence at the augmentation ideal.
