# Theorem 5.13

**Label:** Theorem 5.13

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s05-remarks.tex#L42-L62)

Use the compatible metric $d$ for which $T$ is an isometry. Every integer iterate is then an isometry, including negative iterates by surjectivity. Let $x_0$ have dense orbit. Given $x,y\in X$ and $\epsilon>0$, choose integers $m,n$ with $d(x,T^mx_0)<\epsilon/2$ and $d(y,T^nx_0)<\epsilon/2$. Then

$d(y,T^{n-m}x)\le d(y,T^nx_0)+d(T^mx_0,x)<\epsilon$.

Thus the orbit of every $x$ is dense. Compatibility is implicit in the phrase ‘metric on $X$’ in this topological assertion. An arbitrary unrelated metric would not suffice, since every bijection preserves the discrete metric.

For the preceding observation that the condition is not necessary, take the skew translation $T(x,y)=(x+a,y+x)$ on the two-torus with $a$ irrational. Its $n$th iterate is $(x+na,y+nx+\binom n2a)$. Every nonzero integer linear combination of these coordinates has an irrational nonconstant leading coefficient, so Weyl's criterion gives density of every forward orbit. But the pairs $(0,0),(1/(2n),0)$ approach one another while their $n$th images differ by $1/2$ vertically. This contradicts equicontinuity, which any compatible isometric realization on a compact space would imply.
