# Lemma 26.15, assertion (4) — Defining divisibility of intervals

**Label:** (4)

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L271)

**Status:** Solved

For $\gamma<\beta$ write $d=\beta-\gamma$, so $\gamma+d=\beta$. The interval $[\gamma,\beta)$ has a last point exactly when $d$ is a successor. A nonzero ordinal without a last point is a multiple of $\omega$ by division with finite remainder. This gives (1) and (2) and starts the induction.

Assume the test at level $m$ detects positive multiples of $\lambda=\omega^m$. The points it selects strictly between $\gamma$ and $\beta$ are precisely $\gamma+\lambda\eta$ for $0<\lambda\eta<d$. Write $d=\lambda q+r$, $r<\lambda$. If $r>0$, the selected points have a largest one when $q>0$ and are empty otherwise. If $r=0$ and $q$ is a successor, again there is either a largest selected point or none. In all these cases (3) fails. For $r=0$ and $q$ a nonzero limit, continuity of ordinal multiplication and addition makes the selected points strictly cofinal and nonempty. This is exactly $q=\omega\delta$ with $\delta>0$, or $d=\omega^{m+1}\delta$. The first conjunct of (3) excludes $\beta\le\gamma$, completing the induction.
