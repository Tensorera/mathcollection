# Chapter 12 · H.

**Label:** H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L73-L131)

**Status:** Solved

(i) Let $J_j:E_j\to E$ insert the vector in coordinate $j$ with zero elsewhere, and $P_i:F\to F_i$ select coordinate $i$. Both are linear contractions for the sum norms. Set $T_{ij}=P_iTJ_j$. These are linear with $\|T_{ij}\|\le\|T\|$. Since $(x_1,x_2)=J_1x_1+J_2x_2$, the output coordinates are $y_i=T_{i1}x_1+T_{i2}x_2$. Evaluation at each $J_jx$ proves uniqueness of every block.

(ii) Conversely the row formulas define a linear map and $\|Tx\|_1\le\sum_{j=1}^2(\sum_{i=1}^2\|T_{ij}\|)\|x_j\|\le\max_j(\sum_i\|T_{ij}\|)\|x\|_1$. Its blocks are recovered by insertion and projection. The collection of matrices is a vector space under coordinatewise operations since each block belongs to a vector space of operators. The extraction formula is linear in $T$ and the construction just given is its two-sided inverse. This proves the linear isomorphism.

(iii) The $i$th output of $ST$ is $\sum_k S_{ik}(\sum_jT_{kj}x_j)=\sum_j(\sum_k S_{ik}T_{kj})x_j$. Therefore the $(i,j)$ block is $S_{i1}T_{1j}+S_{i2}T_{2j}$, exactly (13), with composition in the indicated order.

(iv) When the input and output decompositions agree, this multiplication is closed and bilinear. Associativity follows either by the finite double sum or by the bijection carrying composition to multiplication. The diagonal identity blocks with zero off-diagonal blocks give the unit. Thus the bijection is an algebra isomorphism.

(v) For $n$ input and $m$ output factors use the same $T_{ij}=P_iTJ_j$. Then $y_i=\sum_{j=1}^nT_{ij}x_j$, $\|T_{ij}\|\le\|T\|$, and the reverse construction satisfies $\|T\|\le\max_{1\le j\le n}\sum_{i=1}^m\|T_{ij}\|$. These prove existence, uniqueness and the linear isomorphism for rectangular matrices. For a subsequent map $S$, the product blocks are $\sum_{k=1}^mS_{ik}T_{kj}$ by the same expansion. With identical domain and target decompositions this again gives a unital algebra isomorphism.
