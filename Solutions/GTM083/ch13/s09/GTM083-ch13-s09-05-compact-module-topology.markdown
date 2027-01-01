# 13.5

**Label:** 13.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s09-ex01-exercises.tex#L37)

## Solution

Give $\Lambda=\mathbb Z_p[[T]]$ its usual $(p,T)$-adic topology. It is compact Hausdorff, being the inverse limit of its finite quotients by $(p,T)^n$. Choose generators of $M$ and the resulting surjection $q:\Lambda^r\to M$. The kernel $N$ is finitely generated since $\Lambda$ is Noetherian. A finite list of generators of $N$ realizes it as the image of a continuous linear map $\Lambda^s\to\Lambda^r$. Thus $N$ is compact and closed.

The quotient topology on $\Lambda^r/N$ is therefore compact Hausdorff. Addition descends continuously, as does scalar multiplication because $q$ is an open quotient map and $1_\Lambda\times q$ is also an open quotient map. This constructs a Hausdorff topological module structure on $M$.

Conversely, in any Hausdorff topological module structure the map $q$ is continuous, being the sum of the maps $a_i\mapsto a_im_i$ for the fixed generators $m_i$. It induces a continuous bijection from the compact quotient just constructed to the given Hausdorff space $M$. Every such bijection is a homeomorphism, proving uniqueness and compactness.
