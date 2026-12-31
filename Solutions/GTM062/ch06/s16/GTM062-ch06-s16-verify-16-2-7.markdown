# 16.2.7. Theorem.

**Label:** 16.2.7. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss02-general-properties.tex#L83)

**Status:** Solved

In an abelian group, if $a^m=b^n=1$ for positive integers $m,n$, then $(ab)^{mn}=1$ and $(a^{-1})^m=1$. Thus the torsion elements form a subgroup in class at most one.

Induct on the nilpotency class. For torsion elements $a,b$ in a group of class $c>1$, put $A=\langle a,G'\rangle$ and $B=\langle b,G'\rangle$. Both are normal as inverse images of subgroups of the abelianization, and each has smaller class by Lemma 16.2.1. Induction gives torsion subgroups $T_A,T_B$. They are characteristic in their respective groups because automorphisms preserve orders, so both are normal in $G$.

For the [product verification](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss02-general-properties.tex#L89), take $u\in T_A$ and $v\in T_B$. In $(T_AT_B)/T_B$, the element $uvT_B=uT_B$ has order dividing the finite order $m$ of $u$. Hence $(uv)^m\in T_B$. This element has some finite order $k$, giving $(uv)^{mk}=1$. In particular $ab$ is torsion. Inversion preserves finite order, and the identity is torsion, proving the subgroup assertion.
