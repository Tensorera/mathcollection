# GTM230 · Lemma 4.1.17 · Unnumbered exercise

- **Statement:** [§4.1.7, construction of the lower subsequence](../../../../ConvertedLatex%28EN%29/GTM230/chapters/ch04-s01-ss07-a-refinement-in-the-aperiodic-case.tex)
- **Status:** Solved

Write $u_n=P^n_{jj}$ for $n\ge0$ and zero for negative indices. Take increasing $t_k$ with $u_{t_k}\to a=\liminf u_n$. For a fixed positive integer $m$, let $q_s$ be the law of the $m$th return epoch from $j$. It has total mass one by recurrence. For $n\ge m$ a visit at $n$ may be earlier than the $m$th return, so use the inequality
```math
u_n\ge\sum_{s\ge1}q_s u_{n-s}
```
from the strong Markov property. For any $r$ with $q_r>0$, take a subsequence of $t_k$ realizing the upper limit $b$ of $u_{t_k-r}$. Fatou on the terms other than $r$ gives $a\ge q_r b+(1-q_r)a$. Thus $b\le a$, proving convergence to $a$ along the original sequence at this shift.

Aperiodicity gives $u_r>0$ for all sufficiently large $r\ge N$ by eventual accessibility. Each such visit has some return number $m\le r$ of positive probability, so the conclusion applies to every such $r$. Discard a finite prefix and take $n_k^-=t_k-N$. Each fixed shift $s\ge0$ now corresponds to $r=N+s$, as required.
