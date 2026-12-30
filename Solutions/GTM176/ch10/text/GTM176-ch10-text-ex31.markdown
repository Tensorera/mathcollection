# GTM176 · Exercise 10.31

- **Statement:** [ch10-s10-cut-points.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch10-s10-cut-points.tex)
- **Status:** Solved

**(a)** Unit-speed geodesics starting at $p\in\mathbb S^n(R)$ are great circles $\gamma_v(t)=\cos\frac tR\thinspace p+R\sin\frac tR\thinspace v$. By Problem 6-2, $d(p,\gamma_v(t))=R\arccos(\cos\frac tR)$, which is $t$ exactly for $0\le t\le\pi R$. So $t_{\rm cut}(p,v)=\pi R$ and the cut point is $\gamma_v(\pi R)=-p$.

**(b)** A unit-speed geodesic starting at $(p,x)$ is $\gamma(t)=(\gamma_v(\alpha t),x+t\beta w)$ with unit vectors $v,w$, $\alpha,\beta\ge0$, $\alpha^2+\beta^2=1$ (Problem 5-7). In a product $d((p,x),(q,y))^2=d(p,q)^2+|x-y|^2$. ($\ge$: the length of a curve with components of lengths $l_1,l_2$ is at least $\sqrt{l_1^2+l_2^2}$; $\le$: the product of constant-speed minimizing geodesics.) So $d(\gamma(0),\gamma(t))^2=d(p,\gamma_v(\alpha t))^2+\beta^2t^2$, which is $t^2$ if and only if $d(p,\gamma_v(\alpha t))=\alpha t$, i.e. $\alpha t\le\pi R$. So if $\alpha=0$, there is no cut point, and if $\alpha\gt 0$, the cut time is $\pi R/\alpha$ and the cut point is $\big(-p,x+\frac{\pi R\beta}\alpha w\big)$. As $\beta/\alpha$ takes all values in $[0,\infty)$ and $w$ all directions, the cut locus is $\lbrace -p\rbrace \times\mathbb R^m$. $\blacksquare$
