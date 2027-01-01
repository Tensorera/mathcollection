# Chapter III §2 — Verification of the fraction ring laws

**Label:** Unnumbered verification, line 114

[Source, lines 100–114](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch03-ex01-exercises.tex#L100-L114)

**Status:** Solved

Let $A$ be a nonzero commutative integral domain and use the fraction operations (4) and (5), whose independence of representatives is established in the text. All denominator products below are nonzero. Write $u=a/b$, $v=c/d$, $w=e/f$.

The two operations are commutative by their formulas. Both associations of the sum give $(adf+bcf+bde)/(bdf)$, and both associations of the product give $ace/(bdf)$. Thus they are associative.

For a fixed $t\ne0$, the class $0/t$ is independent of $t$ by cross multiplication, and $a/b+0/t=at/(bt)=a/b$. The inverse of $a/b$ under addition is $(-a)/b$, since their sum has zero numerator. Hence addition gives an abelian group.

For distributivity, $u(v+w)=a(cf+de)/(bdf)$, while $uv+uw=(acbf+aebd)/(b^2df)$. The second numerator and denominator are those of the first multiplied by $b$, so the fractions agree. Commutativity yields the other distributive law. Finally $t/t$ is a multiplicative identity because $(a/b)(t/t)=at/(bt)=a/b$. This verifies all commutative ring laws directly, even if $A$ originally lacked an identity.
