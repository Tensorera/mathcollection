# 17.2.2. Theorem. (i) A torsion-free subgroup of finite index.

**Label:** 17.2.2. Theorem. (i) A torsion-free subgroup of finite index.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L25)

**Status:** Solved

Induct on the length of a cyclic-factor central series. A cyclic group is either torsion-free or finite, and in the finite case its trivial subgroup suffices. Let $H$ be the largest proper term of a longer series, so $H\trianglelefteq G$ and $G/H$ is cyclic. The shorter series shows that $H$ is finitely generated and nilpotent. By induction choose a torsion-free normal subgroup $L\trianglelefteq H$ of finite index. Take $n=|H/L|$. Then every $h^n$ lies in $L$, so $K=H^n$ is torsion-free. It is characteristic in $H$ and hence normal in $G$.

The quotient $H/K$ is finitely generated, nilpotent and of exponent dividing $n$. Exercise 16.1.6 makes it finite. If $G/H$ is finite, $K$ is already the required subgroup.

Otherwise choose $aH$ generating the infinite cyclic group $G/H$ and put $U=\langle a\rangle K$. An element $a^jk\in U$ belongs to $H$ precisely when $j=0$, so $U\cap H=K$. A finite-order element of $U$ has trivial image in $G/H$ and thus lies in the torsion-free subgroup $K$. Hence $U$ is torsion-free. Also $G=HU$, giving $[G:U]=[H:K]<\infty$.

The core $\bigcap_{g\in G}U^g$ is normal and finite-index, being the kernel of the action on the finite coset set of $U$. It is torsion-free as a subgroup of $U$, completing the induction.
