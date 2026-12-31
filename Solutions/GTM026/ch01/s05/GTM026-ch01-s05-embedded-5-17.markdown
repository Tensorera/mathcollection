# Chapter 1, Section 5, 5.17 Example. (Boolean rings)

**Label:** 5.17 Example. (Boolean rings)

[Source, lines 189–193](../../../../ConvertedLatex%28EN%29/GTM026/chapters/ch01-s05-infinitary-theories.tex#L189)

**Status:** Solved

In a commutative Boolean ring $x^2=x$. Expanding $(x+x)^2=x+x$ gives $4x=2x$, hence $2x=0$. Define $x\le y$ when $xy=x$. Idempotence gives reflexivity, commutativity gives antisymmetry, and $xy=x$, $yz=y$ imply $xz=xyz=x$. The elements $0$ and $1$ are the bounds.

The element $xy$ lies below each factor. If $z$ lies below both then $zxy=z$, proving $xy=x\wedge y$. Put $u=x+y+xy$. Then $xu=x$ and $yu=y$ by characteristic two. If $xz=x$ and $yz=y$, then $uz=u$, so $u=x\vee y$. Distributivity follows by expanding $z(x+y+xy)=zx+zy+(zx)(zy)$ using $z^2=z$. Finally $x(x+1)=0$ and $x\vee(x+1)=1$. If $xy=0$ and $x\vee y=1$, the second equation becomes $x+y=1$, forcing $y=x+1$. This proves the asserted lattice and complement formulas.
