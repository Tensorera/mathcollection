# 16.5.3(1)

**Label:** 16.5.3(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L42)

Assume $1<p\leq2$ and $\phi\in(p,p)$. Removing the zero coefficient changes the operator only by a bounded projection onto constants and leaves $\Phi$ unchanged. Assume therefore that $\phi(0)=0$. By 16.5.2 and multiplier duality, $\Phi=U_\phi\beta\in L^{p'}$.

For $f\in L^p$ let $G(x)=\int_0^x U_\phi f(y)\,dy$. This is periodic since $U_\phi f$ has mean zero. The continuous function $\Phi*f$ has distributional derivative $U_\phi f$, so it differs from $G$ by a constant. For any finite nonoverlapping interval family, put $S=\sum_k(T_{b_k}\Phi-T_{a_k}\Phi)$. Then

$$|(S*f)(0)|=\left|\sum_k[G(-b_k)-G(-a_k)]\right|\leq2\pi\|U_\phi f\|_1\leq2\pi\|\phi\|_{p,p}\|f\|_p.$$

Taking the supremum over the unit ball of $L^p$ in this reflected integral pairing gives $\|S\|_{p'}\leq2\pi\|\phi\|_{p,p}$. The bound is independent of the interval family, proving $\Phi\in V_{p'}$.

Line 38 calls the result Kunze–Stein, whereas the theorem heading at line 40 and the section title identify it as Kaczmarz–Stein.
