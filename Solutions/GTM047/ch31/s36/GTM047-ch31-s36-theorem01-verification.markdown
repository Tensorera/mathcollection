# Theorem 36.1 — approximation verification

**Label:** Theorem 36.1 — approximation verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch31-s36-the-hauptvermutung-tame-imbedding.tex#L8)

**Status:** Solved

Put $V=h(U)$, which is open by invariance of domain. Give $U,V$ locally finite rectilinear triangulations compatible with their ambient PL structures. Choose a proper compatible metric $\rho$ on $V$, possible for a second-countable locally compact metrizable manifold. We impose an additional tolerance so that the approximating map takes values in $V$, satisfies $\rho(f(x),h(x))<1$ and maps every component into its corresponding component. Such a strongly positive tolerance exists: cover $V$ by open sets lying in single components and of $\rho$-diameter less than one, take a locally finite refinement by metric balls with closures in those sets, and choose a continuous positive radius function subordinate to this cover. Pull it back by $h$ and take its minimum with the given $\phi$. Theorem 35.2 gives a PL embedding $f$ meeting those bounds.

If $C\subset V$ is compact, its closed $\rho$-unit neighborhood is compact. Thus $f^{-1}(C)$ is a closed subset of the compact inverse image of that neighborhood under $h$, so $f$ is proper into $V$. A proper map between these locally compact metric spaces is closed. Its image is also open by invariance of domain. It meets every component of $V$, because $h$ is onto $V$ and the component condition was imposed pointwise. Hence $f(U)=V$. The original $\phi$-bound was retained, which proves both requirements.
