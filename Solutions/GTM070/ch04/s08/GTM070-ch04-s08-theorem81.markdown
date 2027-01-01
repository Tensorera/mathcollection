# Theorem 8.1.

**Label:** Theorem 8.1.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch04-s08-homology-groups-of-a-pseudomanifold.tex#L8-L52)

Choose initial orientations on the top cells $E_i$ and write a top chain as $z=\sum a_iE_i$. Every codimension-one face $F$ is incident with exactly two top cells $E_i,E_j$. Its coefficient in $dz$ is $a_i[E_i:F]+a_j[E_j:F]$. Both incidence numbers are $\pm1$ by regularity. Hence $dz=0$ implies $|a_i|=|a_j|$. Connectivity through common faces propagates this equality to every top cell.

If the orientations are coherent, the two incidence numbers at each face are opposite, so the cycle equations reduce to $a_i=a_j$. Every cycle is therefore an integer multiple of $\sum E_i$, which is itself a cycle. Since there are no higher cells, $H_n=Z_n\cong\mathbf Z$.

Conversely a nonzero cycle has a common positive coefficient magnitude $m$. Reverse exactly those top-cell orientations whose coefficients are negative. In these orientations the cycle is $m\sum E_i$, and its face equations force coherence at every common face. Thus a nonorientable pseudomanifold has no nonzero top cycle and $H_n=0$. For dimension zero the connectedness requirement leaves a single vertex and the orientable conclusion holds.
