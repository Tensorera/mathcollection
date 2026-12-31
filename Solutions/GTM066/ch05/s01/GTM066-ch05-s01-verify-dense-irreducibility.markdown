# Section 5.1, Dense subspace irreducibility verification

**Label:** Section 5.1, Dense subspace irreducibility verification

**Source:** [Irreducible Components in kⁿ, line 28](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch05-s01-irreducible-components-in-k-n.tex#L28)

**Status:** Solved

Let $X$ be dense in $Y$. If $Y$ is irreducible, two nonempty relative opens in $X$ have the form $U\cap X,V\cap X$ with $U,V$ nonempty opens in $Y$. Then $U\cap V$ is nonempty and open, hence meets $X$ by density. Thus the relative opens intersect and $X$ is irreducible.

Conversely if $X$ is irreducible, any two nonempty opens $U,V$ of $Y$ meet $X$ by density. Their traces on $X$ intersect by irreducibility, so $U\cap V\ne\varnothing$. Hence $Y$ is irreducible. Nonemptiness passes in either direction under density, so this argument also respects the convention excluding the empty space from irreducible spaces.

For $k\subseteq L$, the topology on $k^n$ induced from $L^n$ is its Zariski topology. Indeed, expanding a polynomial over $L$ in a $k$-basis of the span of its coefficients expresses its vanishing on $k^n$ as simultaneous vanishing of finitely many $k$-polynomials. The reverse inclusion of topologies follows by using the original $k$-polynomials over $L$. Applying the dense-subspace result to $S$ inside its closure in $L^n$ proves the theorem at line 26.
