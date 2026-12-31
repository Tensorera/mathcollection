# III§2 Verification of the four quasigroup equations

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch03-s02-quasigroups-loops-and-latin-squares.tex#L10-L16)

**Label:** III§2 Verification of the four quasigroup equations

**Status:** Solved

Suppose the usual quasigroup condition holds, so both equations $a\cdot u=b$ and $v\cdot a=b$ have unique solutions. Define $a\backslash b$ to be the first solution and $b/a$ the second. By definition $x\cdot(x\backslash y)=y$ and $(x/y)\cdot y=x$. The element $y$ solves $x\cdot u=x\cdot y$, so uniqueness gives $x\backslash(x\cdot y)=y$. Similarly $x$ solves $v\cdot y=x\cdot y$, giving $(x\cdot y)/y=x$.

Conversely the first two solution identities ensure existence of the solutions $a\backslash b$ and $b/a$. If $a\cdot u=b$, applying left division by $a$ gives $u=a\backslash b$. If $v\cdot a=b$, applying right division by $a$ gives $v=b/a$. Hence both solutions are unique, establishing equivalence of the definitions.
