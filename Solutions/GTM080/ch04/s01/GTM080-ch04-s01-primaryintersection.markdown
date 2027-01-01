# 4.1. Torsion Groups and Divisible Groups

**Label:** 4.1. Torsion Groups and Divisible Groups — primary component intersection

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch04-s01-torsion-groups-and-divisible-groups.tex#L4-L6)

Fix a prime $p$ and take $x\in G_p\cap\sum_{q\ne p}G_q$. Then $p^a x=0$ for some $a\ge0$. By definition of a subgroup sum, $x$ is a finite sum of elements $x_j\in G_{q_j}$ with $q_j\ne p$. Choose $b_j$ so that $q_j^{b_j}x_j=0$. The integer $m=\prod_jq_j^{b_j}$ kills every summand and hence kills $x$. Since $\gcd(m,p^a)=1$, Bézout's identity gives integers $u,v$ with $um+vp^a=1$. Thus $x=umx+vp^ax=0$.

This proves independence of all the primary components. Together with the decomposition of each torsion element into a finite sum of primary elements at line 6, it gives $T=\bigoplus_pG_p$.
