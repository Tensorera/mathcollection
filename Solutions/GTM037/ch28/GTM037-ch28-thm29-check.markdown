# Theorem 28.29. — Existence of special elementary extensions

**Label:** Theorem 28.29.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch28-saturated-structures.tex#L425)

**Status:** Solved

Write $\kappa=\mathfrak m$. If $\kappa=\lambda^+$, Cantor's theorem and the hypothesis give $2^\lambda=\kappa$. Since $|\operatorname{Fmla}_L|\le\lambda$ and $|A|\le\kappa$, 28.12 gives a saturated extension of size $\kappa$, which is special.

Suppose $\kappa$ is a limit cardinal. First choose an infinite elementary substructure $A_0\preccurlyeq A$ of size at most $\lambda=|\operatorname{Fmla}_L|<\kappa$. For cardinals $\lambda\le\mu<\kappa$ recursively choose $B_\mu$ by 28.12 as a $\mu^+$-saturated elementary extension of the union of the preceding stages, starting from $A_0$, of size $2^\mu$. The union to be extended has size at most $\mu\cdot2^\mu=2^\mu$ and is elementary by the chain theorem. For smaller indices use $B_\lambda$. The final union $B$ has size at most $\kappa$ by hypothesis and at least $\kappa$ since the lower bounds $\mu^+$ are cofinal. It is special and $B\equiv A$.

To include the whole of $A$ even when $|A|=\kappa$, enumerate its elements in length at most $\kappa$. At step $\alpha<\kappa$ match the next element to a realization of its transported complete type in $B_{\max(\lambda,|\alpha|)}$. Earlier images lie in this increasing stage. Each finite requirement is realizable there by partial elementarity into $B$ and elementarity of the stage in $B$. Its saturation suffices for the at most $|\alpha|$ parameters. Limits take unions. This embeds $A$ elementarily into $B$, and renaming the image gives the desired extension. This last step covers the boundary case omitted by the source's proposed starting bound $|A|+|\operatorname{Fmla}_L|$, which can equal $\kappa$.
