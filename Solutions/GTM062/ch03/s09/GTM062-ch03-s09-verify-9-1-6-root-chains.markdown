# 9.1.6. Theorem. Root chains (i), (ii)

**Label:** 9.1.6. Theorem. Root chains (i), (ii)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch03-s09-divisible-abelian-groups.tex#L56)

**Status:** Solved

**(i)** Suppose $g_1$ has infinite order and $(n+1)g_{n+1}=g_n$. Then $n!g_n=g_1$, so every $g_n$ has infinite order. The cyclic subgroups are nested and their union is the subgroup they generate. Define $f:\mathbf Q\to\bigcup_n\langle g_n\rangle$ by $f(k/n!)=kg_n$. Every rational has such a representation. Replacing $n$ by $m\ge n$ multiplies the numerator by $m!/n!$, and $g_n=(m!/n!)g_m$, giving independence of the representation. Passing to a common factorial denominator proves additivity. The map is onto, and $kg_n=0$ forces $k=0$, proving injectivity.

**(ii)** If $g$ has finite order $d>1$ and $p\mid d$, then $a_1=(d/p)g$ has order $p$. With $pa_{n+1}=a_n$, induction gives $|a_n|=p^n$, since $p^{n+1}a_{n+1}=0$ and $p^na_{n+1}=p^{n-1}a_n\ne0$. Choose primitive $p^n$th roots $\varepsilon_n$ satisfying $\varepsilon_{n+1}^p=\varepsilon_n$. The maps $ka_n\mapsto\varepsilon_n^k$ are isomorphisms of cyclic groups and agree on their nested intersections. Their union identifies the generated subgroup with $\mathbf C_{p^\infty}$.
