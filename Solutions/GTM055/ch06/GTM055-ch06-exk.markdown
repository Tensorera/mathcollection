# Chapter 6 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L69-L73)

**Status:** Solved

Put $\mathbf Q=\mathbf Q(\mathcal D)$. For fixed $F\subseteq X$ the family $\mathcal H_F=\{A\subseteq X:A\cap F\in\mathbf Q\}$ is a sigma-quasiring. It contains $\varnothing$. For $B\subseteq A$ the identity $(A\setminus B)\cap F=(A\cap F)\setminus(B\cap F)$ preserves a nested difference, and intersection with $F$ distributes over disjoint unions while preserving disjointness.

Consequently $\mathbf A=\bigcap_{D\in\mathcal D}\mathcal H_D$ is a sigma-quasiring. It contains $\mathcal D$ by closure of the generators under finite intersections. Minimality gives $\mathbf Q\subseteq\mathbf A$, so every $Q\in\mathbf Q$ intersects every $D\in\mathcal D$ in a member of $\mathbf Q$.

Now $\mathbf B=\bigcap_{Q\in\mathbf Q}\mathcal H_Q$ is a sigma-quasiring and the preceding conclusion gives $\mathcal D\subseteq\mathbf B$. Again $\mathbf Q\subseteq\mathbf B$, proving closure of $\mathbf Q$ under intersections of its own members. By [Problem J](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L64) it is a sigma-ring, so $\mathbf S(\mathcal D)\subseteq\mathbf Q$. Every sigma-ring is a sigma-quasiring, giving the reverse inclusion by minimality.
