# Conjugacy of complements of a normal Hall subgroup.

**Label:** Conjugacy of complements of a normal Hall subgroup.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss02-on-the-complete-reducibility-of-representations.tex#L98)

**Status:** Solved

Let $A\trianglelefteq G$ with $(|A|,|G/A|)=1$. At least one of $|A|$ and $|G/A|$ is odd, so the Feit–Thompson theorem makes at least one of these two groups soluble. We give the conjugacy argument in the two cases, using Schur's theorem for existence.

Suppose first that $A$ is soluble. Induct on $|G|$ and choose a minimal nontrivial normal subgroup $D$ of $G$ contained in $A$ when $A\ne1$. It is elementary abelian, since it is soluble and minimal normal. For complements $B,C$ of $A$, their images in $G/D$ complement $A/D$. Induction allows us to conjugate so that $DB=DC=L$. If $D<A$, then $L<G$ and induction in $L$ with normal Hall subgroup $D$ gives conjugacy. It remains to handle elementary abelian $A=D$.

Write $G=A\rtimes B$ in left-action notation with $A$ additive. The complement $C$ is the graph of a function $f:B\to A$ satisfying $f(xy)=f(x)+x f(y)$. Let $m=|B|$ and $u=m^{-1}\sum_{y\in B}f(y)$, where multiplication by $m$ is invertible on $A$ by coprimality. Summing the cocycle equation over $y$ yields $f(x)=u-xu$. Thus $C=(u,1)B(u,1)^{-1}$, proving conjugacy.

Now suppose $G/A$ is soluble and nontrivial. Choose a normal subgroup $L/A$ of prime index $q$ in $G/A$, possible by taking a maximal subgroup of the nontrivial abelianization. If $L>A$, induction in $L$ makes $B\cap L$ and $C\cap L$ conjugate, since both complement $A$ there. Arrange that both equal $D$. Then $B,C\le N_G(D)=N$, and $G=AN$ since $B$ maps onto $G/A$. If $N<G$, induction in $N$ with normal Hall subgroup $A\cap N$ gives the conclusion, since $N/(A\cap N)\cong G/A$ is soluble. If $N=G$, then $D$ is normal in $G$ and nontrivial. In $G/D$ the groups $B/D,C/D$ each have order $q$, the full $q$-part because $q\nmid|A|$. Sylow conjugacy and lifting give conjugacy of $B,C$. If $L=A$ from the outset, $B,C$ themselves are Sylow $q$-subgroups. The trivial quotient case is immediate. These arguments prove the supplementary assertion.
