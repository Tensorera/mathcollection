# §3, Extension (a). Integration and products

**Label:** §3, Extension (a). Integration and products

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/back02-s03-statement-and-proof-of-de-rham-s-theorem.tex#L246-L252)

Integration fails to preserve the cochain product. On $\mathbb R$ take the function $x$, the form $dx$ and the cube $T(t)=t$. The integral of $x\,dx$ is $1/2$, whereas the cubical cup of the integrated zero- and one-cochains uses the value of $x$ at an endpoint times $\int_Tdx$, giving $0$ or $1$ according to endpoint convention.

For the cohomology assertion first take closed forms $\omega,\theta$ of degrees $p,q$ on $M,N$. On the ordered product of smooth cubes $T:I^r\to M$, $S:I^s\to N$ with $r+s=p+q$, the pullback of $\pi_M^*\omega\wedge\pi_N^*\theta$ vanishes unless $(r,s)=(p,q)$, since otherwise one factor has excessive degree. In matching degrees Fubini gives the product $\int_T\omega\int_S\theta$. Thus on products of smooth cycles the integrated external form has precisely the evaluation of the cohomology cross product in the ordered cubical convention. The ordinary homology Künneth theorem over $\mathbb R$ and Theorem 2.1 with coefficients show that these product cycles span homology. Over a field evaluation on homology detects cohomology classes, without a finite-dimensionality assumption. The external classes therefore agree. For $N=M$ pull back by the smooth diagonal. The external form becomes $\omega\wedge\theta$ and the cross product becomes the cup product. Naturality proves the stated multiplicativity.
