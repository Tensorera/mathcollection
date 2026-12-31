# Chapter 5 · U. (Monodromy Principles)

**Label:** U.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L349)

**Status:** Solved

A polygonal Jordan loop in $\Delta$ has its entire bounded interior in $\Delta$. Indeed its winding number is $1$ or $-1$ at each interior point by the elementary polygon winding theorem, whereas simple connectivity makes its winding zero outside $\Delta$. Thus [Problem T(ii)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L342) applies to every such loop and to any germ reached from the initial one. That germ admits continuation along any further polygonal route in $\Delta$ by prefixing the route by which it was reached.

Consider an arbitrary closed polygonal walk based at $\lambda_0$. Subdivide its finitely many segments at all isolated crossings and at the endpoints of all overlapping collinear portions. The resulting geometric edges have disjoint relative interiors except for identical edges, which may be traversed repeatedly. Remove constant steps. We prove return of the initial germ by induction on the number of edge traversals. If there is a repeated vertex other than the prescribed repetition of the first vertex at the end, split off the intervening shorter closed walk. At its starting point the reached germ returns to itself by induction. Omitting that walk leaves a shorter closed walk, covered by induction too. If there is no such repeated vertex, the walk is either an immediate retracing, which cancels by uniqueness of continuation, or a polygonal Jordan loop, already treated. The empty walk is trivial. This ordered cancellation argument respects the order of analytic continuation even though a formal sum alone would forget it.

For paths $\pi_1,\pi_2$ from $\lambda_0$ to $\lambda$, continue along $\pi_1$ and then the reverse of $\pi_2$. The closed-walk result gives the original germ on return. Reversing the latter continuation and using uniqueness along $\pi_2$ shows that both paths gave the same terminal germ at $\lambda$.

Every point of the domain is polygonally accessible from $\lambda_0$. Define $f(\lambda)$ by the value of this unique terminal germ. On a small terminal disk contained in $\Delta$, continuing along short segments from the center uses the same representative. Path independence therefore makes $f$ agree with that analytic representative throughout a neighborhood of the center. Hence $f$ is analytic on $\Delta$, and continuation inside the original disk gives $f=f_0$ there. Uniqueness follows from the identity theorem on the connected domain.
