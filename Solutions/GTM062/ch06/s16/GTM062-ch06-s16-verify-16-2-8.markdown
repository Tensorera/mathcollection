# 16.2.8. Theorem.

**Label:** 16.2.8. Theorem.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s16-ss02-general-properties.tex#L95)

**Status:** Solved

Suppose $a^n=b^n$ with $n\ne0$. In the abelian case $(ab^{-1})^n=1$ and torsion-freeness gives $a=b$.

For larger nilpotency class use induction and put $H=\langle a,G'\rangle$. This subgroup is normal because it contains the derived subgroup. It is torsion-free as a subgroup and has smaller class by Lemma 16.2.1. Both $a$ and $a^b=b^{-1}ab$ belong to $H$. Moreover

$$(a^b)^n=b^{-1}a^nb=b^{-1}b^nb=b^n=a^n.$$

The inductive hypothesis in $H$ gives $a^b=a$, so $a$ commutes with $b$. Now $(ab^{-1})^n=a^nb^{-n}=1$. Torsion-freeness yields $ab^{-1}=1$ even when $n$ is negative. Hence $a=b$.
