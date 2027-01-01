# 16.7.5(2) (the annihilator ideal J)

**Label:** 16.7.5(2) (the annihilator ideal J)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s07-further-developments.tex#L80)

Use the bilinear pairing $[f,g]=(f*g)(0)=\int f(x)g(-x)\,dm(x)$ on $L^p\times L^{p'}$. Hölder and translation invariance give $\|f*g\|_\infty\leq\|f\|_p\|g\|_{p'}$, so $J$ is closed. Associativity gives $f*(g*h)=0$ whenever $g\in J$, $h\in L^{p'}$ and $f\in I$, proving the ideal property.

Certainly $J$ annihilates $I$ under the pairing. Conversely, if $[f,g]=0$ for all $f\in I$, then $[T_{-x}f,g]=(f*g)(x)=0$ for all $x$, since $I$ is translation invariant. Thus $J$ equals the pairing annihilator. If $S=\{n:e_n\in I\}$, then $J$ consists of precisely the $g$ with $\widehat g|_S=0$. Indeed $e_n*f=\widehat f(n)e_n\in I$ by norm approximation of the translation integral, so every $f\in I$ has spectrum in $S$. Fourier uniqueness proves the assertion.
