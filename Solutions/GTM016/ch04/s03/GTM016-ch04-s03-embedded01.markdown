# §4.3 — Unnumbered exercise on partial differentiation

**Label:** §4.3, unnumbered exercise at line 103

[Source](../../../../ConvertedLatex%28EN%29/GTM016/chapters/ch04-s03-separably-generated-algebraic-function-fields.tex#L103) · [Defining formulas](../../../../ConvertedLatex%28EN%29/GTM016/chapters/ch04-s03-separably-generated-algebraic-function-fields.tex#L79)

**Status:** Solved

Let $R=k[x_1,\ldots,x_d]$ with the $x_i$ algebraically independent and $K=k(x_1,\ldots,x_d)$. Fix $j$. Define $D(x^e)=e_jx^{e-\mathbf e_j}$ when $e_j>0$, and $D(x^e)=0$ when $e_j=0$. Unique polynomial expansion makes its $k$-linear extension well defined on $R$. This is the formula in the text, with the zero-exponent terms omitted. On monomials, the equality $(e+f)_j=e_j+f_j$ gives $D(x^ex^f)=D(x^e)x^f+x^eD(x^f)$. Distributivity extends the product rule to $R$.

For $u,v\in R$ with $v\ne0$ put $D(u/v)=(vD(u)-uD(v))/v^2$. Replacing both $u,v$ by $hu,hv$ for $h\ne0$ multiplies the numerator and denominator by $h^2$, since the terms involving $D(h)$ cancel. Equal fractions $u/v=w/z$ become identical after passing to the common denominator $vz$. Hence the definition is independent of the representation.

For fractions with the same denominator, additivity and $k$-linearity follow by linearity of the numerator in $u$. A common denominator proves them in general. For products the polynomial product rule gives

```math
\begin{aligned}
D\left(\frac{uw}{vz}\right)
&=\frac{vz(wD(u)+uD(w))-uw(zD(v)+vD(z))}{v^2z^2}\\
&=D(u/v)\,(w/z)+(u/v)\,D(w/z).
\end{aligned}
```

Thus $D$ is a $k$-derivation of $K$, and $D(x_i)=\delta_{ij}$ by construction. The denominator in the fraction formula must be nonzero, as required for an element of $K$.
