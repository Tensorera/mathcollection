# §4.9 Examples (3) — nilmanifold automorphisms

**Label:** §4.9 Examples (3) — nilmanifold automorphisms

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s11-examples.tex#L46-L66)

For a connected simply connected nilpotent Lie group $N$ with a cocompact discrete subgroup $D$, an automorphism $\overline A$ satisfying $\overline A(D)=D$ gives a well-defined bijection $A(gD)=\overline A(g)D$. Indeed replacing $g$ by $gd$ changes its image by the right factor $\overline A(d)\in D$, and the inverse is induced by $\overline A^{-1}$. The pushforward of the normalized invariant probability on $N/D$ is again invariant under every left translation because $\overline A$ is onto and intertwines left translations. Uniqueness of the invariant probability on this compact homogeneous space proves preservation. For $N=\mathbb R^n,D=\mathbb Z^n$ the quotient is the usual torus. Parry's ergodic nilmanifold automorphism theorem, cited on line 46, gives the Kolmogorov property under its ergodicity hypothesis.

For the displayed three-dimensional example, interpret the missing second-row entry on line 51 as $y$, consistent with the matrices at lines 57 and 63. In coordinates the multiplication is $(x,y,z)(u,v,w)=(x+u,y+v,z+w+xv)$. The inverse is $(-x,-y,-z+xy)$. These operations are smooth in the global $\mathbb R^3$ coordinates, so the group is connected and simply connected. Its commutators have the form $(0,0,xv-uy)$, which lies in the center. It is therefore two-step nilpotent.

Integral triples form a discrete subgroup by the displayed multiplication and inverse. To see cocompactness, right multiplication by $(m,n,p)$ sends $(x,y,z)$ to $(x+m,y+n,z+p+xn)$. Choose integers $m,n$ putting the first two coordinates in $[0,1)$ and then $p$ putting the final coordinate there. The image of the compact cube $[0,1]^3$ covers the quotient, proving compactness.

**Source defect.** The alleged automorphism on line 63 has an undefined $\lambda$ in the second-row entry. Independently of that defect, its printed central coordinate is $z+x^2+y+y^2/2$. At the lattice point $(x,y,z)=(0,1,0)$ the image has central coordinate $3/2$, so it cannot belong to $D$. Thus the displayed map fails the necessary lattice-preservation condition even if the undefined second-row entry is replaced by an integer-valued expression. Its claimed induced ergodic automorphism on line 66 cannot be verified from the supplied formula. No replacement polynomial is assumed.

In fact even a map of cosets by this rule is impossible. The identity and $(0,1,0)$ represent the same coset. Their images have first coordinates $0,1$ and central coordinates $0,3/2$, respectively. Since the first image has first coordinate zero, right multiplication by any lattice element changes its central coordinate by an integer. The two images therefore represent distinct cosets for **every** real choice of the missing second coordinates. This disproves the descent assertion independently of whether the rule is a homomorphism.
