# Chapter 13 · Lemma 13.1.

**Label:** Lemma 13.1.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L340-L364)

**Status:** Solved

Let $A=T(E_{\varepsilon/2})$. Since $x/n\to0$ for each $x$, surjectivity gives $F=\bigcup_{n\geq1}nA$. Baire's theorem and the homeomorphisms given by nonzero scalar multiplication imply that $\overline A$ contains a closed ball $w_0+F_\delta$ of positive radius. Choose $w\in A$ with $|w-w_0|<\delta/2$. Then $w+F_{\delta/2}\subset w_0+F_\delta$ by the triangle inequality. This proves the claimed perturbation with the new center in the image.

Translation in $F$ gives $F_{\delta/2}\subset\overline{A-w}\subset\overline{A-A}$. Every difference in $A-A$ is the image of a difference of two vectors of quasinorm at most $\varepsilon/2$, so it belongs to $T(E_\varepsilon)$. This proves the neighborhood assertion. The translation in this step acts on $F$, despite the reference to $E$ in the text.
