# 17.3.1. Theorem. (ii) Higher centers of the radical closure.

**Label:** 17.3.1. Theorem. (ii) Higher centers of the radical closure.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss03-torsion-free-nilpotent-groups.tex#L62)

**Status:** Solved

Write $R=\sqrt H$, $H_i=\zeta_iH$ and $R_i=\zeta_iR$. First, for any torsion-free nilpotent group $L$, every quotient $L/\zeta_iL$ is torsion-free. Indeed if $x^m\in Z(L)$, then $x^m$ commutes with every element, so Exercise 16.2.9 gives $x\in Z(L)$. Thus $L/Z(L)$ is torsion-free, and iteration proves the assertion. In particular $H\cap\sqrt{H_i}=H_i$, because the image in $H/H_i$ of an element of this intersection has finite order.

We prove $R_i=\sqrt{H_i}$ by induction. At $i=0$ both sides are trivial by torsion-freeness. Suppose the equality holds for $i$. If $x\in R_{i+1}$, choose $m>0$ with $x^m\in H$. Then $[x^m,H]\le H\cap R_i=H_i$. Hence $x^m\in H_{i+1}$ and $x\in\sqrt{H_{i+1}}$.

Conversely, let $y\in\sqrt{H_{i+1}}$ and $x\in R$. Choose $m,n>0$ with $x^m\in H$ and $y^n\in H_{i+1}$. Their commutator belongs to $H_i\le R_i$. In the torsion-free nilpotent quotient $R/R_i$, the indicated powers of $xR_i$ and $yR_i$ commute. Exercise 16.2.9 therefore gives $[x,y]\in R_i$. Since $x$ was arbitrary, $y\in R_{i+1}$. This proves both identities asserted in the theorem for every $i$.
