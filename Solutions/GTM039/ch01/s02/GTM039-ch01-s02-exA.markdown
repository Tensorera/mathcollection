# GTM039 · 1.2.A

- **Statement:** [ch01-s02-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s02-ex01-exercises.tex)
- **Status:** Solved

$|A|=(A^\ast A)^{1/2}$ is a continuous function of $A^\ast A\in C^\ast (A)$, so $|A|\in C^\ast (A)$. For all $x$,

```math
(A^*Ax,x)=\|Ax\|^2\ge\varepsilon^2\|x\|^2,
```

so the spectrum of the self-adjoint operator $A^\ast A$ lies in $[\varepsilon^2,\infty)$. So $|A|$ has its spectrum in $[\varepsilon,\infty)$, and $|A|^{-1}=g(A^\ast A)$ with $g(t)=t^{-1/2}$ continuous on $\mathop{\mathrm{sp}}(A^\ast A)$. Hence $|A|^{-1}\in C^\ast (A)$. From $A=U|A|$ we get $U=A|A|^{-1}\in C^\ast (A)$. $\blacksquare$
