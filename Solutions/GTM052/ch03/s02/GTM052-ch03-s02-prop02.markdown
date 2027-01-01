# Proposition 2.2.

**Label:** Proposition 2.2.

[Source](../../../../ConvertedLatex%28EN%29/GTM052/chapters/ch03-s02-cohomology-of-sheaves.tex#L16-L20)

**Status:** Solved

For the stalk adjunction used in the proof let $j_x:\{x\}\to X$ be the point inclusion with ring $\mathcal O_{X,x}$ on the source. A sheaf morphism $G\to j_{x*}I_x$ gives an $\mathcal O_{X,x}$-linear map $G_x\to I_x$ on the stalk at $x$. Conversely, given such a map $u$, send $s\in G(U)$ to $u(s_x)$ if $x\in U$, and to zero if $x\notin U$. These maps respect restrictions and are linear because the module action on $I_x$ uses the germ homomorphism. They are inverse to passage to the stalk by the defining equivalence of germs. Thus $\operatorname{Hom}_{\mathcal O_X}(G,j_{x*}I_x)=\operatorname{Hom}_{\mathcal O_{X,x}}(G_x,I_x)$ naturally.

Choose embeddings $F_x\hookrightarrow I_x$ into injective stalk modules. The associated map $F\to\prod_x j_{x*}I_x$ is injective since any local section in its kernel has zero germ at every point. The target is injective. Indeed maps into it form the product of the exact contravariant functors $G\mapsto\operatorname{Hom}_{\mathcal O_{X,x}}(G_x,I_x)$, and products of exact sequences of abelian groups are exact. This yields enough injectives without requiring that stalks commute with arbitrary products.
