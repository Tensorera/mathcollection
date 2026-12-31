# Lemma 16.35. — Restricting the addition graph

**Label:** Lemma 16.35.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L480) · [Witness check](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L484)

**Status:** Solved

Let $f$ witness $\sigma(x,Uy,z)$. Then $\Omega y$ by 16.20. Its domain $U(Uy)$ contains $y$, so choose $w$ with $(y,w)\in f$. The recursion gives $(Uy,Uw)\in f$, and functionality with the terminal pair gives $z=Uw$. Since $\Omega z$, 16.20 gives $\Omega w$.

The actual difference $g=f\mathbin{\sim}\{(Uy,z)\}$ exists because $Bf$. It is a function with domain exactly $Uy$, since the deleted pair is the unique pair at the final input $Uy$ and $Uy\notin Uy$. The initial pair remains because $Uy\ne0$. The pair $(y,w)$ remains because $y\ne Uy$.

For any $r\in y$, the old recursion at $r$ requires an output at $Ur$. This pair is retained: if $Ur=Uy$, then $r=y$ by 16.21 applied to the $\Omega$-object $r$, contradicting $r\in y$ and regularity. Since $f=\operatorname{Op}(g,(Uy,z))$, the reverse implication of 16.30 gives $Bg\wedge Dg$. Thus $g$ witnesses $\sigma(x,y,w)$ and $z=Uw$ as required.
