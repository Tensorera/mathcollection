# Chapter 4 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L125)

**Status:** Solved

The closures $\overline A,\overline B$ are complete, since a Cauchy sequence in a closed subset of a complete space converges in the ambient space and its limit belongs to the subset. Both $\psi$ and its inverse are uniformly continuous. By [Problem H](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L120) they extend continuously between the two closures. The composites agree with the identity on dense sets and therefore everywhere. For $a_n\to x$ and $a'_n\to x'$ in $A$, continuity of distance gives

```math
d_Y(\widetilde\psi(x),\widetilde\psi(x'))=\lim_n d_Y(\psi(a_n),\psi(a'_n))=\lim_n d_X(a_n,a'_n)=d_X(x,x').
```

Thus the extension is an onto isometry, unique by density.

Applying this result to the identity between the two dense copies of $X$ in its completions proves uniqueness of the completion isometry fixing $X$. Likewise apply it to the identity between the copy of $M$ in $\widetilde M$ and that in $\widetilde X$. Their closures are $\widetilde M$ and $\overline M^{\,\widetilde X}$ respectively, proving the asserted identification.

Finally if $M$ is complete in any metric space and $x\in\overline M$, a sequence in $M$ tending to $x$ is Cauchy and has a limit in $M$. Uniqueness of limits puts $x$ in $M$. Thus completeness always implies closedness, and the first sentence proves the converse when $X$ is complete.
