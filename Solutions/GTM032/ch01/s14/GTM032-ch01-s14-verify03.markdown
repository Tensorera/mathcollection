# Chapter I, §14 — Verification of (41)

**Label:** Chapter I, §14, verification of (41)

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch14-regular-representation-trace-and-norm.tex#L215)

**Status:** Solved

Put $B=M^{-1}\Lambda M$ in the simultaneously triangularized block form used in the text. Its $n\times n$ blocks $B_{ij}$ are commuting upper triangular matrices of size $h$. For $1\le k\le h$ put $C_k=((B_{ij})_{kk})_{i,j=1}^n$. Taking the $k$th diagonal entry is a ring homomorphism on upper triangular matrices, so the block determinant $\det_n B$ is upper triangular with diagonal entries $\det C_k$. Hence $\det(\det_n B)=\prod_k\det C_k$.

Reorder the ordinary row and column indices simultaneously from $(i,k)$ to $(k,i)$. The resulting matrix is block upper triangular with diagonal blocks $C_1,\ldots,C_h$, since entries with first internal index larger than the second vanish. Simultaneous permutation leaves the determinant unchanged, giving $\det B=\prod_k\det C_k$ as required. The duplicated outer determinant in the printed (41) is redundant. The meaningful identity compares the scalar determinant of the block determinant with the ordinary determinant of $B$.
