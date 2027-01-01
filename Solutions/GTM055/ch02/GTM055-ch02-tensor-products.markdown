# Chapter 2 · Algebraic tensor products of several spaces

**Label:** Details are left to the interested reader.

[Unnumbered exercise](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L527) · [Proposition 2.1](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L467) · [Proposition 2.2](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L477) · [Proposition 2.3](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex01-problems.tex#L508)

**Status:** Solved

Let $E_1,\ldots,E_r$ be spaces over one field, $r\ge1$. Form the free vector space on the Cartesian product, writing $[x_1,\ldots,x_r]$ for its formal generators. Divide by the span of all relations

```math
[\ldots,au+bv,\ldots]-a[\ldots,u,\ldots]-b[\ldots,v,\ldots]
```

in any single slot with the others fixed. Call the quotient $T$ and the generator class $\rho(x_1,\ldots,x_r)=x_1\otimes\cdots\otimes x_r$.

**2.1.** The defining relations make $\rho$ linear separately in each variable, and the classes span $T$. Any multilinear map into a vector space $H$ extends linearly on formal generators and kills every relation. It descends to a linear map $T\to H$, unique because the generator classes span.

**2.2.** Suppose another multilinear map $\sigma$ into $G$ has spanning image and every multilinear map on the same factors admits a linear factorization through it. Factoring $\sigma$ through $\rho$ and $\rho$ through $\sigma$ gives maps $T\to G$ and $G\to T$. Both composites fix the corresponding spanning images, so they are identities. Thus the map taking $\rho$ to $\sigma$ is a unique isomorphism.

**2.3.** If each $X_i$ spans $E_i$, expand each entry of every simple tensor as a finite linear combination from $X_i$. Multilinearity gives a spanning family indexed by $\prod_i X_i$. If each $X_i$ is independent, extend it to a basis. For a selected tuple $x$ take the coordinate functional $f_i$ at $x_i$ in the respective basis. The multilinear form $(u_i)\mapsto\prod_i f_i(u_i)$ induces a linear functional on $T$ which is one on the selected tensor and zero on every other tuple from the family. Applying these functionals to any finite relation proves independence. Hence bases give a basis. If a factor is zero, multilinearity forces all simple tensors to vanish and the corresponding product of bases is empty, as required.
