# 15.5.4 (criterion for sets of type Λ(p))

**Label:** 15.5.4 (criterion for sets of type Λ(p))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L69-L142)

Use normalized circle measure $dm$. By 15.5.2, (a) is equivalent to $\|u\|_p\leq B\|u\|_1$ on $\mathbf T_E$. For $\mu\in\mathbf M_E$ apply this to $F_N*\mu$. Their $L^p$ norms are bounded by $B\|\mu\|$. Reflexivity gives a weakly convergent subsequence in $L^p$. Testing against continuous functions identifies its limit with $\mu$ because Fejér convolution converges weak-star to the original measure. This proves (b), which immediately gives (c). Conversely (c) implies $L_E^1=L_E^p$ by finite measure. The inverse mapping theorem applied to the identity from the latter Banach space to the former gives the polynomial inequality and (a).

For (a) implies (d), let $g\in L^{p'}$. The functional $u\mapsto\int u(-x)g(x)\,dm(x)$ on $L_E^1$ has norm at most $B\|g\|_{p'}$ by the extension of the polynomial inequality. Hahn–Banach and $L^1$ duality give a bounded representative $h$ of this functional under the same reflected pairing. Taking $u=e_n$ proves $\widehat h|E=\widehat g|E$. The reverse inclusion follows from finite measure.

For (d) implies (e), factor $g=f*g_1$ with $f\in L^1$ and $g_1\in L^{p'}$ by 7.5.1. Find $h_1\in L^\infty$ agreeing with $g_1$ in Fourier coefficients on $E$. Then $f*h_1$ is continuous by translation continuity in $L^1$ and agrees with $g$ on $E$ in Fourier coefficients. The opposite inclusion is automatic.

For (e) implies (a), the map taking $g\in L^{p'}$ to the coset of its continuous interpolants in $C/C_{\mathbb Z\setminus E}$ has closed graph, since all quotient coefficient evaluations on $E$ are continuous. Thus there is an interpolant $h$ with $\|h\|_\infty\leq C\|g\|_{p'}$. For $u\in\mathbf T_E$, $|\int u(-x)g(x)dm|=|\int u(-x)h(x)dm|\leq C\|u\|_1\|g\|_{p'}$. Duality gives (a).

Finally (e) implies (f) by Parseval. If $p>2$ and (f) holds, the restriction $L^{p'}\to\ell^2(E)$ has closed graph by coefficient continuity. Pairing this bounded operator with the coefficients of $u\in\mathbf T_E$ gives $\|u\|_p\leq C\|u\|_2$. Hence $E\in\Lambda(p)$.

**Source defects.** At line 96 the useful uniform estimate is in $L^p$. At line 142 the equality obtained from (f) is $\mathcal FL^{p'}|E=\mathcal FL^2|E$, since $p'<2$ and $L^2\subset L^{p'}$.
