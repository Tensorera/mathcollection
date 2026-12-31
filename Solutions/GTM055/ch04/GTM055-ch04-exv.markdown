# Chapter 4 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L305-L323)

**Status:** Solved

The printed centered oscillation $\omega(f;x)$ vanishes precisely at continuity points. Continuity makes the supremum over a sufficiently small ball at most any prescribed positive tolerance. Conversely if the infimum is zero, a ball exists on which all distances from $f(x)$ are below the given tolerance.

The openness assertion at lines 317–323 is false for this centered definition. Take $X=Y=\mathbb R$, put $f(0)=0$, $f(1/n)=1$ and $f(1/n+1/(10n^3))=-1$ for $n\ge1$, and let $f$ be zero elsewhere except for the following modification. To ensure both signs occur arbitrarily close to each positive point in designated intervals, instead use disjoint open intervals $I_n=(1/(n+1),1/n)$ and set $f=1$ on rational points of their union, $f=-1$ on irrational points there, and $f=0$ elsewhere. With this latter definition $\omega(f;0)=1$, whereas $\omega(f;x)=2$ for every $x\in\bigcup_n I_n$. Thus the sublevel set for $\eta=3/2$ contains $0$ but no neighborhood of $0$.

The desired theorem follows using the diameter oscillation

```math
D(x)=\inf_{r>0}\operatorname{diam}f(B(x,r)).
```

For every ball the supremum of distances from its center image is bounded by the image diameter, which is at most twice that supremum by the triangle inequality. Hence $\omega(f;x)\le D(x)\le2\omega(f;x)$, so the zero sets agree. If $D(x)<\eta$, choose $r$ with $\operatorname{diam}f(B(x,r))<\eta$. For every $z\in B(x,r)$ a sufficiently small ball about $z$ lies inside $B(x,r)$, so $D(z)<\eta$. The sets $G_n=\{x:D(x)<1/n\}$ are therefore open.

The continuity set is $C=\bigcap_nG_n$. If it is dense, each $G_n$ is dense, and [Problem U](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L300) makes $C$ of second category. In the complete interval $[0,1]$ the rationals are dense and countable, hence of first category because each singleton is nowhere dense. They cannot be exactly the continuity set of a real-valued function.
