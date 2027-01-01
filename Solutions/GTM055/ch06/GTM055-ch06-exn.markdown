# Chapter 6 · N.

**Label:** N.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L90-L94)

**Status:** Solved

Put $\mathcal H=\bigcup_{\xi<\Omega}\mathcal B^{(\xi)}$. Repetition of a single set in a constant sequence shows each stage is contained in its successor. Limit stages are unions of earlier stages, so transfinite induction gives an increasing family. Since the Borel sigma-algebra contains the open sets and is closed under both countable operations, every stage consists of Borel sets.

For $A_n\in\mathcal H$ choose countable stages containing them and take the supremum $\alpha$ of those stages. It is countable by [Problem 1W](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L209). All $A_n$ belong to stage $\alpha$. Among $\alpha+1,\alpha+2$ one successor performs countable intersections and one performs countable unions. Increasingness therefore puts both $\bigcap_n A_n$ and $\bigcup_n A_n$ in $\mathcal H$.

To prove complement closure, use transfinite induction on the stage of a set. Complements of open sets are closed, hence are $G_\delta$ by [Problem M](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L83). At a successor stage De Morgan's laws express the complement by one of the two countable operations on complements from earlier stages, already in $\mathcal H$. At a limit stage each member occurred earlier. Thus $\mathcal H$ is a sigma-algebra containing the open sets, proving equality with the Borel sigma-algebra. The dual construction follows identically starting with closed sets and using that open sets are $F_\sigma$.

Line 94 contains an apparent transcription defect in the subsequent historical remark. It compares $\mathcal B^{(\eta)}$ with $\mathcal B^{(5)}$ for every $\xi<\eta$, which is false for $\eta\le5$ by increasingness. The likely intended comparison is with $\mathcal B^{(\xi)}$. The generation assertion requested at line 90 does not require a strict-hierarchy theorem.
