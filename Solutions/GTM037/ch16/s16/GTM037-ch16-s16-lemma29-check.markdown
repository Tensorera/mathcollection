# Lemma 16.29. — Equality of coded ordered pairs

**Label:** Lemma 16.29.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L425)

**Status:** Solved

Suppose $\{\{a\},\{a,b\}\}=\{\{c\},\{c,d\}\}$. Every member of the left outer set contains $a$, so its equal right outer set has $a\in\{c\}$. Therefore $a=c$.

With this identification, if $b=a$ the left outer set is a singleton. Its equality to the right outer set forces $\{a,d\}=\{a\}$, hence $d=a=b$. If $b\ne a$, the member $\{a,b\}$ differs from $\{a\}$, so equality of outer sets forces $\{a,b\}=\{a,d\}$. Since $b\ne a$, membership of $b$ in the latter pair gives $b=d$. This proves both coordinate equalities using only the membership descriptions of singletons and pairs and extensionality. No unrestricted intersection or union is needed.
