# Section 5.0.5, Gauss lemma verification

**Label:** Section 5.0.5, Gauss lemma verification

[Source](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch05-ss05-the-geometric-energy-function.tex#L31) · [Gauss lemma](../../../../ConvertedLatex%28EN%29/GTM048/chapters/ch05-ss03-the-gauss-lemma.tex#L3)

**Status:** Solved

Put $V(v)=\phi_x(\eta(v))$ and $\sigma(u,v)=\exp_x(uV(v))$. The star-shaped normal domain contains every segment $uV(v)$ for $0\le u\le1$. Shrinking the parameter interval inside the domain of the smooth curve $\eta$ if needed, smoothness of the inverse exponential and exponential gives a smooth variation extending past the rectangle. Each $u$-curve is an affinely parametrized geodesic with initial velocity $V(v)$.

Metric compatibility gives $g(T_1,T_1)=g_x(V(v),V(v))=\Phi_x(\eta(v))=\Phi_x(z)$ because $\eta$ stays on the level hypersurface. The speed is thus constant on the rectangle, including in the null case. The identities $\sigma(0,v)=x$, $\sigma(1,v)=\eta(v)$ and $\sigma(u,0)=\gamma(u)$ give $T_2(0,0)=0$, $T_2(1,0)=W$ and $T_1(1,0)=\gamma_*1$.

The stated Gauss lemma uses $a>0$, whereas this rectangle begins at zero. Translating the first parameter to $[1,2]$ preserves all derivatives and hypotheses. The lemma now gives $g(\gamma_*1,W)=0$ as required.
