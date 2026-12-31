# GTM027 · Chapter 3 · X

- **Statement:** [ch03-ex01-problems.tex, X](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch03-ex01-problems.tex)
- **Status:** Solved

(a) Fixed scalar multiplication is continuous by insertion and inverted by multiplication by the reciprocal.

(b) Vector laws hold coordinatewise. Difference and scalar multiplication have continuous components by projections followed by the factor operations, so are continuous.

(c) Operations restrict continuously to $Y$. Quotient addition and inversion are continuous by 3.U. Scalar multiplication descends since $Y$ is linear and is continuous since the projection times the real identity is open continuous surjective by rectangles, hence quotient.

(d) Necessity follows from closed real singletons. If continuity fails at $x$, choose a net in $K$ tending to $x$ with values outside a fixed $\epsilon$-interval about $f(x)$ by choosing one witness per shrinking neighborhood. One side occurs cofinally. Restrict there and set $c=f(x)\pm\epsilon$ on that side. Then

```math
t_i=(c-f(x))/(f(x_i)-f(x))\in[0,1],\qquad y_i=x+t_i(x_i-x)
```

belongs to $K$ in the second expression and has value $c$. Pass to a subnet with $t_i$ convergent by compactness. Then $y_i\to x$ along it by continuity of operations, contradicting closedness of the level.

(e) Every nonempty level is a translate of the kernel, so apply (d) to the whole space.
