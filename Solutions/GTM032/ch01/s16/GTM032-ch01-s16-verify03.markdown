# Chapter I, §16 — Simultaneous quotient homomorphism

**Label:** Chapter I, §16, verification of the simultaneous quotient homomorphism

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch16-composites-of-fields.tex#L35)

**Status:** Solved

Let $F(a)=(a+J_i)_{i=1}^h$. Each coordinate preserves addition, multiplication, scalars and the identity by the quotient operations. Since the finite direct sum has componentwise operations, $F$ is a unital algebra homomorphism. Its kernel is $\bigcap_iJ_i$.

Distinct maximal ideals of a commutative unital algebra are pairwise comaximal. For fixed $i$ and each $j\ne i$, choose $c_{ij}\in J_j$ congruent to $1$ modulo $J_i$. Their product $e_i$ is $1$ modulo $J_i$ and zero modulo every other ideal. For $h=1$ take the empty product $1$. Then $F(\sum_i e_i a_i)=(a_i+J_i)_i$, proving surjectivity. Consequently $A/(\bigcap_iJ_i)\cong\bigoplus_i A/J_i$ and $[A:\Phi]\ge\sum_i[A/J_i:\Phi]$. These formulas clarify the malformed dimension and direct-sum expressions at the end of line 35.
