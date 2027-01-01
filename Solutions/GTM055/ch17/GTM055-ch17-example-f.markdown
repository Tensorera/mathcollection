# Chapter 17 · Example F.

**Label:** Example F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L406-L430)

**Status:** Solved

Write $b=a+2\pi k+r$ with $0\le r<2\pi$. Translation through $2\pi k$ changes neither the function nor the integral. Split the remaining interval at $a+2\pi$ and move its final portion back by $2\pi$. The two pieces give the original period integral. Applying this first to $|f|$ establishes integrability on every period.

A periodic essentially bounded function lies in $L_\infty(\mathbb R)$ with essential supremum equal to that on one period, since countably many translates of a null set are null. For finite $p$, a positive period integral of $|f|^p$ repeats infinitely often on disjoint half-open periods and gives infinite integral over the line. Thus the intersection is zero modulo almost-everywhere equality.

The map $t\mapsto e^{it}$ carries Lebesgue measure on $[0,2\pi)$ to arc-length measure and has a Borel inverse there given by the chosen argument. Pullback therefore preserves all the stated norms, including the essential supremum. Every periodic measurable function descends using this argument map, and the two constructions are inverse on classes. This gives the onto isometry and completeness. Finally $\widehat{R_{e^{ih}}f}(t)=\hat f(t+h)$, so continuity of translations for finite $p$ follows from Example E. The occurrences of $\alpha$ in the endpoint formulas mean $\infty$.
