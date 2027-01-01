# Theorem 9.4

**Label:** Theorem 9.4

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s02-remarks.tex#L28-L110)

Parts (v) and (vii) omit logarithms. Literally they fail on a singleton with $f=1$, since both unlogged weights are $e^n$, whose quotient by $n$ diverges, whereas pressure is one. The following proves all eight formulas with those logarithms restored.

Let $L(\alpha)=\lim_n n^{-1}\log p_n(T,f,\alpha)$ from Lemma 9.3. Write $l^-(\alpha),l^+(\alpha)$ for the lower and upper limits of $n^{-1}\log q_n$. Set $\omega(t)=\sup_{d(x,y)\leq t}|f(x)-f(y)|$. If the mesh of $\alpha$ is at most $t$, oscillation on each join member and Theorem 9.2 give

$$P(T,f,t)\leq L(\alpha),\qquad L(\alpha)-\omega(t)\leq l^-(\alpha)\leq l^+(\alpha)\leq L(\alpha).$$

For an arbitrary open cover $\alpha$, choose $r>0$ so small that every closed radius-$r$ ball is contained in a cover member. The spanning construction gives $q_n(T,f,\alpha)\leq Q_n(T,f,r)$, hence $l^+(\alpha)\leq P(T,f)$. Thus, uniformly over all covers of mesh at most $t$,

$$P(T,f,t)-\omega(t)\leq l^-(\alpha)\leq l^+(\alpha)\leq L(\alpha)\leq P(T,f)+\omega(t).$$

Theorem 9.1 and $\omega(t)\to0$ now give (i), (iii) and (iv) on taking suprema over such covers. They give (ii) and corrected (v) on taking any sequence whose mesh tends to zero. The upper bound $l^+(\alpha)\leq P(T,f)$ for every cover, together with (iv), proves (vi). These arguments also work when pressure is infinite by the common lower bound.

For (vii) and (viii) let $\alpha_\varepsilon$ consist of all open radius-$2\varepsilon$ balls. Its mesh is at most $4\varepsilon$, and every closed radius-$\varepsilon$ ball is in one of its members. Thus

$$q_n(T,f,\alpha_\varepsilon)\leq Q_n(T,f,\varepsilon)\leq P_n(T,f,\varepsilon).$$

Taking normalized logarithmic lower limits gives a common lower bound $l^-(\alpha_\varepsilon)$ tending to $P(T,f)$. The corresponding upper limits for $Q_n$ and $P_n$ tend to pressure by Definition 9.3 and Theorem 9.1. Squeezing proves corrected (vii) and (viii).
