# §10.2 North–south diffeomorphism of the circle

**Label:** §10.2 North–south diffeomorphism of the circle

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch10-s03-remarks.tex#L50-L58)

The nonwandering set consists of the two fixed poles. Every invariant probability is therefore $p\delta_N+(1-p)\delta_S$, and a Borel set is conull for every such probability exactly when it contains both poles.

Use the standard trivialization of the tangent bundle of the circle. The derivative acts by $(z,v)\mapsto(Tz,T'(z)v)$. For $v\ne0$ the correct logarithmic formula is

$$\frac1n\log\|D(T^n)_zv\|=\frac{\log|v|}{n}+\frac1n\sum_{i=0}^{n-1}\log|T'(T^iz)|.$$

The source incorrectly places $|v|$ inside every summand. For $z\ne N$, convergence $T^iz\to S$ and continuity of the nonvanishing derivative give the limit $\log|T'(S)|$ by Cesàro convergence. At $N$ the rate is $\log|T'(N)|$. The unique nonzero filtration space is the whole tangent line at every point, and one may take $B=K$.

For the hyperbolic north–south example, $|T'(N)|>1$ and $|T'(S)|<1$, so the function of the exponent is discontinuous at $N$. These strict inequalities require hyperbolicity of the poles. The orbit description alone would allow neutral derivatives, although the computed limit formulas still hold.
