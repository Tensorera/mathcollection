# GTM176 · Problem 7-11

- **Statement:** [ch07-s08-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch07-s08-ex01-problems.tex)
- **Status:** Solved

**The Laplacian of $\widetilde g=e^{2f}g$.** $\sqrt{\det\widetilde g}=e^{nf}\sqrt{\det g}$, $\widetilde g^{ij}=e^{-2f}g^{ij}$, so by Proposition 2.46

```math
\widetilde\Delta u=\frac{e^{-nf}}{\sqrt{\det g}}\partial_i\big(e^{(n-2)f}\sqrt{\det g}\,g^{ij}\partial_ju\big)=e^{-2f}\big(\Delta u+(n-2)\langle df,du\rangle\big).
```

**The operator.** Let $c=\frac{4(n-1)}{n-2}$ and $a=\frac{n-2}2$, so $ca=2(n-1)$. By (7.46)

```math
e^{2f}\widetilde Lu=-c\Delta u-c(n-2)\langle df,du\rangle+\big(S-2(n-1)\Delta f-(n-1)(n-2)|df|^2\big)u .
```

On the other hand $\Delta(e^{af}u)=e^{af}\big(\Delta u+2a\langle df,du\rangle+(a\Delta f+a^2|df|^2)u\big)$, so

```math
e^{-af}L(e^{af}u)=-c\Delta u-2ac\langle df,du\rangle-(ac\Delta f+a^2c|df|^2)u+Su .
```

$2ac=4(n-1)=c(n-2)$, $ac=2(n-1)$, $a^2c=(n-1)(n-2)$. So $e^{2f}\widetilde Lu=e^{-af}L(e^{af}u)$, i.e. $e^{\frac{n+2}2f}\widetilde Lu=L(e^{\frac{n-2}2f}u)$.

**The Yamabe equation.** Every metric conformal to $g$ is $\widetilde g=e^{2f}g=\varphi^{4/(n-2)}g$ with $\varphi=e^{\frac{n-2}2f}\gt 0$. For $u\equiv1$: $\widetilde L1=\widetilde S$, so $\varphi^{\frac{n+2}{n-2}}\widetilde S=L\varphi$. So $\widetilde S\equiv\lambda$ if and only if $L\varphi=\lambda\varphi^{\frac{n+2}{n-2}}$. $\blacksquare$
