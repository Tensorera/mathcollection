# Theorem 31.16 — Strong compactness implies measurability

**Label:** Theorem 31.16.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-s01-languages-l-mn-lmn.tex#L442)

**Status:** Solved

Let $m$ be strongly compact. It is regular by 31.8. The family $F=\{X\subseteq m:|m\setminus X|<m\}$ is a proper $m$-complete filter, because regularity bounds the union of fewer than $m$ small complements. By 31.15(iv) extend it to an $m$-complete ultrafilter $U$. No singleton belongs to $U$ since its complement already belongs to $F$.

Define $\mu(X)=1$ iff $X\in U$, and zero otherwise. The whole domain has value one and the empty set and singletons have value zero. Among fewer than $m$ pairwise disjoint sets at most one belongs to $U$. If none belongs, their complements all belong to $U$ and so does their intersection, making the union null. If one belongs, its union with the others belongs by upward closure. This verifies all of 31.13.
