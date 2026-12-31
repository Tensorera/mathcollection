# Lemma 16.30. — Boolean operations and domains under adjunction

**Label:** Lemma 16.30.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L429)

**Status:** Solved

Put $t=\operatorname{Op}(x,y)$. Suppose $Bx\wedge Dx$. Then $Bt$ by 16.15. For arbitrary $z\subseteq t$, the set $r=x\cap_x z$ exists with its ordinary meaning because $Jx$. It is a subset of $x$, so $Dx$ supplies its domain $w$.

If $y\notin z$, then $z=r$. If $y\in z$ but does not code a pair, adjoining it cannot alter the domain, whose definition only recognizes ordered pairs. In both cases $w$ is the domain of $z$. If $y=(u,v)\in z$, the domain of $z$ is $\operatorname{Op}(w,u)$. The uniqueness of the first coordinate follows from 16.29. This construction also works if the pair already belonged to $r$. Hence $Dt$.

Conversely $x\subseteq t$, so $Bt$ implies $Bx$ by 16.13. Every subset of $x$ is a subset of $t$, so its domain exists by $Dt$. Thus $Dx$, proving the equivalence.
