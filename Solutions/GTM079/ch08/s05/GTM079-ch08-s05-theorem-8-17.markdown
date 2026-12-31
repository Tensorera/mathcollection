# Theorem 8.17

**Label:** Theorem 8.17

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch08-s05-the-distribution-of-periodic-points.tex#L30-L62)

The assertion fails for irreducible matrices as defined in [§0.9](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch00-s09-perron-frobenius-theory.tex#L4). For $A=\begin{pmatrix}0&1\\1&0\end{pmatrix}$ the shift consists of two alternating sequences. Its entropy is zero, but $N_n=0$ for odd $n$ and $N_n=2$ for even $n$. Neither the asserted full logarithmic limit nor the full sequence of probabilities exists. Simplicity of the positive Perron eigenvalue does not exclude other eigenvalues of the same modulus.

Here is the corrected result. Let $d$ be the period of the irreducible graph, $\lambda$ its Perron root and $u,v$ positive left and right eigenvectors normalized by $uv=1$. Every length-$n$ closed path with distinguished starting position determines exactly one point fixed by $T^n$, so $N_n=\operatorname{tr}A^n$. The cyclic decomposition gives $N_n=0$ if $d\nmid n$. On each cyclic class the restriction of $A^d$ is primitive with Perron root $\lambda^d$. The inner product of the restrictions of $u,v$ to each class is $1/d$, since the eigenvector equations transfer this mass unchanged to the next class. Primitive Perron convergence therefore gives $N_n/\lambda^n\to d$ along multiples of $d$. Thus $n^{-1}\log N_n\to\log\lambda=h(T)$ along these indices.

For a cylinder specifying an admissible word $i_r,\ldots,i_s$, write $l=s-r$. The number of permitted completions to a periodic sequence is $(A^{n-l})_{i_si_r}$ when $n>l$. The same cyclic decomposition, applying a bounded residual power after powers of $A^d$, gives $(A^{n-l})_{i_si_r}/\lambda^{n-l}\to d v_{i_s}u_{i_r}$ along multiples of $d$. Dividing by $N_n$ gives $u_{i_r}v_{i_s}\lambda^{-l}$, precisely the Parry cylinder probability. Forbidden cylinders have probability zero throughout. Cylinder functions are uniformly dense in the continuous functions, so the probabilities converge weakly to the Parry law. For $d=1$ these statements hold along the entire sequence, identifying the missing aperiodicity hypothesis in the printed proof.
