# §5.6 Example 1

**Label:** §5.6 Example 1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L111-L118)

Write the torus additively and identify $p$ with $-p$. A singleton class occurs precisely when $2p=0$, giving the four listed points. To see the quotient is a sphere, represent the torus by $(x,y)$ modulo integers. Each class has a representative with $0\le y\le1/2$. In the interior of this cylinder the representative is unique, and on either boundary circle $x$ is folded by $x\sim-x$. Cut the cylinder along $x=0,1/2$. This gives two rectangles whose entire boundaries are identified with one another by the edge identifications, without identifying distinct interior points of either rectangle. The result is the double of a closed disc, homeomorphic to $S^2$.

Since $A(-p)=-Ap$, both $A$ and its inverse descend continuously to the quotient. The resulting homeomorphism is a factor. The quotient metric can be taken as $d_Q([p],[q])=\min(d(p,q),d(p,-q))$ for the usual flat metric, because inversion is an isometry.

Suppose the integer matrix $M$ is hyperbolic. Its determinant is $\pm1$, so in dimension two there are real stable and unstable eigenlines with eigenvalues of respective moduli below and above one. Choose nonzero vectors $s,u$ in these lines with arbitrarily small norms and put $p=s+u$, $q=s-u$. Their quotient classes are distinct if $2s,2u$ are nonzero and shorter than any nonzero lattice vector. For $n\le0$ use $p-q=2u$ to obtain $d_Q([A^np],[A^nq])\le2|\lambda_u|^n\|u\|$. For $n\ge0$ use $p+q=2s$ to obtain the bound $2|\lambda_s|^n\|s\|$. These bounds are uniformly arbitrarily small. The factor is not expansive, although the hyperbolic automorphism is expansive by the torus criterion below. The absolute values in these estimates handle negative eigenvalues, and choosing both components nonzero avoids a degenerate parallelogram.
