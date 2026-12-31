# Chapter V, §5 — The logarithmic inverse

**Label:** Chapter V, §5, verification of the logarithmic inverse of the exponential

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch05-ex03-exercises.tex#L150)

**Status:** Solved

For odd $p$ and $v_p(y)\ge1$, the logarithm series converges since $v_p(y^j/j)\ge j-\log_p j\to\infty$, and its sum belongs to $p\mathbb Z_p$. In $\mathbb Q[[T]]$ put $L=\log(1+T)$ and $F=\exp L$. Formal differentiation gives $(1+T)F'=F$, $F(0)=1$, whence $(F/(1+T))'=0$ and $F=1+T$.

To justify evaluation, a term of total degree $d=j_1+\cdots+j_r$ in the expanded composition has valuation at least $d-v_p(r!)-\sum_i v_p(j_i)$. The bounds $v_p(r!)\le(r-1)/(p-1)$ and $v_p(j)\le(j-1)/(p-1)$ give at least $d-(d-1)/(p-1)$, tending to infinity. The first bound follows by summing the floors $\lfloor r/p^k\rfloor$ using base-$p$ digits, the second from $p^a\ge1+a(p-1)$. Each degree has finitely many terms, so regrouping is valid. Thus $\exp(\log(1+y))=1+y$, and injectivity of the exponential on $p\mathbb Z_p$ gives the inverse in both directions.
