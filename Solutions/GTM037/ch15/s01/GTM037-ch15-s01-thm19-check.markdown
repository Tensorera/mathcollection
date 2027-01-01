# Theorem 15.19. — Inseparability of consistent extensions of R

**Label:** Theorem 15.19.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L249) · [Bounded-instance check](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s01-some-generalizations-of-the-concept-of-undecidability-and-their-relationships-to.tex#L299)

**Status:** Solved

Choose disjoint effectively inseparable r.e. sets $A,B$ as in 6.24 and total recursive functions $f,g$ enumerating them. Let $F,G$ syntactically define these functions in $R$, hence in $\Gamma$. Put

$$H(x)=\exists u\,[F(u,x)\wedge\forall v(v\le u\to\neg G(v,x))].$$

The map $a\mapsto\ulcorner H(\mathbf a)\urcorner$ is recursive. If $a=f(b)\in A$, we have $F(\mathbf b,\mathbf a)$. For every $i\le b$, disjointness gives $g(i)\ne a$. The uniqueness implication for $G$ and numeral distinctness yield $\neg G(\mathbf i,\mathbf a)$. By 14.9(iv), every element below $\mathbf b$ is one of these finitely many numerals. Equality substitution gives the universal bounded conjunct. Thus $\Gamma\models H(\mathbf a)$.

If $a=g(b)\in B$, then $G(\mathbf b,\mathbf a)$ holds. For each $i\le b$ we similarly obtain $\neg F(\mathbf i,\mathbf a)$ because $a\notin A$. Hence $u\le\mathbf b$ implies $\neg F(u,\mathbf a)$ by the bounded enumeration axiom. On the other hand if $\mathbf b\le u$, the bounded universal conjunct of $H$ fails at $v=\mathbf b$. Comparability 14.9(v) covers every $u$, including nonstandard elements. Therefore $\Gamma\models\neg H(\mathbf a)$.

The two effective preimage inclusions transfer inseparability by 6.25. The theorem and refutation sets of $\Gamma$ are disjoint by its consistency, as required.
