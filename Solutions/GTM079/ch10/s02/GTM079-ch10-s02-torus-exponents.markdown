# §10.2 Lyapunov exponents of a torus automorphism

**Label:** §10.2 Lyapunov exponents of a torus automorphism

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s03-remarks.tex#L60)

Write the automorphism as $A(x+\mathbb Z^p)=Lx+\mathbb Z^p$ for $L\in GL_p(\mathbb Z)$. The quotient projection is locally a translation in suitable coordinates, so the derivative of $A$ in the standard trivialization is the same matrix $L$ at every point. Consequently $D(A^n)_xv=L^nv$.

Let $r_1<\cdots<r_s$ be the distinct eigenvalue moduli of $L$ and group the real generalized eigenspaces into spaces $E_i$ by these moduli. The constant-matrix argument of Remark (2) after Theorem 10.2 gives logarithmic rate $\log r_i$ on $V^{(i)}\setminus V^{(i-1)}$ with $V^{(i)}=\bigoplus_{j\leq i}E_j$. Thus the regular set is the whole torus, $s(x)=s$, $\lambda^{(i)}(x)=\log r_i$ and the fiber filtration is $\{x\}\times V^{(i)}$. The two-sided splitting is $\{x\}\times E_i$ since $L$ is invertible. The multiplicities are the dimensions of these real summands.
