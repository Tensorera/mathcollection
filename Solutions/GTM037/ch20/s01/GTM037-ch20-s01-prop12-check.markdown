# Proposition 20.12. — Attainment of a maximum

**Label:** Proposition 20.12.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch20-chapter-20-nonstandard-mathematics.tex#L246)

**Status:** Solved

The case $a=b$ is immediate. Otherwise choose a positive infinite hypernatural $H$ and set $x_i=a+i(b-a)/H$ for $0\le i\le H$. Every ordinary finite grid has a point maximizing the finitely many function values. Transfer therefore gives $j\le H$ satisfying ${}^*f(x_i)\le{}^*f(x_j)$ for all $i\le H$.

Let $c=\operatorname{st}(x_j)$. Since $a\le x_j\le b$, we have $c\in[a,b]$, and continuity gives ${}^*f(x_j)\simeq f(c)$. For each standard $y\in[a,b]$, use $i=\lfloor H(y-a)/(b-a)\rfloor$. Then $0\le i\le H$ and $0\le y-x_i\le(b-a)/H$. The factor $b-a$ is needed in the mesh estimate printed at line 260. This bound is infinitesimal, so ${}^*f(x_i)\simeq f(y)$ by continuity. Taking standard parts of the maximizing inequality gives $f(y)\le f(c)$. Hence $c$ is a maximum point.
