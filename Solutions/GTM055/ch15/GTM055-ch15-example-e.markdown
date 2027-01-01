# Chapter 15 · Example E.

**Label:** Example E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L434-L478)

**Status:** Solved

Let $K\subset\Delta$ be compact and choose $r>0$ so the closed $2r$-neighborhood $K'$ of $K$ lies in $\Delta$. For each $f\in E^*$, analyticity gives boundedness of $f\circ\Phi$ on $K'$. Hence $\Phi(K')$ is weakly bounded, so Proposition 15.7 supplies $B=\sup_{K'}\|\Phi\|<\infty$.

For $z\in K$ and $0<|h|,|k|<r$, apply scalar Cauchy's formula to $g=f\circ\Phi$ on the circle $|w-z|=2r$. Subtracting the two difference quotient formulas gives

$$Q(g;z,h)-Q(g;z,k)=\frac{h-k}{2\pi i}\int_{|w-z|=2r}\frac{g(w)\,dw}{(w-z)(w-z-h)(w-z-k)}.$$

The modulus is at most $B\|f\||h-k|/r^2$. Linearity identifies the left side with evaluation by $f$ on the vector quotient difference. Taking the supremum over the dual unit ball gives (5) with $M=B/r^2$.

It follows that the quotients are Cauchy as $h\to0$. Completeness gives a limit along any sequence approaching zero through nonzero increments. Applying the estimate across any two such sequences shows their limits coincide, so the full norm derivative exists. Differentiability implies continuity because the increment is $hQ(\Phi;z,h)$. Letting $k\to0$ in the bound gives $\|Q(\Phi;z,h)-\Phi'(z)\|\leq M|h|$ uniformly for $z\in K$.

Conversely a bounded functional commutes with a norm limit, hence $(f\circ\Phi)'=f\circ\Phi'$. Since the derivative of a scalar analytic function is analytic, $\Phi'$ is weakly analytic and the argument already proved gives norm analyticity of $\Phi'$.
