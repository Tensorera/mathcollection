# 7.

**Label:** 7.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex02-exercises.tex#L45-L50)

(a) The difference of elements killed by $p^a$ and $p^b$ is killed by $p^{\max(a,b)}$. Thus $G(p)$ is a $p$-subgroup. Every $p$-subgroup consists of elements of $p$-power order and lies in $G(p)$, making this the unique maximum one.

(b) For a nonzero $x\in G$ write its finite order as $n=\prod_{i=1}^r p_i^{a_i}$ and put $N_i=n/p_i^{a_i}$. The $N_i$ have greatest common divisor one, so integers $u_i$ satisfy $\sum_i u_iN_i=1$. Then $x=\sum_i u_iN_ix$ and the $i$th term is killed by $p_i^{a_i}$. This proves generation by the primary subgroups.

For directness suppose $\sum_i x_i=0$ with finitely many distinct primes $p_i$ and $p_i^{b_i}x_i=0$. Fix $j$ and multiply the relation by $M_j=\prod_{i\ne j}p_i^{b_i}$. It follows that $M_jx_j=0$. Since $M_j$ is coprime to $p_j^{b_j}$, Bézout's identity gives $x_j=0$. This holds for every $j$, so $G=\bigoplus_pG(p)$.

(c) An isomorphism preserves orders and therefore restricts to an isomorphism on each corresponding primary subgroup. Conversely, given isomorphisms $G(p)\to H(p)$ for all primes, their direct sum is an isomorphism by (b), with inverse the direct sum of their inverses.
