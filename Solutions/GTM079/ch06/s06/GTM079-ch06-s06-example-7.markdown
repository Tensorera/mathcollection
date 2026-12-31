# §6.6 Examples (7)

**Label:** §6.6 Examples (7)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s06-examples.tex#L34)

For the all-ones matrix there is no restriction on adjacent symbols, giving the full bilateral shift of Example (5). For $A=I$ every symbol must equal its successor. There are exactly $k$ constant sequences and the transformation is the identity, so every probability on these points is invariant.

For a stochastic $P$ with $0\le p_{ij}\le a_{ij}$ and a stationary probability vector $p$, the stationary Markov law is shift invariant by the cylinder formula. Each event specifying a forbidden transition $i\to j$ at a given time has probability $p_ip_{ij}=0$. The complement of $X_A$ is the countable union of such events over times and forbidden pairs. Hence the law gives $X_A$ full mass and defines an invariant probability there.

For irreducible $A$, use Perron–Frobenius to choose $\lambda>0$, positive left and right eigenvectors satisfying $u^tA=\lambda u^t$ and $Av=\lambda v$, with $\sum_i u_iv_i=1$. Put $p_i=u_iv_i$ and $p_{ij}=a_{ij}v_j/(\lambda v_i)$. Then $p$ is a positive probability vector. The right eigenvector equation gives $\sum_jp_{ij}=1$, so the nonnegative entries are at most one and vanish wherever $a_{ij}=0$. The left eigenvector equation gives

$\sum_i p_ip_{ij}=\frac{v_j}{\lambda}\sum_i u_ia_{ij}=u_jv_j=p_j$.

Thus the constructed Markov law has the required support and invariance. Its mass on an admissible word $i_0\ldots i_r$ is $u_{i_0}v_{i_r}\lambda^{-r}$ by cancellation. In particular all nonempty cylinders have positive mass. In line 34 the left eigenvector equation needs $a_{ij}$ in place of $u_{ij}$ and the vector indices range from $0$ through $k-1$.
