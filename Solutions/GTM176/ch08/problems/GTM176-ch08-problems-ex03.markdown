# GTM176 · Problem 8-3

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** the principal curvatures are for the normal $N=(-b'\cos\theta,-b'\sin\theta,a')$; for $-N$ they change sign

**(a)** $X=(a\cos\theta,a\sin\theta,b)$, $a'^2+b'^2=1$.

```math
X_t=(a'\cos\theta,a'\sin\theta,b'),\qquad X_\theta=(-a\sin\theta,a\cos\theta,0),\qquad N=(-b'\cos\theta,-b'\sin\theta,a').
```

$N$ is a unit vector orthogonal to $X_t$, $X_\theta$. The second derivatives are $X_{tt}=(a''\cos\theta,a''\sin\theta,b'')$, $X_{t\theta}=a'(-\sin\theta,\cos\theta,0)$, $X_{\theta\theta}=(-a\cos\theta,-a\sin\theta,0)$. So

```math
h_{tt}=a'b''-a''b',\qquad h_{t\theta}=0,\qquad h_{\theta\theta}=ab',
```

and $g=dt^2+a^2d\theta^2$. So the shape operator in the basis $(X_t,X_\theta)$ is diagonal:

```math
s=\begin{pmatrix}\kappa_1&0\\0&\kappa_2\end{pmatrix},\qquad\kappa_1=a'b''-a''b',\quad\kappa_2=\frac{b'}a .
```

So the principal directions are $X_t$, tangent to the meridians, and $X_\theta$, tangent to the latitude circles (at umbilical points every direction is principal, these included).

**(b)** Differentiating $a'^2+b'^2=1$: $b'b''=-a'a''$. So

```math
K=\kappa_1\kappa_2=\frac{a'b'b''-a''b'^2}a=\frac{-a'^2a''-a''b'^2}a=-\frac{a''}a .\qquad\blacksquare
```
