# Section 17.6, Cocycle equivalence verification

**Label:** Section 17.6, Cocycle equivalence verification

**Source:** [Twisted Forms and Cohomology, line 8](../../../../ConvertedLatex%28EN%29/GTM066/chapters/ch17-s06-twisted-forms-and-cohomology.tex#L8)

**Status:** Solved

Use the source convention $d^1\varphi=(d^0\varphi)(d^2\varphi)$ and put $T_\lambda(\varphi)=(d^0\lambda)\varphi(d^1\lambda)^{-1}$. In three tensor factors write $\lambda_i$ for the image of $\lambda$ in position $i$, and $\varphi_{ij}$ for the image of $\varphi$ in positions $i,j$ in increasing order. The cocycle equation becomes $\varphi_{13}=\varphi_{23}\varphi_{12}$. The transformed elements satisfy $\varphi'_{ij}=\lambda_j\varphi_{ij}\lambda_i^{-1}$. Thus

```math
\varphi'_{23}\varphi'_{12}=\lambda_3\varphi_{23}\lambda_2^{-1}\lambda_2\varphi_{12}\lambda_1^{-1}=\lambda_3\varphi_{13}\lambda_1^{-1}=\varphi'_{13}.
```

So the transformations preserve cocycles. Moreover $T_1$ is the identity and $T_\mu T_\lambda=T_{\mu\lambda}$ by multiplication in the two tensor factors. In particular $T_{\lambda^{-1}}$ is the inverse of $T_\lambda$. The relation is therefore the orbit equivalence relation for a group action and is reflexive, symmetric and transitive.

When the group functor is abelian, multiplying the cocycle equations shows that cocycles form a subgroup. The transforms of the identity form the subgroup of coboundaries, the image of $\lambda\mapsto(d^0\lambda)(d^1\lambda)^{-1}$. The equivalence classes are its cosets, giving the quotient group structure on $H^1$.
