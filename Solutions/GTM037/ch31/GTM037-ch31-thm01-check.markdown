# Theorem 31.1 — Scott’s isomorphism sentence

**Label:** Theorem 31.1

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-infinitary-extensions.tex#L31)

**Status:** Solved

For every finite tuple $a$ from $A$ form $p_a^0$ by conjoining its complete atomic and negated atomic diagram on the corresponding variables. At a countable limit take the conjunction of all preceding formulas. At a successor put

$$p_a^{\alpha+1}=p_a^\alpha\land\bigwedge_{b\in A}\exists y\,p_{ab}^\alpha\land\forall y\bigvee_{b\in A}p_{ab}^\alpha.$$

The language and domain are countable, so all these formulas are permitted. Induction gives $A\models p_a^\alpha[a]$ and $p_a^\alpha\models p_a^\xi$ whenever $\xi<\alpha$. For fixed $a$ each tuple of the same length can leave the decreasing sequence of realization sets in $A$ at most once. There are countably many such tuples and countably many $a$, hence one countable ordinal $\beta$ beyond all first departures. In $A$ every $p_a^\beta$ therefore implies $p_a^{\beta+1}$.

Take $p_\varnothing^\beta$ conjoined with all universal closures of these implications. This sentence holds in $A$. In any countable model $B$ match $a$ to $b$ whenever $B\models p_a^\beta[b]$. The empty match exists, atomic diagrams agree, and the successor implications permit extension by any prescribed element of either structure. Alternately include the next element of enumerations of $A$ and $B$. The union is a bijection because the atomic diagrams preserve equality, and preserves and reflects every relation, function graph and constant. It is an isomorphism. Conversely isomorphic copies satisfy the sentence by invariance of infinitary satisfaction.
