# 4 PRIMES IN ARITHMETIC PROGRESSION: THE GENERAL MODULUS

**Label:** §4 — The two orthogonality relations

**Status:** Solved

[Source, line 128](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch01-s04-primes-in-arithmetic-progression-the-general-modulus.tex#L128)

For a nonprincipal character choose a unit $a$ with $\chi(a)\ne1$. Multiplication by $a$ permutes the units, so $\sum_{n\bmod q}\chi(n)=\chi(a)\sum_{n\bmod q}\chi(n)$ and the sum vanishes. For the principal character it equals $\phi(q)$.

For the dual sum a nonunit contributes zero for every character. Write a unit $n$ in cyclic coordinates $v_j$ of orders $d_j$. Then

$$\sum_{\chi\bmod q}\chi(n)=\prod_j\sum_{m=0}^{d_j-1}e^{2\pi imv_j/d_j}.$$

Each geometric sum is zero unless $v_j=0$ in its cyclic group, when it equals $d_j$. The product is therefore $\phi(q)$ exactly for $n\equiv1\pmod q$ and zero otherwise. The decomposition supplies the character separation needed in the second argument.
