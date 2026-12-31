# IV. Geometric probabilities. — Application.

**Label:** IV. Geometric probabilities. — Application.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss02-geometric-probabilities.tex#L90)

**Status:** Solved

Write $D$ for Euclidean distance and take $l,r>0$. On the segment the two triangles where $D\ge x$ occupy area $(l-x)^2$ in the sampling square for $0\le x\le l$. Thus $P(D<x)=1-(1-x/l)^2$, with density $2(l-x)/l^2$. Integrating $x^p$ gives $E D^p=2l^p/[(p+1)(p+2)]$ for real $p>-1$.

On the circumference fix the first point by rotation. The smaller angular separation is uniform on $[0,\pi]$, so $D=2r\sin U$ with $U$ uniform on $[0,\pi/2]$. Hence for $0\le x\le2r$, $P(D<x)=(2/\pi)\arcsin(x/(2r))$. Substituting $v=\sin^2 U$ in the moment integral gives

```math
E D^p=(2r)^p\frac{\Gamma((p+1)/2)}{\sqrt\pi\,\Gamma((p+2)/2)}.
```

Both distribution functions extend by zero below the support and one above it. Both moments diverge for $p\le-1$ since each density has a positive finite limit at zero. This reads line 91's malformed superscript as the $p$th power. If shorter arc distance was intended, it is uniform on $[0,\pi r]$ with moment $(\pi r)^p/(p+1)$ for $p>-1$.
