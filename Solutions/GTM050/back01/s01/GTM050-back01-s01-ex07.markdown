# A.1 — Exercise 7.

**Label:** 7.

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/back01-s01-ex01-exercises.tex#L47)

**Status:** Solved

If $a=b=0$, all integer pairs work when $c=0$ and none otherwise. If $a=0$ and $b\ne0$, require $b\mid c$, then $y=-c/b$ and $x$ is arbitrary. Interchange the roles for $b=0$ and $a\ne0$.

Otherwise apply the extended Euclidean algorithm to $|a|,|b|$, adjusting coefficient signs afterwards, to find $d=\gcd(|a|,|b|)>0$ and $ra+sb=d$. Necessarily $d\mid c$. If this test fails there is no solution. If it succeeds, set $x_0=-rc/d$, $y_0=-sc/d$. These satisfy $ax_0+by_0=-c$.

Every solution is

$x=x_0+(b/d)n$, $y=y_0-(a/d)n$, $n\in\mathbb Z$.

Indeed subtraction of the particular solution gives $(a/d)(x-x_0)=-(b/d)(y-y_0)$. Coprimality forces $b/d\mid x-x_0$, and substitution then determines $y-y_0$. Conversely the displayed terms in $n$ cancel. This also covers $c=0$.
