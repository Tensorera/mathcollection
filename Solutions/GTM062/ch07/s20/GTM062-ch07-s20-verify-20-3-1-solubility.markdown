# 20.3.1. Theorem (Huppert). Sufficiency.

**Label:** 20.3.1. Theorem (Huppert). Sufficiency.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss03-a-criterion-for-supersolubility.tex#L12)

**Status:** Solved

Exclude prime-power groups first, since a nontrivial finite $p$-group has a central subgroup of order $p$ and one can induct on the quotient. For the largest prime divisor $p$ choose a maximal subgroup containing a Sylow $p$-subgroup. Its prime index $d$ is different from $p$, hence smaller. The coset action has image in $S_d$, so its proper kernel contains every $p$-element. Choose a nontrivial minimal normal subgroup $M$ inside that kernel.

Let $q$ be the largest prime dividing $|M|$ and $Q\in\operatorname{Syl}_q(M)$. If $N_G(Q)<G$, take a maximal overgroup $H$ of this normalizer. Sylow conjugacy in $M$ gives $G=MN_G(Q)=MH$. Then $[M:M\cap H]=[G:H]$ is a prime dividing $[M:N_M(Q)]$, hence smaller than $q$. The kernel of this coset action of $M$ contains all its $q$-elements and is proper. The intersection of its $G$-conjugates still contains all these elements, contradicting minimality. Thus $Q$ is normal in $G$ and equals $M$. The quotient $G/M$ is supersoluble by induction, so $G$ is soluble. The initial reference to $G'$ can therefore be strengthened to $G$ itself. The Sylow conclusion requires normality, which follows from $N_G(Q)=G$.
