# A.1 — Exercise 3.

**Label:** 3.

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/back01-s01-ex01-exercises.tex#L17)

**Status:** Solved

Each Euclidean division expresses the new remainder as the preceding dividend minus a multiple of the divisor. Starting from the last nonzero remainder $d$ and substituting backwards gives $d=ra+sb$ with integer coefficients. The replacement $(r,s)\mapsto(r+kb/d,s-ka/d)$ preserves this identity. Taking $k$ sufficiently large gives $r+kb/d>0$ and $s-ka/d<0$, hence $ua=d+vb$ for natural $u,v$. Taking $k$ sufficiently negative gives the other sign arrangement $d+ua=vb$.

When $d=1$ these yield $au\equiv1$ or $au\equiv-1\pmod b$. In the second case choose a positive $x\equiv-u\pmod b$. Then $ax\equiv1\pmod b$. Thus $y=ax$ has residues zero modulo $a$ and one modulo $b$.

For arbitrary prescribed residues $A,B$ take $X=A(1-y)+By$. This gives $X\equiv A\pmod a$ and $X\equiv B\pmod b$. Add a sufficiently large multiple of $ab$ if a natural solution is wanted. If $X'$ is another solution then $X-X'=am$ with $b\mid am$. Multiplication by the inverse of $a$ modulo $b$ gives $b\mid m$, so $ab\mid X-X'$. This proves existence and uniqueness modulo $ab$.
