# 4.3.14

**Label:** 4.3.14 — application of Zorn's Lemma

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch04-s08-direct-sums-of-cyclic-p-groups-kulikov-s-criterion.tex#L10-L16)

First arrange the height bounds in the convenient form $p^nG\cap G_n=0$. For an original chain $A_i$ with bounds $k(i)$, choose strictly increasing integers $n_i>k(i)$. Put $G_n=0$ before $n_1$ and $G_n=A_i$ for $n_i\le n<n_{i+1}$. This preserves the union and makes every nonzero member of $G_n$ have height strictly less than $n$.

Let $\mathcal S$ consist of ascending sequences $(H_n)$ of subgroups with $G_n\le H_n$ and $H_n\cap p^nG=0$, ordered by coordinatewise inclusion. It is nonempty because $(G_n)$ belongs to it. Given a nonempty totally ordered subfamily $\mathcal C$, put $U_n=\bigcup_{(H_i)\in\mathcal C}H_n$. Each $U_n$ is a subgroup, since any two members lie together in some term at coordinate $n$ by comparability. The $U_n$ form an ascending sequence and contain $G_n$. If $x\in U_n\cap p^nG$, then $x\in H_n\cap p^nG$ for one chain member, forcing $x=0$. Thus $(U_n)$ is an upper bound in $\mathcal S$. For the empty subfamily use $(G_n)$. Zorn's Lemma therefore yields the maximal sequence required by the proof.
