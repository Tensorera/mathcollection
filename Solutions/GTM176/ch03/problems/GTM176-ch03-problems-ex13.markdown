# GTM176 · Problem 3-13

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

Denote an element of $H_n$ by $A=\begin{pmatrix}1&x^T&z\cr 0&I&y\cr 0&0&1\end{pmatrix}$. Its inverse is $A^{-1}=\begin{pmatrix}1&-x^T&x^Ty-z\cr 0&I&-y\cr 0&0&1\end{pmatrix}$. The entries of the matrix of 1-forms $A^{-1}dA$ are left-invariant ($(BA)^{-1}d(BA)=A^{-1}dA$ for constant $B$):

```math
A^{-1}dA=\begin{pmatrix}0&dx^T&dz-x^Tdy\\0&0&dy\\0&0&0\end{pmatrix}.
```

So $\theta^i=dx^i$, $\theta^{n+i}=dy^i$ ($1\le i\le n$), $\theta^{2n+1}=dz-\sum_kx^kdy^k$ is a global coframe of left-invariant forms. By Lemma 3.10 the left-invariant metrics are exactly

```math
g=\sum_{\alpha,\beta=1}^{2n+1}h_{\alpha\beta}\,\theta^\alpha\theta^\beta
```

with an arbitrary constant symmetric positive definite matrix $(h_{\alpha\beta})$. Explicitly,

```math
g=\sum_{i,j}\big(a_{ij}dx^idx^j+2b_{ij}dx^idy^j+c_{ij}dy^idy^j\big)+2\sum_i(p_idx^i+q_idy^i)\Big(dz-\sum_kx^kdy^k\Big)+r\Big(dz-\sum_kx^kdy^k\Big)^2 ,
```

where $\begin{pmatrix}a&b&p\cr b^T&c&q\cr p^T&q^T&r\end{pmatrix}$ is symmetric positive definite.

**No bi-invariant metrics.** Let $X_1,Y_1,Z$ be the elements of the Lie algebra with a single entry $1$ at the places of $x^1$, $y^1$, $z$. As matrices $X_1Y_1=Z$, $Y_1X_1=0$, and $X_1^2=0$. For $\varphi_t=I+tX_1\in H_n$,

```math
\mathrm{Ad}(\varphi_t)Y_1=(I+tX_1)Y_1(I-tX_1)=Y_1+tZ .
```

The orbit $\lbrace Y_1+tZ\rbrace$ is unbounded, so $\mathrm{Ad}(H_n)$ does not have compact closure, and by Theorem 3.14 there is no bi-invariant metric. $\blacksquare$
