# Chapter 13 · H.

**Label:** H.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex03-problems.tex#L48)

**Status:** Solved

Keep $E$ complete and $F$ quasinormed, with $T$ continuous linear. For $a>0$, $R=\bigcup_{n\geq1}nT(E_{a/2})$ because $x/n\to0$. If $R$ is of second category in $F$, some member has closure with interior. Scaling back and taking differences shows $\overline{T(E_a)}$ contains a neighborhood of zero, since differences of vectors in $E_{a/2}$ lie in $E_a$ and subtraction is continuous.

Given a neighborhood $V$ of zero choose $E_\varepsilon\subset V$. For each $j\geq1$ choose $0<b_j\leq2^{-j}$ with $F_{b_j}\subset\overline{T(E_{\varepsilon2^{-j}})}$. For $|y|<b_1$ recursively select $|x_j|\leq\varepsilon2^{-j}$ so that $|y-\sum_{i=1}^jTx_i|<b_{j+1}$. Each selection is possible by the preceding closure inclusion applied to the current residual. Completeness of $E$ gives $x=\sum x_j\in E_\varepsilon$ and continuity gives $Tx=y$. Therefore $T(V)$ contains a neighborhood of zero. Translations prove openness. The range contains a neighborhood of zero, hence equals $F$ by scaling.

Finally the induced map $E/\ker T\to F$ is a continuous open linear bijection, since the quotient map is open and $T$ is open. The quotient by the closed kernel is complete. Indeed, from a Cauchy sequence of cosets extract a subsequence whose successive quotient distances are below $2^{-j}$, and choose successive representatives differing by quasinorm below $2^{-j}$. The representatives converge in $E$, giving a limit of the subsequence and then of the whole sequence of cosets. Completeness therefore transfers to $F$ by Problem 12V.
