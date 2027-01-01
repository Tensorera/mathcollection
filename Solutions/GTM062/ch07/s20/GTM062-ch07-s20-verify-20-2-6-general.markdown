# 20.2.6. Theorem (Schur). (ii) General case.

**Label:** 20.2.6. Theorem (Schur). (ii) General case.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss02-on-the-complete-reducibility-of-representations.tex#L94)

**Status:** Solved

Suppose $G$ is a counterexample of least order, with $A\trianglelefteq G$, $|A|=k$, $[G:A]=l$ and $(k,l)=1$. The cases $A=1$ and $A=G$ are immediate. Any subgroup of order $l$ intersects $A$ trivially and has product with $A$ of order $kl$, so it suffices to find such a subgroup.

For a Sylow subgroup $P$ of $A$, the Frattini lemma gives $G=AN_G(P)$. Thus $A\cap N_G(P)$ is normal in $N_G(P)$ with index $l$ and order dividing $k$. If $N_G(P)<G$, induction produces a complement of order $l$ there, a contradiction. Every Sylow subgroup of $A$ is therefore normal in $G$, making $A$ nilpotent. In particular $A'<A$ because a nontrivial nilpotent group is soluble.

We claim that no nontrivial proper characteristic subgroup $D$ of $A$ exists. Otherwise $D\trianglelefteq G$ and $A/D$ is a normal Hall subgroup of the smaller group $G/D$ of index $l$. Induction gives a complement $C/D$ of order $l$. Then $|C|=|D|l<|G|$ and $D$ is a normal Hall subgroup of $C$. Induction again gives a subgroup of order $l$ in $C$, a contradiction.

Apply the claim to $A'$ to get $A'=1$. Thus $A$ is abelian. For a prime $p\mid k$, the $p$th-power map on $A$ has nontrivial kernel by Cauchy's theorem. Its image $A^p$ is therefore a proper characteristic subgroup and must be trivial. Hence $A$ is elementary abelian of exponent $p$, a case already proved in Part (i). This final contradiction establishes the theorem.
