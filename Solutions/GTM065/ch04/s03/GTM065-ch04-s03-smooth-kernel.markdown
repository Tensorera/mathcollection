# Example after Definition 3.1 — rapid decay of a smooth kernel symbol

**Label:** Example after Definition 3.1 — rapid decay of a smooth kernel symbol

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch04-s03-pseudodifferential-operators.tex#L63)

For $p(x,\xi)=\int e^{i(y-x)\cdot\xi}K(x,y)dy$ fix a compact set of $x$ values. Interpret compact support in the second variable as a common compact support there, at least locally uniformly in $x$. Fourier inversion of a test function and Fubini give $Lu(x)=\int e^{ix\cdot\xi}p(x,\xi)\hat u(\xi)d\xi$.

Applying $\partial_x^\beta\partial_\xi^\alpha$ to the defining integral produces finitely many terms consisting of a polynomial in $\xi$ of degree at most $|\beta|$ times an integral of the same exponential against smooth compactly supported functions of $y$. Their derivatives in $y$ are bounded uniformly on the fixed compact set of $x$ values. Integrating by parts with $(1-\Delta_y)^N$ supplies the factor $(1+|\xi|^2)^{-N}$ to each term. Thus the derivative is bounded by $C_N(1+|\xi|)^{|\beta|-2N}$. Choosing $N$ arbitrarily large proves every estimate (3.2), and choosing it strictly larger also gives convergence to zero after multiplication by any fixed power. This establishes the symbol estimates uniformly, beyond pointwise rapid decay.
