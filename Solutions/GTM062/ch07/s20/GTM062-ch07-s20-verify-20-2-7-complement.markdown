# 20.2.7. Lemma. Constructing a complement from irreducible summands.

**Label:** 20.2.7. Lemma. Constructing a complement from irreducible summands.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss02-on-the-complete-reducibility-of-representations.tex#L114)

**Status:** Solved

Suppose $V=\bigoplus_{j=1}^rU_j$ with each $U_j$ irreducible and invariant. For an invariant subspace $U$ choose a maximal subset $I$ of the finite index set such that $U\cap W=0$, where $W=\bigoplus_{i\in I}U_i$. Such a subset exists because the empty set qualifies. The sum $U+W$ is invariant and direct.

If $V\ne U+W$, some summand $U_j$ is not contained in $U+W$, since all summands together span $V$. The intersection $U_j\cap(U+W)$ is invariant in $U_j$ and proper, hence zero by irreducibility. Necessarily $j\notin I$.

If $u\in U\cap(W+U_j)$, write $u=w+z$ with $w\in W$, $z\in U_j$. Then $z=u-w\in U_j\cap(U+W)=0$, so $u=w\in U\cap W=0$. Thus $I\cup\{j\}$ would also qualify, contradicting maximality. Therefore $V=U\oplus W$, proving complete reducibility. The lowercase $v$ in the source's comparison with $U\oplus W$ should be the space $V$.
