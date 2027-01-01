# Theorem 8.7.

**Label:** Theorem 8.7.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ss08-cardinal-numbers.tex#L95-L103)

Identities and compositions of injections establish reflexivity and transitivity of cardinal comparison. Theorem 8.6 gives antisymmetry. Changing representatives preserves injections by composition with bijections.

For sets $A,B$, consider graphs of injective partial functions from $A$ to $B$. These form a set of subsets of $A\times B$, containing the empty graph. Extension is graph inclusion, hence a partial order. The union of a chain is a function because any two assignments at the same input belong together to one of the comparable graphs. The same observation applied to two inputs with equal output proves injectivity. Its domain is the union of the domains, so it is an upper bound.

Zorn's Lemma gives a maximal partial injection $g:X\to B$. If $a\in A\setminus X$ and $b\in B\setminus g(X)$ both existed, adjoining $(a,b)$ would produce a strictly larger partial injection. Thus either $X=A$, giving $|A|\le |B|$, or $g(X)=B$, giving an injection $g^{-1}:B\to X\subseteq A$. The source's $\rho^{-1}$ at line 101 denotes this inverse of $g$. Comparability and antisymmetry give exactly one of equality or the two strict inequalities.
