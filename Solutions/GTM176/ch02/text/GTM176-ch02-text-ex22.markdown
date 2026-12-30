# GTM176 · Exercise 2.22

- **Statement:** [ch02-s08-riemannian-submanifolds.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s08-riemannian-submanifolds.tex)
- **Status:** Solved

**Example 2.19.** $X(u)=(u,f(u))$ is a smooth injective immersion with inverse the projection, so it is an embedding onto $\Gamma(f)$. $X^\ast dx^i=du^i$ for $i\le n$, $X^\ast dx^{n+1}=df$, hence $X^\ast \overline g=\sum(du^i)^2+df^2$.

For $f=\sqrt{1-u^2-v^2}$: $df=-\dfrac{u\thinspace du+v\thinspace dv}{\sqrt{1-u^2-v^2}}$, so

```math
X^*\overline g=du^2+dv^2+\frac{(u\,du+v\,dv)^2}{1-u^2-v^2}.
```

The coefficient of $du^2$ is $1+\frac{u^2}{1-u^2-v^2}=\frac{1-v^2}{1-u^2-v^2}$; that of $dv^2$ is $\frac{1-u^2}{1-u^2-v^2}$; that of $du\thinspace dv$ is $\frac{2uv}{1-u^2-v^2}$. This is the stated formula.

**Example 2.20.** *$S_C$ is an embedded submanifold and $X$ is a local parametrization.* The map $P:\lbrace (x,y,z):x^2+y^2\gt 0\rbrace \to H$, $P(x,y,z)=(\sqrt{x^2+y^2},z)$, is a smooth submersion, and $S_C=P^{-1}(C)$. So $S_C$ is an embedded submanifold of codimension 1. Let $\gamma=(a,b)$ be a local parametrization of $C$ (a diffeomorphism from an interval onto an open subset of $C$). With $X(t,\theta)=(a\cos\theta,a\sin\theta,b)$ we have $P\circ X=\gamma(t)$, so $X$ takes values in $S_C$, and on a set where $\theta$ varies in an interval of length less than $2\pi$ it is injective, with inverse given by $t=\gamma^{-1}(P)$ and the polar angle, both smooth. So it is a smooth parametrization.

*Metric.* $dx=a'\cos\theta\thinspace dt-a\sin\theta\thinspace d\theta$, $dy=a'\sin\theta\thinspace dt+a\cos\theta\thinspace d\theta$, $dz=b'dt$. So

```math
X^*\overline g=(a'^2+b'^2)\,dt^2+a^2\,d\theta^2 ,
```

and it is $dt^2+a(t)^2d\theta^2$ if $\gamma$ has unit speed. For the sphere: $C$ is the semicircle $(\sin\varphi,\cos\varphi)$, $0\lt \varphi\lt \pi$, and the metric is $d\varphi^2+\sin^2\varphi\thinspace d\theta^2$. For the torus: $C$ is the circle $(r-2)^2+z^2=1$, $\gamma=(2+\cos t,\sin t)$, metric $dt^2+(2+\cos t)^2d\theta^2$.

**Example 2.21.** $X(u^1,\dots,u^n)=(\cos u^1,\sin u^1,\dots,\cos u^n,\sin u^n)$ maps $\mathbb R^n$ onto $\mathbb T^n\subseteq\mathbb R^{2n}$ and is a smooth covering map; restricted to an open set on which every $u^i$ varies in an interval of length less than $2\pi$ it is a parametrization. And $X^\ast \overline g=\sum_i\big(\sin^2u^i(du^i)^2+\cos^2u^i(du^i)^2\big)=\sum_i(du^i)^2$. So the induced metric is locally isometric to the Euclidean one, i.e. flat. $\blacksquare$
