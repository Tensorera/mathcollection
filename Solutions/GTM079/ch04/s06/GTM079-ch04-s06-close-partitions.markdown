# Lemma 4.15

**Label:** Lemma 4.15

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s06-some-methods-for-calculating-h-t.tex#L10-L18)

Let $U,V$ be the cell labels of $\xi,\eta$ respectively. Their disagreement probability is $p=m(U\ne V)=\tfrac12\sum_{i=1}^r m(A_i\triangle C_i)$, since each disagreement contributes once for the departed label and once for the entered label. Write $E=\chi_{\{U\ne V\}}$ and $b(p)=-p\log p-(1-p)\log(1-p)$.

If $r=1$, both conditional entropies vanish. Suppose $r\ge2$. Given $V$ and $E=0$, $U$ is determined. Given $V$ and $E=1$, $U$ has at most $r-1$ possible values. The conditional chain rule gives

```math
H(U\mid V)=H(E\mid V)+H(U\mid E,V)\le b(p)+p\log(r-1).
```

Here $E$ is determined by $(U,V)$, and conditioning cannot increase entropy. The same bound holds after interchanging $U,V$. Consequently $d(\xi,\eta)\le2b(p)+2p\log(r-1)$. The right side is continuous at zero with value zero. Choose $\delta>0$ such that it is less than $\varepsilon$ whenever $0\le p<\delta/2$. The required implication follows, with $\delta$ depending only on $r$ and $\varepsilon$.
