# Construction of the rational numbers.

**Label:** Construction of the rational numbers.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch03-s01-ss04-rings-of-quotients-and-localization.tex#L15-L27)

Let $S=\mathbf Z\setminus\{0\}$. The relation $(a,b)\sim(c,d)$ defined by $ad=bc$ is reflexive and symmetric. If $ad=bc$ and $cf=de$, then $adf=bcf=bde$. Cancelling $d\ne0$ gives $af=be$, proving transitivity.

Define $a/b+c/d=(ad+bc)/(bd)$ and $(a/b)(c/d)=ac/(bd)$. If $ab'=a'b$ and $cd'=c'd$, multiply these equalities by the appropriate remaining denominators to obtain

$$(ad+bc)b'd'=(a'd'+b'c')bd,\qquad acb'd'=a'c'bd.$$

Thus both operations are independent of representatives and their denominators are nonzero.

Addition is commutative and associative because either association of a three-term sum gives $(adf+bcf+bde)/(bdf)$ for fractions $a/b,c/d,e/f$. Multiplication is commutative and associative by the integer product laws. Distributivity follows by putting the two summands on the right over a common denominator and cancelling the common nonzero factor. Explicitly, $(a/b)(c/d+e/f)=a(cf+de)/(bdf)$, while $ac/(bd)+ae/(bf)$ gives the same class after cancelling $b$.

The additive zero is $0/1$, the additive inverse of $a/b$ is $(-a)/b$, and the multiplicative identity is $1/1\ne0/1$. A fraction is nonzero exactly when its numerator is nonzero, in which case $b/a$ is its multiplicative inverse. Hence the classes form a field. The map $a\mapsto a/1$ preserves both integer operations and is injective because $a/1=c/1$ implies $a=c$.
