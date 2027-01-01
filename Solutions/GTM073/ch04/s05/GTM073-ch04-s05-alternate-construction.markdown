# Alternate construction of the tensor product

**Label:** Alternate construction of the tensor product

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch04-ss05-tensor-products.tex#L189-L195)

Let $e_{a,b}$ denote the free generator in $F_1$ indexed by $(a,b)$. The map $j(a,b)=e_{a,b}+K_1$ is additive in each argument because the first two families of generators of $K_1$ vanish in the quotient. The last two give $j(ra,b)=rj(a,b)=j(a,rb)$.

For a bilinear $g:A\times B\to C$ into a unitary module, extend the assignment $e_{a,b}\mapsto g(a,b)$ linearly to $F_1$. Each of the four families maps to zero by the defining bilinearity identities. The extension therefore factors through $F_1/K_1$, uniquely because the classes of the generators span. By Theorem 5.6 the isomorphism sends $e_{a,b}+K_1$ to $a\otimes b$.

The construction with a free unitary module presupposes the unitary setting. If nonunitary $A,B$ are permitted, it can fail. For example take $R=\mathbf Z$ and $A=B=\mathbf Z$ with trivial actions. Their balanced tensor group is the ordinary nonzero additive tensor product with trivial action, whereas the relation $e_{1_Ra,b}=1_Re_{a,b}$ forces every generator of the proposed unitary quotient to vanish.
