# Chapter 3 · W.

**Label:** W.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex03-problems.tex#L216-L222)

**Status:** Solved

Adjoin a point $\omega$ to $X$. Declare the open sets avoiding $\omega$ to be the original open sets, and those containing $\omega$ to be $\widehat X\setminus K$ for compact $K\subseteq X$. Compact sets are closed in Hausdorff $X$. Finite intersections of neighborhoods of $\omega$ correspond to finite unions of compact sets, and intersecting one with an original open set gives an original open set. A union containing $\omega$ has complement closed in $X$ and contained in one compact complement, so that complement is compact. This defines a topology inducing the original one on $X$.

Two original points retain disjoint neighborhoods. For $x\in X$ choose a compact neighborhood $K$ and separate $x$ and $\omega$ by $K^\circ$ and $\widehat X\setminus K$. Every open cover contains a neighborhood of $\omega$, leaving a compact set covered by finitely many other members. Hence $\widehat X$ is compact Hausdorff.

In any other proposed extension the new singleton is closed, so $X$ is open. The complement of every open neighborhood of the new point is a closed subset of the compact extension contained in $X$, hence compact in $X$. Conversely every compact subset of $X$ remains compact and thus closed in the Hausdorff extension. These facts determine exactly the topology above, proving that the identity extended by $\omega\mapsto\omega'$ is a homeomorphism. If $X$ is already compact, the extra point is isolated, as allowed by the question.

For $w=u+iv$ put $r^2=u^2+v^2$ and define

```math
h(w)=\left(\frac{2u}{1+r^2},\frac{2v}{1+r^2},\frac{2r^2}{1+r^2}\right),\qquad h(\infty)=(0,0,2).
```

Substitution gives $x^2+y^2+(z-1)^2=1$. Away from the north pole the inverse is $w=(x+iy)/(2-z)$, as follows from the sphere equation. Thus $h$ is a bijection and is continuous at all finite points. Its Euclidean distance from the north pole is $2/\sqrt{1+r^2}$, tending to zero outside increasingly large compact disks. This proves continuity at infinity. A continuous bijection from a compact space to a Hausdorff space is a homeomorphism, giving the required identification.
