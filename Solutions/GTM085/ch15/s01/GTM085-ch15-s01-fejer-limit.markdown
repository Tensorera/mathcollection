# 15.1.4(a) ⇒ (b) (Fejér limit)

**Label:** 15.1.4(a) ⇒ (b) (Fejér limit)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L76-L110)

For $f\in L_E^\infty$, the Fejér means are $E$-spectral polynomials and satisfy $\|\sigma_Nf\|_\infty\leq\|f\|_\infty$. Applying the Sidon inequality with constant $B$ gives

```math
\sum_{n\in\mathbb Z}\left(1-\frac{|n|}{N+1}\right)_+|\widehat f(n)|\leq B\|f\|_\infty.
```

For every fixed $n$ the weights increase to one. Monotone convergence for counting measure gives $\sum_n|\widehat f(n)|\leq B\|f\|_\infty$. Alternatively the half-frequency bound in the text gives the same finiteness conclusion with constant $2B$ by increasing the finite frequency intervals to all of $\mathbb Z$. This proves (b), and restriction to continuous functions gives (c).
