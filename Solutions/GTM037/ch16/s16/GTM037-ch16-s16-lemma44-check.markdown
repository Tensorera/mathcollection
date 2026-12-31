# Lemma 16.44. — Restricting the multiplication graph

**Label:** Lemma 16.44.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L552)

**Status:** Solved

Suppose $f$ witnesses $\pi(x,Uy,z)$. We have $\Omega y$ by 16.20. Since $y\in U(Uy)$, choose $w$ with $(y,w)\in f$. The recursion gives $(Uy,w+x)\in f$. The terminal pair $(Uy,z)$ and functionality imply $z=w+x$.

Form $g=f\mathbin{\sim}\{(Uy,z)\}$, an actual difference because $Bf$. The removed pair is the unique pair at its input, and $Uy\notin Uy$, so $g$ is a function of domain $Uy$. The initial pair remains since $Uy\ne0$, and $(y,w)$ remains since $y\ne Uy$.

For $r\in y$, an old recursion pair at $Ur$ cannot be the removed pair. Otherwise $Ur=Uy$, and 16.21 applied to the transitive non-self-member $r$ would give $r=y$, contrary to $r\in y$. Thus the recursion on all $r\in y$ is retained. Finally $f=\operatorname{Op}(g,(Uy,z))$ and 16.30 give $Bg\wedge Dg$. Therefore $g$ witnesses $\pi(x,y,w)$ and $z=w+x$, proving the existential conclusion.
