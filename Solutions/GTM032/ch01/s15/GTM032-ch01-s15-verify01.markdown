# Chapter I, §15 — Verification of (61) for cyclic groups

**Label:** Chapter I, §15, verification of (61) for cyclic groups

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch15-galois-cohomology.tex#L13)

**Status:** Solved

For $k\ge0$ put $b_k=\prod_{l=0}^{k-1}\mu^{g^l}$, with $b_0=1$. The norm condition gives $b_{k+n}=b_k$, since every consecutive set of $n$ factors has product $N(\mu)=1$. Thus $b_k$ depends only on $g^k$. Splitting the product at $j$ gives $b_{i+j}=b_j b_i^{g^j}$, including when $i+j\ge n$. Equivalently, starting at $j=0$, the recursion $b_{k+1}=b_k^g\mu$ proves this identity by induction on $j$. Taking $s=g^i,t=g^j$ yields $\mu_{st}=\mu_s^t\mu_t$.
