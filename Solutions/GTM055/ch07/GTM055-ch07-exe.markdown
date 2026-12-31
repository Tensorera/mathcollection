# Chapter 7 · E.

**Label:** E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L31) · [Propositions 7.3 and 7.4](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L328-L337)

**Status:** Solved

For $A\subseteq B$ in the ring, the disjoint identity $B=A\sqcup(B\setminus A)$ gives $\varphi(B\setminus A)=\varphi(B)-\varphi(A)$ by finite additivity. Complex values are finite, so subtraction is always defined.

If $\varphi$ is countably additive and $E_n\uparrow E$, put $D_1=E_1$ and $D_n=E_n\setminus E_{n-1}$ for $n>1$. The $D_n$ are disjoint with union $E$. Consequently

```math
\varphi(E)=\sum_{n=1}^{\infty}\varphi(D_n)=\lim_{N\to\infty}\sum_{n=1}^N\varphi(D_n)=\lim_{N\to\infty}\varphi(E_N).
```

Conversely for disjoint measurable $D_n$, apply the assumed continuity from below to $E_N=\bigcup_{n\le N}D_n$. Finite additivity gives the partial sums on the right, so their limit is $\varphi(\bigcup_n D_n)$, proving countable additivity. Because the union is unchanged by permutations, the sum has the same value under every rearrangement.
