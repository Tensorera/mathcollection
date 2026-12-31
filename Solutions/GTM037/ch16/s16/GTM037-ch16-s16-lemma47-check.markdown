# Lemma 16.47. — Successor recursion for multiplication

**Label:** Lemma 16.47.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L575)

**Status:** Solved

Set $e=\{1\}$. Lemma 16.37 gives $\neg\Omega e$, so $e+x=e$ for every $x$ by the final clause of addition.

**Case 1.** If $\neg\Omega x$, no multiplication graph with first input $x$ exists. Since $sy\ne0$ by 16.26, $x\cdot sy=e$. When $y=0$ we have $x\cdot y=0$, and $0+x=e$ because $\Omega0$ but $\neg\Omega x$ prevents an addition graph. When $y\ne0$ we have $x\cdot y=e$, so $x\cdot y+x=e$ as well.

**Case 2.** If $\Omega x$ and $\neg\Omega y$, then $sy=y$. Both multiplication expressions return $e$ because their second arguments do not satisfy $\Omega$. Hence $x\cdot sy=e=e+x=x\cdot y+x$.

**Case 3.** Suppose $\Omega x,\Omega y$ and no $\pi(x,y,z)$ exists. By 16.44 no $\pi(x,Uy,z)$ exists either. Consequently both products are $e$, and the equation follows from $e+x=e$.

**Case 4.** If $\pi(x,y,z)$ holds, then $sy=Uy$ and 16.43 gives $\pi(x,Uy,z+x)$. The definition of multiplication therefore gives $x\cdot sy=z+x=x\cdot y+x$. These cases exhaust the domain.
