# Chapter VI, §1, verification of the orthogonal group and its proper subgroup

**Label:** Chapter VI, §1, verification of the orthogonal group and its proper subgroup

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch01-cartesian-bases.tex#L82)

**Status:** Solved

If $P,Q$ are real orthogonal matrices, then $(PQ)(PQ)^t=PQQ^tP^t=I$. Also $P^{-1}=P^t$ is orthogonal, and the identity is orthogonal. Thus these matrices form a subgroup $O(n)$ of the invertible matrices.

Taking determinants in $PP^t=I$ gives $(\det P)^2=1$. The proper orthogonal group is the kernel of the determinant homomorphism $O(n)\to\{1,-1\}$, so it is normal. For $n\ge1$, the matrix $\operatorname{diag}(-1,1,\ldots,1)$ realizes $-1$, making the homomorphism onto. Its kernel therefore has index two. If dimension zero is allowed, the orthogonal group is trivial and the index is one.
