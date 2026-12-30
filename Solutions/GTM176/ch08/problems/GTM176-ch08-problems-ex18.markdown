# GTM176 · Problem 8-18

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

Let $v,w\in T_pM$ be orthonormal. By the Gauss equation (Theorem 8.13(d))

```math
\sec_M(v,w)=\sec_{\widetilde M}(v,w)+h(v,v)h(w,w)-h(v,w)^2 .
```

$-h$ is a positive semidefinite symmetric bilinear form, so by the Cauchy–Schwarz inequality for it $h(v,w)^2\le(-h(v,v))(-h(w,w))=h(v,v)h(w,w)$. So $\sec_M(v,w)\ge\sec_{\widetilde M}(v,w)\ge c$. $\blacksquare$
