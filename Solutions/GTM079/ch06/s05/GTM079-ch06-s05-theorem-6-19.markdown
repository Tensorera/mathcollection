# Theorem 6.19

**Label:** Theorem 6.19

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s05-unique-ergodicity.tex#L58-L128)

Write $A_nf(x)=n^{-1}\sum_{i=0}^{n-1}f(T^ix)$.

(i) implies (ii) because uniform convergence implies pointwise convergence with the same constant.

(ii) implies (iii). Let $k(f)$ be the constant pointwise limit. Taking limits at a fixed point shows linearity, positivity, $k(1)=1$ and $|k(f)|\le\|f\|_\infty$. Riesz representation gives a Borel probability $\mu$ with $k(f)=\int f\,d\mu$. Since $A_n(f\circ T)-A_nf=(f\circ T^n-f)/n$, whose norm tends to zero, $k(f\circ T)=k(f)$. Theorem 6.8 gives invariance. This proves the stated convergence for every $x$ and $f$.

(iii) implies (iv). For any invariant probability $\nu$, invariance gives $\int A_nf\,d\nu=\int f\,d\nu$. The averages are bounded by $\|f\|_\infty$ and converge everywhere to $\int f\,d\mu$. Dominated convergence therefore gives $\int f\,d\nu=\int f\,d\mu$ for every continuous $f$. Theorem 6.2 implies $\nu=\mu$.

(iv) implies (i). Let $\mu$ be the sole invariant probability. If uniform convergence to $\int f\,d\mu$ fails, there are $\epsilon>0$, integers $n_j\to\infty$ and points $x_j$ with $|A_{n_j}f(x_j)-\int f\,d\mu|\ge\epsilon$. Set $\nu_j=n_j^{-1}\sum_{i<n_j}\delta_{T^ix_j}$. Compactness gives a weak* convergent subsequence. For every continuous $g$, $|\int(g\circ T-g)\,d\nu_j|\le2\|g\|_\infty/n_j$, so its limit is invariant. It must be $\mu$, contradicting the displayed separation when tested on $f$. Thus the convergence is uniform. The argument uses varying starting points, which is why almost-everywhere convergence alone would not suffice.
