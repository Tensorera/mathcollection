# Chapter 14 · W.

**Label:** W.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L277-L279)

**Status:** Solved

(i) For $x_0\notin M$ set $a=\sup\{f(u):u\in M,u\leq x_0\}$ and $b=\inf\{f(v):v\in M,x_0\leq v\}$. Both bounding families are nonempty by cofinality and V(ii). Positivity implies $f(u)\leq f(v)$ for every such pair, so $a,b$ are finite and $a\leq b$. Choose $r\in[a,b]$ and define $g(y+tx_0)=f(y)+tr$. The representation is unique. If $y+tx_0\geq0$ and $t>0$, then $-y/t\leq x_0$, giving $r\geq-f(y)/t$. If $t<0$, then $x_0\leq y/(-t)$, giving $r\leq f(y)/(-t)$. Both imply $g(y+tx_0)\geq0$, and $t=0$ follows from positivity of $f$. Every larger domain containing $M$ remains cofinal. Unions of chains of positive extensions are positive extensions, so Zorn's lemma and the one-vector construction give an extension to all of $E$.

(ii) Treat bounded real sequences and bounded real functions on the half-line together. Write $S_s$ for translation by a nonnegative integer or real, respectively, $e$ for one, and $D$ for the span of all $h-S_sh$. For $d=\sum_{j=1}^k(h_j-S_{s_j}h_j)$ define the commuting averaging operators $A_{j,N}=N^{-1}\sum_{m=0}^{N-1}S_{ms_j}$. Their product $A_N$ preserves constants, positivity and the sup-norm bound. Telescoping gives $\|A_Nd\|_\infty\leq2\sum_j\|h_j\|_\infty/N$. Thus if $ce+d\geq0$, applying $A_N$ and passing to the limit gives $c\geq0$. In particular the formula $g(ce+d)=c$ is well defined and positive on $\mathbb Re+D$, which is cofinal since it contains the constants.

Use (i) to extend $g$ positively. The extension $\Phi$ fixes constants and kills every translation difference, hence is translation invariant. Applying positivity to the translated function bounded between its tail infimum and supremum proves $\liminf h\leq\Phi(h)\leq\limsup h$, agreement with limits and norm one. In the sequence case, for every finite shift average $A$ we have $\Phi(x)=\Phi(Ax)\leq\sup_n(Ax)_n$, proving domination by $p_0$. The alternative formula for $p_0$ follows by translating $A$ arbitrarily far and taking tail suprema. Positive homogeneity follows directly, and subadditivity follows from $\sup AB(x+y)\leq\sup Ax+\sup By$ for commuting shift averages. These give the results of J and M without using the dominated extension theorem.
