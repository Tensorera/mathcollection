# Corollary 10.1.1

**Label:** Corollary 10.1.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s02-the-subadditive-ergodic-theorem-and-the-multiplicative-ergodic-theorem.tex#L60-L82)

Put $A_n(x)=A(T^{n-1}x)\cdots A(x)$. For a submultiplicative matrix norm, $A_{n+k}(x)=A_k(T^nx)A_n(x)$ gives $f_{n+k}\leq f_n+f_k\circ T^n$ for $f_n=\log\|A_n\|$, using $\log0=-\infty$. The functions are measurable, and $f_1^+$ is integrable by hypothesis. Theorem 10.1 gives the measurable invariant limit $\chi$, integrability of $\chi^+$ and both integral equalities, including a possible value $-\infty$.

The preceding sentence in the source allows any norm on the matrix space. Equivalence of finite-dimensional norms preserves the pointwise limit and the limit of normalized integrals, since the logarithmic discrepancy is bounded independently of $n$ whenever the product is nonzero, and zero products give $-\infty$ for both norms. Explicitly, choose an operator norm $N$ and $C\ge1$ with $C^{-1}N\le\|\cdot\|\le CN$. Then $(\log N(A))^+\le (\log\|A\|)^++\log C$, so the theorem applies to $N$. Integrating the two extended inequalities with additive error $\log C$ gives either two values $-\infty$ or finite normalized integrals within $(\log C)/n$ of each other. Thus the same $\chi$ works for both limits, including its invariance and positive-part bound.

The infimum equality need not survive. Take a one-point base, $A=1$ on $\mathbb R$ and matrix norm $\|a\|'=|a|/2$. Then $n^{-1}\log\|A^n\|'=-\log2/n$ tends to zero but its infimum is $-\log2$. Thus the full printed claim is false for arbitrary norms and holds for a submultiplicative norm, such as an induced operator norm.
