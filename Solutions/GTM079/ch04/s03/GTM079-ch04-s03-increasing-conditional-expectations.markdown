# Lemma 4.6

**Label:** Lemma 4.6

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s03-conditional-entropy.tex#L222-L230)

Let $\mathcal F_n$ increase and put $\mathcal F=\sigma(\bigcup_n\mathcal F_n)$. Write $H_n=L^2(\mathcal F_n)$ and $H=L^2(\mathcal F)$, as closed subspaces of $L^2(m)$. Conditional expectation onto each sigma-algebra is the corresponding orthogonal projection, denoted $P_n$ and $P$.

First $\overline{\bigcup_nH_n}=H$. Indeed $\bigcup_n\mathcal F_n$ is an algebra because the sequence is increasing. The class of sets whose indicators belong to the closed subspace $\overline{\bigcup_nH_n}$ contains this algebra and is closed under increasing unions and decreasing intersections by $L^2$ convergence of the indicators on a probability space. The monotone class theorem gives every $\mathcal F$-measurable set. Simple-function density proves the claimed equality of subspaces.

Since $f-Pf$ is orthogonal to $H$, it is orthogonal to $H_n$ and $P_nf=P_nPf$. Given $\varepsilon>0$, choose $u\in H_N$ with $\|Pf-u\|_2<\varepsilon$. For $n\ge N$, the best-approximation property of orthogonal projection yields

```math
\|P_nf-Pf\|_2=\|P_nPf-Pf\|_2\le\|u-Pf\|_2<\varepsilon.
```

This proves the asserted $L^2$ convergence. The upper index $r_1$ printed on line 226 is inconsistent with the increasing infinite sequence and line 222. The limiting sigma-algebra is the join over all positive integers.
