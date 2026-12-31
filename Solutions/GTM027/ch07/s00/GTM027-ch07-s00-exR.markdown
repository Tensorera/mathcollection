# GTM027 · Chapter 7 · R

- **Statement:** [ch07-ex01-problems.tex, R](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch07-ex01-problems.tex)
- **Status:** Solved

(a)(i) For nonzero $f$ put $q=f^2/\|f\|^2$. In the Banach algebra of continuous real functions (uniform limits preserve continuity), $\|1-q\|\le1$. Use 7.Q(c), the square-root lemma despite the printed pointer to 7.P. Its constant-free polynomials in $q$ converge to $\sqrt q$ since the scalar series gives the nonnegative root on $[0,1]$ including zero by 7.Q(b). Rescale to obtain $|f|$. Zero is immediate.

(ii) The closure is a subalgebra by continuity of the operations. Part (i) and $(f+g\pm|f-g|)/2$ make this closure stable under finite maxima and minima.

(iii) For fixed $x$ and each $y$ choose a member matching the target $f$ at both points. For $y=x$ use any second point. The open sets where these functions are below $f+\epsilon$ cover by agreement at $y$. The minimum of a finite subcover's functions lies in the closure, equals $f(x)$ at $x$ and is everywhere below $f+\epsilon$. As $x$ varies the opens where these minima exceed $f-\epsilon$ cover. Take a finite subcover and the maximum of the corresponding minima for the uniform approximation. Constants and point separation suffice since affine rescaling of a distinguishing function interpolates any pair.

(b) Unite finitely many compact test sets into one compact set and apply (a) to the restriction algebra with the smallest tolerance. Lift the approximant by the definition of restriction. On a singleton test exact interpolation follows by using another point if available.

In both parts the literal two-point condition is vacuous for singleton $X$, where the zero algebra is a counterexample. One needs a nonzero value there. The empty space is trivial.
