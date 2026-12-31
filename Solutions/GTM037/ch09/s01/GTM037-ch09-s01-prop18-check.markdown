# Proposition 9.18.

**Label:** Proposition 9.18.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L345) · [Definition 9.17](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch09-chapter-9-boolean-algebra.tex#L331)

**Status:** Solved

Write $q(a)=[a]_I$. The equivalence classes must be taken for all $a\in A$, as the later operation formulas specify. The phrase “$a\in I$” in the opening sentence of Definition 9.17 is too restrictive.

Proposition 9.16 says that the equivalence relation respects join, meet and complement. Thus replacing representatives cannot change the operations defined in 9.17. By those definitions $q(a+b)=q(a)+q(b)$, $q(ab)=q(a)q(b)$ and $q(-a)=-q(a)$, and the quotient constants are $q(0),q(1)$.

Induction on Boolean terms gives $t(q(a_1),\ldots,q(a_n))=q(t(a_1,\ldots,a_n))$. Apply this to both sides of each identity in Definition 9.3. They agree in the original algebra, hence their images agree in the quotient. Every quotient element has a representative, so the identities hold on the whole quotient and $q$ is onto. This proves both claims even for the improper ideal, whose quotient has one element.
