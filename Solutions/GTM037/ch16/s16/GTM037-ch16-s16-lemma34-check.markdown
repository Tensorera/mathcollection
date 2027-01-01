# Lemma 16.34. — Extending the addition graph

**Label:** Lemma 16.34.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L474)

**Status:** Solved

Let $f$ witness $\sigma(x,y,z)$ and put $g=\operatorname{Op}(f,(Uy,Uz))$. By 16.20 both $Uy$ and $Uz$ satisfy $\Omega$. An $\Omega$-object cannot belong to itself, so $Uy\notin Uy$. The added input is therefore outside the old domain $Uy$. Consequently $g$ remains a function and has domain $U(Uy)$. It retains $(0,x)$ and has terminal pair $(Uy,Uz)$.

For a required recursion input $r\in Uy$, either $r\in y$, where the old graph already satisfies the recursion, or $r=y$, where its output is $z$ and the new pair gives precisely $(Ur,Uz)$. The new input $Uy$ itself is outside $Uy$ and creates no further requirement. Finally 16.30 preserves $Bg$ and $Dg$ under the adjunction. Thus $g$ witnesses $\sigma(x,Uy,Uz)$.
