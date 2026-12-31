# 9.7 — Characters modulo 20

**Label:** Embedded verification of characters modulo 20

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch09-s07-primes-in-arithmetic-progressions.tex#L18)

**Status:** Solved

The powers $3^0,3^1,3^2,3^3$ modulo 20 are $1,3,9,7$, and $3^4=1$ modulo 20. Their negatives are the four remaining units. Thus each unit has exactly one expression $(-1)^e3^j$ with $e$ taken modulo two and $j$ modulo four.

For any $z\in\{1,i,-1,-i\}$ and $w\in\{1,-1\}$ define $\chi((-1)^e3^j)=w^ez^j$ and set $\chi$ equal to zero on nonunits. Addition of the exponents under multiplication proves multiplicativity on units. A product with a nonunit is a nonunit, so multiplicativity holds everywhere. The definition is periodic, bounded and takes value one at one. Different pairs give different values at $3$ or $19$, proving that the eight choices are exactly the eight characters.
