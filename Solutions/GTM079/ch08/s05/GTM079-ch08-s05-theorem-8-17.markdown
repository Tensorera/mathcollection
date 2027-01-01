# Theorem 8.17

**Label:** Theorem 8.17

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s05-the-distribution-of-periodic-points.tex#L30-L62)

The assertion fails for irreducible matrices as defined in [§0.9](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch00-s09-perron-frobenius-theory.tex#L4). For $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ the shift consists of two alternating sequences. Its entropy is zero, but $N_n=0$ for odd $n$ and $N_n=2$ for even $n$. Neither the asserted full logarithmic limit nor the full sequence of probabilities exists. Simplicity of the positive Perron eigenvalue does not exclude other eigenvalues of the same modulus.

Here is the corrected result. Let $d$ be the period of the irreducible graph, $\lambda$ its Perron root and $u,v$ positive left and right eigenvectors normalized by $uv=1$. Every length-$n$ closed path with distinguished starting position determines exactly one point fixed by $T^n$, so $N_n=\operatorname{tr}A^n$. The cyclic decomposition gives $N_n=0$ if $d\nmid n$. On each cyclic class the restriction of $A^d$ is primitive with Perron root $\lambda^d$. The inner product of the restrictions of $u,v$ to each class is $1/d$, since the eigenvector equations transfer this mass unchanged to the next class. Primitive Perron convergence therefore gives $N_n/\lambda^n\to d$ along multiples of $d$. Thus $n^{-1}\log N_n\to\log\lambda=h(T)$ along these indices.

For a cylinder specifying an admissible word $i_r,\ldots,i_s$, write $l=s-r$. The number of permitted completions to a periodic sequence is $(A^{n-l})_{i_si_r}$ when $n>l$. The same cyclic decomposition, applying a bounded residual power after powers of $A^d$, gives $(A^{n-l})_{i_si_r}/\lambda^{n-l}\to d v_{i_s}u_{i_r}$ along multiples of $d$. Dividing by $N_n$ gives $u_{i_r}v_{i_s}\lambda^{-l}$, precisely the Parry cylinder probability. Forbidden cylinders have probability zero throughout. Cylinder functions are uniformly dense in the continuous functions, so the probabilities converge weakly to the Parry law. For $d=1$ these statements hold along the full tail, identifying the missing aperiodicity hypothesis in the printed proof.

For detail on the matrix step, take $d$ to be the gcd of positive return lengths at a vertex. Paths to another vertex and back, with and without an intervening loop, show by subtraction that this gcd divides every return length there. Symmetry gives equality. Path lengths from a fixed origin to each vertex are consequently well defined modulo $d$ by appending a common path back. These residues give the classes, with edges advancing one step. All sufficiently large multiples of $d$ occur as returns at each vertex. Indeed finitely many lengths already have gcd $d$, and after division by $d$ their nonnegative sums fill every residue modulo the first generator (a finite submonoid of a group is a subgroup), hence contain all sufficiently large integers. Appending returns to fixed paths within each class proves primitivity. For $n-l=qd+b$, $0\le b<d$, Theorem 0.17 on the class of $i_s$ gives the normalized entry limit
$$
d v_{i_s}\sum_{j\text{ in that class}}u_j(A^b)_{ji_r}/\lambda^b
=d v_{i_s}u_{i_r},
$$
since only that class can reach $i_r$ in $b$ steps. Theorem 8.10 identifies the limiting law as the unique maximizer even for $d>1$. For $d=1$ the probabilities need only be defined eventually.
