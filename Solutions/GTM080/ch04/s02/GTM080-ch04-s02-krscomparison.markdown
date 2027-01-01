# 4.2.2

**Label:** 4.2.2 — why not Krull–Remak–Schmidt?

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch04-s03-linear-independence-and-rank.tex#L42-L52) · [Krull–Remak–Schmidt](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch03-s06-the-krull-remak-schmidt-theorem.tex#L6-L12)

Theorem 3.3.8 assumes both chain conditions on normal subgroups and compares finite Remak decompositions. In an abelian group every subgroup is normal. Theorem 4.2.2 permits infinite direct sums and groups failing either chain condition. For example $\mathbb Z$ has the descending chain $\mathbb Z>2\mathbb Z>4\mathbb Z>\cdots$, and $C_{p^\infty}$ has the ascending chain of its cyclic subgroups of orders $p,p^2,\ldots$. An infinite direct sum of copies of $C_p$ fails both conditions by adding or removing successive basis coordinates. Thus the hypotheses needed for Theorem 3.3.8 need not hold in Theorem 4.2.2.

**Source qualification.** At lines 44–50 the multiplicity of summands of order $p^{n+1}$ is the $\mathbb F_p$-dimension of $(p^nG\cap G[p])/(p^{n+1}G\cap G[p])$, rather than its underlying set cardinality. Each cyclic summand of that order contributes one dimension, larger cyclic summands contribute equally to numerator and denominator, and smaller summands contribute zero to both. Quasicyclic summands likewise cancel. For one $C_p$ summand at $n=0$ the dimension is one and the group cardinality is $p$.
