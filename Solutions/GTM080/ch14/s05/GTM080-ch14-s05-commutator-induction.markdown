# 14.5.4 — induction for iterated commutators of normal subgroups

**Label:** 14.5.4 — induction for iterated commutators of normal subgroups

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch14-s06-finiteness-properties-of-the-upper-and-lower-central-series.tex#L40)

Write $M_j=[M,{}_jG]$ and $N_k=[N,{}_kG]$, with zeroth terms $M,N$. All these subgroups are normal. For $n=0$ the assertion is equality. Assume $[[M,N],{}_nG]\le\prod_{j+k=n}[M_j,N_k]$. Commuting with $G$ and using normality to distribute over the product gives an upper bound by the product of $[[M_j,N_k],G]$. The three-subgroups commutator inequality bounds each by $[M_{j+1},N_k][M_j,N_{k+1}]$. Their product is contained in $\prod_{j+k=n+1}[M_j,N_k]$, proving the induction step.
