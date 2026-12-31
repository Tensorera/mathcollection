# GTM154 · Chapter 6 · Example D

- **Statement:** [Example D, questions on distances between sets](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch06-metric-spaces.tex)
- **Status:** Solved

Take $A=\{0\}$, $B=\{0,1\}$ and $C=\{1\}$ in the real line, all nonempty and bounded. The infimal distances $d(A,B)$ and $d(B,C)$ vanish by overlap, although these sets are distinct. Since $d(A,C)=1$, this also disproves the triangle inequality.

For arbitrary nonempty bounded sets, fix $b\in B$. Every pair $a\in A,c\in C$ satisfies

```math
\rho(a,c)\le\rho(a,b)+\rho(b,c)\le D(A,B)+D(B,C).
```

Taking the supremum over $a,c$ gives the requested triangle inequality for $D$.

In the same real-line example, $\tau(A,B)=0$ since $A\subseteq B$, but $\tau(B,A)=1$ since the extra point is one unit from $A$. Thus neither symmetry nor separation holds.
