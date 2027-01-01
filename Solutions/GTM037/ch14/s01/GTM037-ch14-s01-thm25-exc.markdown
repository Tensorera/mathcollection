# Theorem 14.25 — Spectral representation of excess

**Label:** Theorem 14.25 (IV)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L726)

**Status:** Solved

Write $X,Z,Y,W$ for the first four unary predicates. Require an injection from $Z$ to $X$ and an injection from $Y^2$ to $X$ with disjoint ranges covering $X$. Require $Y\subseteq W$ with exactly one extra element, and a nonsurjective injection from $X$ to $W^2$. These are first-order conditions on relation graphs: assert the appropriate domain and codomain restrictions, a unique image for every input, equality of inputs for equal images, and the specified range properties. Ordered-pair inputs or outputs are handled by ternary graphs.

For input $x$ let $y=\lfloor\sqrt x\rfloor$ and $z=x-y^2$. Take finite sets of sizes $x,z,y,y+1$, arranging $Y\subseteq W$. Partition $X$ into parts of sizes $z$ and $y^2$ and choose bijections onto those parts from $Z$ and $Y^2$. Since $x<(y+1)^2$ a nonsurjective injection into $W^2$ exists. This constructs a finite model, including for $x=0$.

Conversely in any model with $|X|=x<\omega$, the injections imply $Z$ and $Y$ are finite. Put $y=|Y|$ and $z=|Z|$. The partition gives $x=y^2+z$ and the last injection gives $x<(y+1)^2$. Thus $y=\lfloor\sqrt x\rfloor$ and $z=\operatorname{Exc}(x)$. This proves the required correctness even in infinite ambient models.
