# Definition 2.4. Connecting homomorphism and exactness

**Label:** Definition 2.4. Connecting homomorphism and exactness

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s02-ex01-exercises.tex#L44-L76)

Let $0\to K'\xrightarrow fK\xrightarrow gK''\to0$ be degreewise exact. Lift a cycle $z\in K''_n$ to $y\in K_n$. Then $g\partial y=0$, so there is a unique $x\in K'_{n-1}$ with $fx=\partial y$. Since $f\partial'x=0$ and $f$ is injective, $x$ is a cycle. Set $\partial_E[z]=[x]$. Changing $z$ by a boundary and changing lifts replaces $y$ by $y+\partial w+fa$, so $x$ changes by $\partial'a$. This proves well-definedness. Adding lifts proves additivity.

At $H_n(K)$, $g_*f_*=0$. If $y$ is a cycle with $gy=\partial''u$, lift $u$ to $w$ and write $y-\partial w=fa$. Injectivity gives $\partial'a=0$, so $[y]=f_*[a]$.

At $H_n(K'')$, an absolute cycle lift has zero connecting class. Conversely if $x=\partial'a$, then $y-fa$ is a cycle lifting $z$, proving exactness there.

At $H_{n-1}(K')$, every connecting image dies under $f_*$ by construction. If a cycle $x$ has $fx=\partial y$, then $gy$ is a cycle and $\partial_E[gy]=[x]$. These three equalities of image and kernel prove the long exact sequence.

**Source defect.** Line 47 repeats $K'$ after the second arrow. The degreewise sequence on line 53 gives the intended target $K''$.
