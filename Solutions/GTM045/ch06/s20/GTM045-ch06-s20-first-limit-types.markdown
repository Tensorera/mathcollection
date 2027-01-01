# 20.1 First limit theorems and limit laws. — extensions by convergence of types

**Label:** 20.1 First limit theorems and limit laws. — extensions by convergence of types

[Reader prompt](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch06-s20-degenerate-normal-and-poisson-types.tex#L105) · [First limit theorems](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch06-s20-degenerate-normal-and-poisson-types.tex#L63)

**Status:** Solved

For fixed $0<p<1$, $q=1-p$, put $T_n=(S_n-np)/\sqrt{npq}$. The first two theorems give $(S_n-np)/n\to0$ in probability and $T_n\Rightarrow N(0,1)$. Hence for $a_n\to a$ and $b_n\to b$ finite, $a_n+b_n(S_n-np)/n\to a$ in probability and $a_n+b_nT_n\Rightarrow N(a,b^2)$ by Slutsky. The latter conclusion holds also if only $|b_n|\to|b|$, since every subsequential limiting sign gives the same normal law. In the Poisson regime $np_n\to\lambda>0$, $a_n+b_nS_{nn}\Rightarrow a+bP_\lambda$ for $P_\lambda\sim\operatorname{Poisson}(\lambda)$, with transform $\exp(iua+\lambda(e^{iub}-1))$. Zero scale gives the degenerate law.

More precisely, write an arbitrary affine normalization $A_n+B_nS_n$ as $c_n+d_nT_n$ with $c_n=A_n+B_nnp$ and $d_n=B_n\sqrt{npq}$. A nondegenerate distributional limit exists exactly when $c_n\to a$ and $|d_n|\to d\in(0,\infty)$, and it is $N(a,d^2)$. Necessity follows from convergence of types, which bounds the intercepts and fixes the limiting absolute slope. All cluster intercepts give the same normal location and hence coincide. A finite point-mass limit at $a$ holds exactly when $c_n\to a,d_n\to0$. Indeed a tight affine normalization of a sequence tending to a nondegenerate law cannot have slopes unbounded along a subsequence: two separated intervals with positive limiting probabilities would then have images too far apart for tightness. Bounded slopes and tightness force bounded intercepts, and a nonzero cluster slope would yield a nondegenerate limit. This also proves the analogous degenerate assertion in the Poisson case.

For $A_n+B_nS_{nn}$ in the Poisson regime a nondegenerate limit exists exactly when $A_n\to a$ and $B_n\to b\ne0$. Convergence of types gives the absolute slope and relative compactness. Opposite limiting signs cannot give the same law because one affine Poisson support is bounded below and unbounded above, and the other the reverse. The intercept is then unique by the extreme endpoint of the support. Thus these are precisely the three indicated limit types under affine changes in the respective regimes.
