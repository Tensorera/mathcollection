# GTM176 · Problem 2-28

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

**First formula.** For a 1-form $\omega$: as in Problem 2-22, from $X\lrcorner(\omega\wedge dV_g)=0$ we get $\omega\wedge(X\lrcorner dV_g)=\omega(X)\thinspace dV_g=\langle\omega,X^\flat\rangle dV_g$. By the uniqueness in the definition of the Hodge star, $X\lrcorner dV_g=\ast (X^\flat)$.

**Second formula.** $d\ast (X^\flat)=d(X\lrcorner dV_g)=(\mathop{\mathrm{div}}X)dV_g=\ast (\mathop{\mathrm{div}}X)$. Apply $\ast$ and use $\ast \ast =1$ on 0-forms ($(-1)^{0\cdot n}=1$): $\ast d\ast (X^\flat)=\mathop{\mathrm{div}}X$.

**Third formula,** $n=3$. By definition $\mathop{\mathrm{curl}}X\lrcorner dV_g=d(X^\flat)$, and by the first formula the left side is $\ast ((\mathop{\mathrm{curl}}X)^\flat)$. Apply $\ast$; on 1-forms in dimension 3, $\ast \ast =(-1)^{1\cdot2}=1$. So $(\mathop{\mathrm{curl}}X)^\flat=\ast d(X^\flat)$, i.e. $\mathop{\mathrm{curl}}X=(\ast d(X^\flat))^\sharp$. $\blacksquare$
