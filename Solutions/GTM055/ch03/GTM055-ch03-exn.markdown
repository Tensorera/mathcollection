# Chapter 3 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L120-L144) · [Regularity convention](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L281)

**Status:** Solved

**(i)** If the neighborhood condition holds and $x_\lambda\to x_0$ in $A$, every neighborhood $W$ of $y_0$ has a corresponding neighborhood $V$ of $x_0$ with $f(A\cap V)\subseteq W$. Eventually $x_\lambda\in V$, so eventually $f(x_\lambda)\in W$. Conversely if the condition fails, fix a neighborhood $W$ witnessing failure and for every neighborhood $V$ of $x_0$ choose $x_V\in A\cap V$ with $f(x_V)\notin W$. Under reverse inclusion this net tends to $x_0$, contradicting the image-net condition.

**(ii)** Regularity in the book includes Hausdorffness, so the limit is unique. Indeed two disjoint target neighborhoods of distinct possible limits would yield two source neighborhoods whose intersection meets $A$ since the point lies in $\overline A$, an impossibility.

Fix $x\in\widetilde A$ and a neighborhood $W$ of $\widetilde f(x)$. Regularity supplies an open $O$ with $\widetilde f(x)\in O\subseteq\overline O\subseteq W$. Choose an open neighborhood $V$ of $x$ with $f(A\cap V)\subseteq O$. For $z\in V\cap\widetilde A$, every neighborhood $H$ of $\widetilde f(z)$ contains $f(A\cap V_z)$ for some neighborhood $V_z$ of $z$. Since $z\in\overline A$, the set $A\cap V_z\cap V$ is nonempty. Thus $H$ meets $O$ and $\widetilde f(z)\in\overline O\subseteq W$. This proves continuity on $\widetilde A$.

If $f$ is continuous on $A$, its relative continuity at $x\in A$ gives the defining limit with value $f(x)$, so $A\subseteq\widetilde A$ and the new map extends $f$. Conversely any such limit at a point of $A$ must equal $f(x)$ by the constant net and Hausdorff uniqueness, and the defining condition then is relative continuity. The printed discussion at lines 134–138 presupposes uniqueness if read outside the regular-space hypothesis. For a non-Hausdorff indiscrete target a constant map can converge to multiple target points.
