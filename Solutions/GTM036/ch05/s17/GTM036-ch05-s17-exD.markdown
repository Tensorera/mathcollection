# GTM036 · 17D

- **Statement:** [ch05-ex02-problems.tex · 17D](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex02-problems.tex)
- **Status:** Solved

Fix a closed disk of radius $2r$ inside the domain about $z$. Every scalarized quotient $f(y(\zeta))$ extends analytically across zero by scalar analyticity. Hence the punctured-disk quotient family is weakly bounded and therefore bounded by 17.5. For a continuous seminorm $p$ let $M$ bound it on this family. Each functional dominated by $p$ gives a scalar analytic quotient bounded by $M$ including at zero. Cauchy's derivative estimate bounds its derivative on the radius-$r$ disk by $M/r$. Integrating along segments then taking the supremum over these functionals by Hahn–Banach gives
```math
p(y(u)-y(v))\le (M/r)\vert u-v\vert
```
for nonzero inner arguments. Thus along any sequence approaching zero the quotients are Cauchy and converge by sequential completeness. Interleaving shows all limits coincide by Hausdorffness. First countability of the parameter disk yields the full derivative limit, also justifying the scalar criterion.
