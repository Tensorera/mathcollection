# 4.2.6 The Fox-Artin Wild Arc

**Label:** 4.2.6 — Verification of the permutation relations (7)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM072/chapters/ch04-s02-ss06-the-fox-artin-wild-arc.tex#L64-L74)

Put $A=(1\ 2\ 3\ 4\ 5)$ and $B=(1\ 4\ 2\ 3\ 5)$. Relation (7) is $c_{n-1}c_nc_{n+1}=c_nc_{n+1}c_{n-1}c_n$. Since $c_{n-1}=c_{n+1}$ for the proposed alternating assignment, it suffices to check $ABA=BA^2B$ and $BAB=AB^2A$.

Direct application to $1,2,3,4,5$ gives the following lists of images, with composition read right to left.

| Product | Images of $1,2,3,4,5$ |
| --- | --- |
| $ABA$ | $4,1,3,2,5$ |
| $BA^2B$ | $4,1,3,2,5$ |
| $BAB$ | $1,2,4,5,3$ |
| $AB^2A$ | $1,2,4,5,3$ |

Thus both parity cases hold for all integer indices. The presentation maps onto $\langle A,B\rangle$, which is nontrivial since $A(1)=2$. This verifies the claimed obstruction to simple connectedness.
