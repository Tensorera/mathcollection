# §4. Assertion (2)

**Label:** §4. Assertion (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch10-s04-the-hopf-invariant.tex#L27)

For $n=2,4$, take the top-cell attaching maps of $\mathbb CP^2$ and $\mathbb HP^2$. Their lower skeleta are $S^2$ and $S^4$. The resulting mapping cones are the respective projective planes. Theorems 2.1 and 2.2 show that the square of a generator in degree $n$ generates degree $2n$, so the Hopf invariant is $\pm1$.

One can treat all three dimensions directly using the normed division algebra $D=\mathbb C,\mathbb H,\mathbb O$ of real dimension $n$. On the unit sphere in $D^2$ use $f(x,y)=(2x\bar y,|x|^2-|y|^2)\in S^n\subset D\oplus\mathbb R$. Norm multiplicativity makes its image lie on the unit sphere. The north and south poles are regular values with inverse images $S^{n-1}\times0$ and $0\times S^{n-1}$. In a normal direction to either coordinate sphere the derivative of the first component is an invertible multiplication or conjugate multiplication, proving regularity.

The two coordinate spheres have linking number $\pm1$. The first bounds the hemisphere in $S^{2n-1}$ where the second coordinate is a nonnegative real scalar, meeting the second coordinate sphere transversely in exactly $(0,1)$. To identify this with the cup definition, represent the target generator by cocycles dual to small oriented disks at the two regular values. Their pullbacks are dual to the inverse-image spheres. Since $H^n(S^{2n-1})=0$, the first pullback has a primitive dual to a bounding chain. Evaluating the primitive against the second pullback counts its signed intersections with the other fiber. This is the cone cup-square coefficient: extend the first cocycle over the cone by the coboundary of an extension of its primitive, use a second target representative supported in the disjoint disk, and apply the relative cochain boundary formula to evaluate the product on the cone cell. The target product vanishes for disjoint supports and the remaining boundary evaluation is precisely that primitive paired with the second pullback, up to orientation sign. Thus the displayed map has Hopf invariant $\pm1$, including the octonionic case $n=8$.
