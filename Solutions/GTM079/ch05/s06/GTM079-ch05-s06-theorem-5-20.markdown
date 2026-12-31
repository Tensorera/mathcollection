# Theorem 5.20

**Label:** Theorem 5.20

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L8-L24)

For every bi-infinite choice of cover members the intersection using the open members is contained in the corresponding intersection using their closures. Thus a generator is a weak generator.

Conversely let $\beta$ be a finite open weak generator and choose a compatible metric. By the Lebesgue number lemma there is $\delta>0$ such that every set of diameter strictly less than $\delta$ lies in some member of $\beta$. Cover $X$ by open balls of radius $\delta/4$ and choose a finite subcover $\alpha$ by compactness. The closure of every member of $\alpha$ has diameter at most $\delta/2<\delta$.

Given any sequence $(A_n)_{n\in\mathbb Z}$ from $\alpha$, choose $B_n\in\beta$ with $\overline{A_n}\subset B_n$. Then $\bigcap_{n\in\mathbb Z}T^{-n}\overline{A_n}\subset\bigcap_{n\in\mathbb Z}T^{-n}B_n$. The latter has at most one point by weakness of $\beta$. This proves that $\alpha$ is a generator. The strict diameter bound avoids dependence on the convention used for a Lebesgue number.
