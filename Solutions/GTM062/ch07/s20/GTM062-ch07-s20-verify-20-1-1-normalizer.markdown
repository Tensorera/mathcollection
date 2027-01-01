# 20.1.1. Theorem (P. Hall). The normalizer reduction.

**Label:** 20.1.1. Theorem (P. Hall). The normalizer reduction.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss01-hall-and-carter-subgroups.tex#L20)

**Status:** Solved

Let $\pi$ be the prime divisors of $k$, with $k>1$. Products of normal $\pi'$-subgroups remain normal $\pi'$-subgroups by the product order formula. Finiteness therefore supplies the largest such subgroup $D$, which contains the given minimal normal $p$-subgroup when $p\nmid k$. The quotient $G/D$ is nontrivial. A minimal normal subgroup $H/D$ is elementary abelian of order $q^s$. If $q\notin\pi$, then $H$ would be a larger normal $\pi'$-subgroup, impossible. Hence $q^s\mid k$.

For a Sylow $q$-subgroup $Q$ of $H$, the order of $D$ is prime to $q$, so $|Q|=q^s$ and $H=DQ$. Applying the Frattini lemma to $H\trianglelefteq G$ gives $G=HN_G(Q)=DN_G(Q)$. Thus $[G:N_G(Q)]=[D:D\cap N_G(Q)]$ is prime to $k$. It follows that $k$ divides $|N_G(Q)|$ and remains a Hall divisor there.

For a subgroup $B$ of order $k$, the index $[H:H\cap B]=[HB:B]$ divides $[G:B]$, which is prime to $k$. Accordingly $H\cap B$ contains the full $q$-part of $|H|$, while its order has no other prime divisor because $|H|=|D|q^s$. It is a Sylow $q$-subgroup of $H$. After conjugating this intersection to $Q$, the conjugate of $B$ lies in $N_G(Q)$ by normality of $H$. If the normalizer is proper, induction applies to it. If it is all of $G$, quotienting by $Q$ instead reduces the order and preserves the Hall argument.
