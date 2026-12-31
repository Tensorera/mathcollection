# Corollary 7.2.

**Label:** Corollary 7.2.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch09-s07-duality-theorems-for-manifolds-with-boundary.tex#L10-L18)

Use the collar $g:B\times[0,1)\to V$. Choose $0<c<1$ and define a map on the collar by $g(b,t)\mapsto g(b,\max(t,c))$, extending by the identity outside it. This is continuous because it is already the identity for $t\ge c$, and the part of the collar where it changes points lies in the compact closed set $g(B\times[0,c])$. Its image lies in $M-B$.

Interpolate linearly between $t$ and $\max(t,c)$ in the collar coordinate, leaving the remaining points fixed. This homotopes the composite with inclusion to the identity of $M$. Starting with a point of $M-B$, the interpolated coordinate stays positive. Restriction therefore gives the other required homotopy in $M-B$, proving the inclusion is a homotopy equivalence.
