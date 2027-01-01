# 10.4

**Label:** 10.4

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch10-s04-ex01-exercises.tex#L34)

## Solution

Write $2^a\Vert p-1$ and $2^b\Vert q-1$, with $a,b\ge2$. Let $P,Q$ be the maximal subfields of two-power degree of $\mathbb Q(\zeta_p)$ and $\mathbb Q(\zeta_q)$, respectively. They are cyclic of degrees $2^a,2^b$. Both are imaginary because complex conjugation survives passage to the two-primary quotient. We have $K_p^+=P^+$ and $K_{pq}^+=(PQ)^+$ by the Chinese remainder decomposition of the cyclotomic Galois group.

**(a)** Theorem 10.4(b) applies to $P$ and $P^+$ because their only possible finite ramified prime is $p$. Both class numbers are odd. Quadratic reciprocity gives $(q/p)=(p/q)=-1$. Thus Frobenius at $q$ acts nontrivially on the unique quadratic subfield $\mathbb Q(\sqrt p)$ of $P$. In a cyclic group of order $2^a$, the elements acting trivially on its quadratic subfield constitute the unique maximal subgroup. Hence this Frobenius generates the full group and its image also generates the group of $P^+$. Consequently $q$ has a unique prime in both $P$ and $K_p^+$.

**(b)** The extension $PQ/P$ is a Galois two-extension. The only finite prime of $P$ that can ramify is the unique prime above $q$, since $Q/\mathbb Q$ is unramified away from $q$ and unramifiedness persists under base change. There are no real places of $P$. Theorem 10.4(a) and the oddness of $h_P$ imply that $h_{PQ}$ is odd.

Finally $PQ/(PQ)^+$ is quadratic and ramified at the real places. It therefore has no nontrivial everywhere unramified subextension. Theorem 10.1 gives $h_{(PQ)^+}\mid h_{PQ}$. In particular $K_{pq}^+$ has odd class number.
