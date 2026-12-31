# Appendix B, §2, correspondence with homomorphisms into quotient groups

**Label:** Appendix B, §2, correspondence with homomorphisms into quotient groups

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/back02-s02-additive-relations.tex#L38)

**Status:** Solved

Let $F\le A\times B$, $D=\operatorname{Dom}F$ and $J=\operatorname{Ind}F$. For $x\in D$ choose $y$ with $(x,y)\in F$. If $y'$ is another choice, subtracting the pairs gives $(0,y-y')\in F$, so $y+J=y'+J$. Define $f(x)=y+J$.

Given witnesses $(x,y),(x',y')\in F$, their sum belongs to $F$, which gives $f(x+x')=f(x)+f(x')$. Thus $f:D\to B/J$ is a homomorphism. Moreover all elements of $y+J$ occur as outputs for $x$, since $(0,j)\in F$ for each $j\in J$.

Conversely, given subgroups $D\le A$, $J\le B$ and a homomorphism $f:D\to B/J$, put $F_f=\{(x,y):x\in D,\ y+J=f(x)\}$. The homomorphism law makes this set closed under subtraction and it contains zero. Every coset has a representative, so its domain is exactly $D$. Its outputs at zero are exactly $J$. The induced homomorphism recovers $f$, and the previous coset description recovers $F$ from its induced homomorphism. The two constructions are therefore inverse.
