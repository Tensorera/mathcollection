# 11.4.18 (factorization verification)

**Label:** 11.4.18 (factorization verification)

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s04-banach-algebras-and-their-applications.tex#L660-L688)

Take $B=L^1(\mathbb T)$ with normalized Haar measure, and $L=C(\mathbb T)$ or $L^p(\mathbb T)$ for $1\leq p<\infty$. Let $x\cdot f=x*f$. Bilinearity and associativity give (a) and (b), and Young's inequality gives (c) with $c=1$. For (d) use the Fejér kernels $K_N$, which have $L^1$ norm one. Translation continuity and concentration of $K_N$ at zero give

```math
\|K_N*f-f\|_L\leq\int K_N(t)\|T_tf-f\|_L\,dm(t)\longrightarrow0.
```

The same holds in $B$ for every $x_j$. One sufficiently large $N$ works for the finite list, so $d=1$. Hewitt gives $f=x*g$ with $\|x\|_1\leq1$, $\|g-f\|_L\leq\varepsilon$ and $g\in\overline{L^1*f}$. This closure equals the closed translate span by approximation of convolution by translates and of translates by translated Fejér kernels. For $C^k$ the argument also works by applying the approximation to each derivative. More generally it works on any Banach convolution module with isometric strongly continuous translations and the same integral action.

The cross-reference to Section 7.5 lies outside this volume. These specializations establish the indicated factorization mechanism, but the full list of results referred to there cannot be matched from the assigned source.
