# Chapter 7 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L57) · [Almost-everywhere convention](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L472)

**Status:** Solved

If $f$ is integrable over $E$, choose an integrable measurable representative there and extend it by zero outside $E$, calling the result $h_E$. For measurable $F\subseteq E$, the product $h_E\chi_F$ represents the restriction to $F$ extended by zero. It is integrable by domination by $|h_E|$. This also covers functions originally defined only almost everywhere on $E$.

The collection $\mathbf R$ contains $\varnothing$ and is downward closed among measurable sets. For $E,F\in\mathbf R$, the two integrable functions $h_E$ and $h_F\chi_{F\setminus E}$ have sum representing $f$ on $E\cup F$ and zero outside. Thus $E\cup F\in\mathbf R$, and $E\setminus F\in\mathbf R$ follows from downward closure. Hence $\mathbf R$ is a ring and indeed an ideal in $\mathbf S$.

For disjoint $E,F\in\mathbf R$, the sum $h_E+h_F$ represents the integral over the union. Linearity gives $v(E\cup F)=v(E)+v(F)$, and $v(\varnothing)=0$, proving finite additivity. If $f\ge0$ is integrable over $X$, all measurable sets belong to $\mathbf R$. For a disjoint sequence, the products with the indicators of its finite partial unions increase to the product with the union indicator. Monotone convergence gives countable additivity, and $v(X)<\infty$ gives a finite measure.
