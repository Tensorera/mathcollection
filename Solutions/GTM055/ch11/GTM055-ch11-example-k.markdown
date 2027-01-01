# Chapter 11 · Example K.

**Label:** Example K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-part-iibanach-spaces.tex#L449-L467)

**Status:** Solved

Write $h(t)=t/(1+t)$ and $Q([f])=\int h(|f|)\,d\mu$. The integral depends only on the class, is bounded by $\mu(X)$, and vanishes exactly when $f=0$ almost everywhere. Monotonicity of $h$ gives contraction for $|\lambda|\le1$. The scalar triangle inequality and subadditivity of $h$ give $Q([f+g])\le Q([f])+Q([g])$. If $\alpha_n\to0$, then $h(|\alpha_nf|)\to0$ pointwise and is dominated by the integrable constant one. Dominated convergence gives axiom (iv).

For $E_\varepsilon=\{|f-g|>\varepsilon\}$ the integrand is at least $\varepsilon/(1+\varepsilon)$ on $E_\varepsilon$, is at most one there, and is at most $\varepsilon$ on its complement. Therefore $\varepsilon\mu(E_\varepsilon)/(1+\varepsilon)\le Q([f-g])\le\mu(E_\varepsilon)+\varepsilon\mu(X\setminus E_\varepsilon)$. The lower bound proves convergence in measure from metric convergence. Conversely for a sequence converging in measure the upper bound gives limiting upper bound $\varepsilon\mu(X)$ for each positive $\varepsilon$. Letting it decrease to zero proves metric convergence.
