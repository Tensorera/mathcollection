# Theorem 1.23 (i)–(ii)

**Label:** Theorem 1.23 (i)–(ii)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch01-s07-mixing.tex#L273-L303)

Write $U=U_T$, take the inner product linear in its first argument, and put $D_j(f,g)=\langle U^jf,g\rangle-\langle f,1\rangle\langle1,g\rangle$. Since $U$ is an isometry, $|D_j(f,g)|\le2\|f\|_2\|g\|_2$. In particular,

```math
|D_j(f,g)-D_j(u,v)|\le2\|f-u\|_2\|g\|_2+2\|u\|_2\|g-v\|_2.
```

This bound is uniform in $j$.

**Part (i).** Ergodicity implies that the Cesàro averages of $U^jf$ converge in $L^2$ to the constant $\int f\,dm$ by the mean ergodic theorem, since the fixed space consists of constants. Taking inner products gives (2), which implies (3) by setting $g=f$. Conversely, apply (3) to $f=\chi_E$ for a set invariant modulo null sets. Every term of the average is $m(E)$, whereas the proposed limit is $m(E)^2$. Thus every invariant set has probability zero or one.

**Part (ii).** For indicators, (2) is precisely the definition of weak mixing. Starting with (1), finite linear combinations and the triangle inequality prove (2) for simple functions. The uniform estimate above and density of simple functions extend it to all pairs in $L^2$. Taking $g=f$ gives (3).

For each $j$, sesquilinearity gives the polarization identity

```math
4D_j(f,g)=\sum_{r=0}^3 i^r D_j(f+i^rg,f+i^rg).
```

Hence (3), the triangle inequality and Cesàro averaging imply (2). Taking indicators in (2) recovers (1). Finally $a_j=|D_j(f,f)|$ satisfies $0\le a_j\le2\|f\|_2^2$. Therefore $n^{-1}\sum a_j^2\le2\|f\|_2^2 n^{-1}\sum a_j$, while Cauchy–Schwarz gives $(n^{-1}\sum a_j)^2\le n^{-1}\sum a_j^2$. This proves equivalence of (3) and (4), completing both parts.
