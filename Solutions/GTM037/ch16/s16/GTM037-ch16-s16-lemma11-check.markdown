# Lemma 16.11. — Adjunction preserves J

**Label:** Lemma 16.11.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L246)

**Status:** Solved

Assume $Jx$ and let $z=\operatorname{Op}(x,y)$. For $w\subseteq z$ and arbitrary $v$, first form $a=x\cap_x w$ and then $b=a\cap_x v$. Both are actual intersections because $Jx$ holds and $a\subseteq x$. Thus $b$ consists precisely of the points in $x,w,v$ simultaneously.

Every point of $w$ outside $x$ must equal $y$. If $y\notin w$ or $y\notin v$, the required intersection of $w$ and $v$ is $b$. If $y$ belongs to both, it is $\operatorname{Op}(b,y)$. The latter expression is valid even when $y\in b$. These constructions establish existence for every $w\subseteq z$ and $v$, proving $Jz$.
