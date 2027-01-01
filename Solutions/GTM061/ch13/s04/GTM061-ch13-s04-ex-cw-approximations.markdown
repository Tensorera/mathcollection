# Chapter XIII, §4, the transitive system of CW-approximations

**Label:** Chapter XIII, §4, the transitive system of CW-approximations

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch13-s04-the-spectral-sequence-of-a-fibration.tex#L375)

**Status:** Solved

For a CW approximation $a:(K,L)\to(B,A)$ form the pullback pair $(Q,P)$. The map to $(X,W)$ is a weak equivalence on both spaces by the exact homotopy sequences of the fibrations, since the fibre maps are identities. Thus it induces isomorphisms for the isotropic theories in question.

Here we retain the hypotheses of §4 on the fibration and theory, with $W=f^{-1}(A)$, and use CW pairs for the approximations. The argument on $P$ applies componentwise over $A$ (and is vacuous for $A$ empty). In particular the connected fibres identify components with those of the respective bases, and the pair sequences give the relative isomorphisms as well.

**Comparison data.** For another approximation $b:(K',L')\to(B,A)$ choose a cellular pair map $u:(K,L)\to(K',L')$ and a pair homotopy $H:a\simeq bu$. Any two such choices can be joined by a family $(u_t,H_t)$ with
$$u_t(K_p)\subset K'_{p+1}$$
for the relative skeleta. Here are details including control of the homotopy in the base.

Use the mapping path space of pairs consisting of $(y,\gamma)$ with $\gamma(1)=b(y)$, with subspace given by $y\in L'$ and $\gamma(I)\subset A$. Evaluation at zero is a fibration on each space and a weak equivalence there by contraction to the constant paths at the final points. Thus each projection has the lifting property for CW inclusions (the disk lifting criterion for a weakly equivalent fibration). Lift $a$ first on $L$, then extend over $K$. For uniqueness lift $a\operatorname{pr}_K$ similarly over $L\times I$ and then $K\times I$ with both end lifts prescribed. These lifts give exactly the required data before cellular approximation.

Apply cellular approximation to the $y$ coordinate, relative to the ends in the cylinder case. On the distinguished subcomplex one may first approximate into $L'$ and extend the deformation by homotopy extension, then approximate on the remaining cells relative to that subcomplex and the prescribed ends (using relative skeleta). A prism on a $p$-cell has dimension $p+1$. Carry the path coordinate along the deformation by appending its image under $b$. To keep prescribed paths literally fixed, one can use a final interval of length $t(1-t)$ for this appendage in the cylinder, leaving the paths unchanged at the ends. Continuity there follows since the deformation is stationary there. For a single comparison use length $1/2$.

**Passage to the couples.** Starting at $(k,x)\in Q$, lift $H(k,-)$ in $X$ from $x$ and pair the endpoint with $u(k)$ to obtain $F:Q\to Q'$. This respects the filtrations and the projections to $(X,W)$ commute up to the lifted pair homotopy. For two comparisons lift the entire family $H_t$ with the two chosen lifts prescribed at the ends and the common initial values prescribed. This uses relative covering homotopy for the cofibration $Q\times\partial I\subset Q\times I$. Over $L$ the lifts automatically stay in $W$. Thus the endpoint maps are joined by a homotopy taking
$$I\times Q_{p-1}\ \cup\ \partial I\times Q_p\quad\text{into }Q'_p.$$
This is precisely the cylinder filtration of XIII §3. By (3.8) and (3.8*) the couple maps are homotopic, so by §2 they agree after derivation on both $E'=H(E,d)$ and $D'=\operatorname{Im}i$. Indeed on homology the maps from $(Q_{p-1},P)$ into $(Q'_p,P')$ are homotopic, giving equality on the image in $G_*(Q_p,P)$. Dually the maps of pairs $(Q,Q_{p-1})\to(Q',Q'_p)$ are homotopic, giving equality after restriction from $G^*(Q',Q'_p)$ to $G^*(Q',Q'_{p-1})$ and pullback.

For successive comparisons concatenate the first homotopy with the second evaluated on $u$, and concatenate the lifts starting the second at the first endpoint. This realizes the composite exactly. Constant homotopies with constant lifts realize identities. Independence therefore gives transitivity (with arrows reversed in cohomology), and the reverse comparison gives an inverse. The total group identifications above commute with these maps and identify the filtrations since comparisons exist both ways. Hence identifying corresponding elements by the comparisons gives the claimed canonical derived couple over $(X,W)$ and all further derivatives. On the second page this agrees by §4 naturality with the comparison on ordinary (co)homology with fibre coefficients transported along $H$.
