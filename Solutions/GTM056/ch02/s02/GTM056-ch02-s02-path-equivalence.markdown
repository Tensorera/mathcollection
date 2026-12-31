# §2, Equivalence of paths

**Label:** §2, Equivalence of paths

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch03-s02-basic-notation-and-terminology.tex#L49)

**Status:** Solved

For a path $f:[a,b]\to X$, the constant-in-time homotopy $F(t,s)=f(t)$ proves reflexivity. If $F$ deforms $f$ to $g$ fixing endpoints, then $F(t,1-s)$ deforms $g$ to $f$ and fixes the same endpoints, proving symmetry.

For transitivity let $F$ deform $f$ to $g$ and $G$ deform $g$ to $h$. Use $H(t,s)=F(t,2s)$ for $0\le s\le1/2$ and $H(t,s)=G(t,2s-1)$ for $1/2\le s\le1$. Both values at $s=1/2$ equal $g(t)$, so the closed-set pasting lemma gives continuity. The endpoints remain fixed throughout, and the initial and final paths are $f,h$. A different nondegenerate closed time interval gives the same relation after affine rescaling.
