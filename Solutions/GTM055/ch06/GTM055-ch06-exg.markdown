# Chapter 6 · G.

**Label:** G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L47) · [Problem 1W](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L209)

**Status:** Solved

Adjoining $\varnothing$ to the generators does not change their generated sigma-ring. Each stage contains $\varnothing$, and $E=E\setminus\varnothing$ shows that every stage is contained in its successor. The limit-stage definition and transfinite induction therefore make all stages increasing. Another transfinite induction gives $\mathcal C^{(\xi)}\subseteq\mathbf S(\mathcal C)$, since differences, countable unions and unions of earlier collections introduce no elements outside that sigma-ring.

Set $\mathcal H=\bigcup_{\xi<\Omega}\mathcal C^{(\xi)}$. For $E_n\in\mathcal H$ choose countable ordinals $\xi_n$ with $E_n\in\mathcal C^{(\xi_n)}$. Their supremum $\alpha$ is countable by Problem 1W. All $E_n$ lie in $\mathcal C^{(\alpha)}$, so $\bigcup_n(E_n\setminus\varnothing)$ belongs to $\mathcal C^{(\alpha+1)}$. Likewise any two members lie together at some countable stage and their difference belongs to its successor. Thus $\mathcal H$ is a sigma-ring containing the generators. Minimality and the earlier inclusion give $\mathcal H=\mathbf S(\mathcal C)$.
