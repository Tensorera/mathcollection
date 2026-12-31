# Chapter 16 · Proposition 16.14.

**Label:** Proposition 16.14.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L599-L601)

**Status:** Solved

For each $x\in M$, the set $\{y:|\langle x,y\rangle|\leq1\}$ is closed in $\sigma(F,E)$ and absolutely convex by the triangle inequality and homogeneity. Their intersection $M^0$ has both properties. Reversing the pair shows that ${}^0(M^0)$ is weakly closed and absolutely convex in $E$. It contains $M$, so it contains the weakly closed absolutely convex hull $A$ of $M$.

For nonempty $M$, if $x_0\notin A$, Lemma 16.15 in $E$ with topology $\sigma(E,F)$ gives a continuous functional $g$ with $|g|\leq1$ on $A$ and $g(x_0)>1$. Problem 15J identifies this continuous dual with $F$, so $g(x)=\langle x,y\rangle$ for some $y\in F$. Then $y\in M^0$ and $|\langle x_0,y\rangle|>1$. Thus $x_0\notin{}^0(M^0)$, proving the reverse inclusion. The identical proof with the pair reversed gives the prepolar version.

If $M=\varnothing$, its polar is $F$ and its bipolar is $\{0\}$ by separation and scaling. The assertion for arbitrary subsets therefore uses the convention that the absolutely convex hull contains zero, including the empty finite combination. If the empty set itself is allowed as an absolutely convex hull of the empty set, this case requires the stated qualification.
