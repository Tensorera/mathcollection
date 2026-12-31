# Chapter I, §9, verification of the factor space axioms

**Label:** Chapter I, §9, verification of the factor space axioms

[Source](../../../../ConvertedLatex%28EN%29/GTM031/chapters/ch09-factor-spaces.tex#L7)

**Status:** Solved

Write $[x]=x+S$ for a coset. Replacing $x,y$ by $x+s,y+t$ for $s,t\in S$ changes $x+y$ by $s+t\in S$ and $ax$ by $as\in S$. Thus $[x]+[y]=[x+y]$ and $a[x]=[ax]$ are well defined. The quotient additive group is abelian with zero $[0]$ and inverse $[-x]$ of $[x]$.

Passing the original scalar identities to cosets gives

```math
\begin{aligned}
 a([x]+[y])&=[a(x+y)]=a[x]+a[y],\\
 (a+b)[x]&=[ax+bx]=a[x]+b[x],\\
 (ab)[x]&=[a(bx)]=a(b[x]),\\
 1[x]&=[1x]=[x].
\end{aligned}
```

These are S1–S4, including when $S$ is the whole space and the quotient is zero.
