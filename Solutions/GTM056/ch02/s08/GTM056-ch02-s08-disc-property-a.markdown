# §8, Disc property (a), continuity of the radial correspondence

**Label:** §8, Disc property (a), continuity of the radial correspondence

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch03-s08-homotopy-type-and-homotopy-equivalence-of-spaces.tex#L20)

**Status:** Solved

Translate the chosen interior point to zero and choose $0<r<R$ with $rE^2\subseteq E\subseteq RE^2$. Define the gauge $p(x)=\inf\{t>0:x\in tE\}$. Convexity gives $p(x+y)\le p(x)+p(y)$, since $x\in aE$ and $y\in bE$ imply $(x+y)/(a+b)\in E$. Also $p(tx)=tp(x)$ for $t\ge0$ and $|x|/R\le p(x)\le |x|/r$. Consequently $|p(x)-p(y)|\le |x-y|/r$, by applying subadditivity in both directions. Compactness gives $E=\{p\le1\}$.

For $x\ne0$ the radial correspondence is $F(x)=p(x)x/|x|$, and put $F(0)=0$. Positive homogeneity makes it a bijection on each radial interval onto the corresponding unit interval. It is continuous away from zero and at zero because $|F(x)|\le|x|/r$. The continuous bijection $E\to E^2$ is a homeomorphism by compactness and the Hausdorff property. This proves continuity in both directions.
