# Chapter 3 · T.

**Label:** T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L190) · [Theorem 3.15](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L458)

**Status:** Solved

The image family $\{f(E):E\in\mathcal U\}$ has the finite intersection property, since the image of any finite intersection lies in the intersection of the images and is nonempty. Compactness gives an adherent point $y_0$. For every neighborhood $V$ of $y_0$, every $f(E)$ meets $V$, so every $E\in\mathcal U$ meets $f^{-1}(V)$. By [Problem S(i)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L183), $f^{-1}(V)\in\mathcal U$. This first argument actually holds for any mapping into a compact space.

For $X=\prod_\gamma Y_\gamma$ with compact factors, take an ultrafilter $\mathcal U$ on $X$. Apply the preceding assertion to each projection and choose the resulting points $y_\gamma$. Set $y=(y_\gamma)_\gamma$. Every basic neighborhood of $y$ is a finite intersection of inverse images of coordinate neighborhoods. Each belongs to $\mathcal U$, so their intersection does too. Every neighborhood of $y$ therefore meets every member of $\mathcal U$, making $y$ an adherent point. Problem S(ii) gives compactness. An empty factor makes the product empty and compact, while the empty product is a compact singleton.

If the factors are Hausdorff, distinct tuples differ in some coordinate. Disjoint neighborhoods of their entries in that factor pull back to disjoint neighborhoods in the product. This proves the full compact Hausdorff assertion of Tihonov's theorem.
