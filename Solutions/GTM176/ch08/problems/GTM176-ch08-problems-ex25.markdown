# GTM176 · Problem 8-25

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

Write $\odot$ for the Kulkarni–Nomizu product. $g=h_1+h_2$, and by Problem 7-6 and Proposition 8.36

```math
Rm=\tfrac12c_1h_1\odot h_1+\tfrac12c_2h_2\odot h_2,\quad Rc=(n_1-1)c_1h_1+(n_2-1)c_2h_2,\quad S=n_1(n_1-1)c_1+n_2(n_2-1)c_2 .
```

The Schouten tensor is $P=\frac1{n-2}\big(Rc-\frac S{2(n-1)}g\big)=\alpha h_1+\beta h_2$ with

```math
\alpha=\frac1{n-2}\Big((n_1-1)c_1-\frac S{2(n-1)}\Big),\qquad\beta=\frac1{n-2}\Big((n_2-1)c_2-\frac S{2(n-1)}\Big),
```

and $W=Rm-P\odot g=\big(\frac{c_1}2-\alpha\big)h_1\odot h_1+\big(\frac{c_2}2-\beta\big)h_2\odot h_2-(\alpha+\beta)h_1\odot h_2$.

*Coefficient of $h_1\odot h_1$:* multiplied by $2(n-1)(n-2)$ it is $(n-1)(n-2)c_1-2(n-1)(n_1-1)c_1+S$. The coefficient of $c_1$ is $(n-1)(n-2n_1)+n_1(n_1-1)=(n_1+n_2-1)(n_2-n_1)+n_1^2-n_1=n_2^2-n_2$, and that of $c_2$ is $n_2(n_2-1)$. So it is $n_2(n_2-1)(c_1+c_2)$. *Coefficient of $h_2\odot h_2$:* by symmetry $n_1(n_1-1)(c_1+c_2)$.

*Coefficient of $h_1\odot h_2$:* $-(\alpha+\beta)\cdot2(n-1)(n-2)=-2(n-1)\big((n_1-1)c_1+(n_2-1)c_2\big)+2S$. The coefficient of $c_1$ is $-2(n_1-1)(n-1-n_1)=-2(n_1-1)(n_2-1)$, the same for $c_2$. So it is $-2(n_1-1)(n_2-1)(c_1+c_2)$.

This is the stated formula.

**Conformal flatness.** $n\ge4$, so by Theorem 7.37 $M$ is locally conformally flat if and only if $W=0$. If $c_2=-c_1$, $W=0$. If $c_1+c_2\neq0$, evaluate on orthonormal vectors $e_1,e_2$ tangent to $M_1$: $(h_1\odot h_1)(e_1,e_2,e_2,e_1)=2$, the other products vanish, and $W(e_1,e_2,e_2,e_1)=\frac{(c_1+c_2)n_2(n_2-1)}{(n-1)(n-2)}\neq0$. $\blacksquare$
