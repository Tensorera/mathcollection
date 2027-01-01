# Lemma 16.39. — Successor recursion for addition

**Label:** Lemma 16.39.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L522)

**Status:** Solved

Write $e=\{1\}$. By 16.37, $\neg\Omega e$ and $se=e$.

If $\neg\Omega x$, addition with first argument $x$ always returns $x$. Thus $x+sy=x=s(x+y)$. If $\Omega x$ but $\neg\Omega y$, then $sy=y$ and no addition graph exists for these inputs, so both $x+sy$ and $x+y$ equal $e$. The identity follows from $se=e$.

Suppose $\Omega x$ and $\Omega y$. If $\sigma(x,y,z)$ holds, then 16.34 gives $\sigma(x,Uy,Uz)$. Since $\Omega z$, this means $x+sy=Uz=s(x+y)$. If no graph exists at $y$, no graph can exist at $Uy$ by 16.35. Both sums then equal $e$, again giving the identity. This proves the recursion throughout the domain.
