# GTM176 · Problem 3-8

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** on the right side of the formula for the action $z$ should be $w$. The metric of the Poincaré disk of radius 1 is $\breve g=\dfrac{4(du^2+dv^2)}{(1-u^2-v^2)^2}$; the factor 4 is missing (it does not affect the statements)

Let $A=\begin{pmatrix}\alpha&\beta\cr \bar\beta&\bar\alpha\end{pmatrix}$, $\Delta=|\alpha|^2-|\beta|^2\gt 0$, $w'=A\cdot w=\dfrac{\alpha w+\beta}{\bar\beta w+\bar\alpha}$.

**Action.** $G$ is a group: the product of two such matrices has the same form, and the determinants $\Delta$ multiply. For $|w|\lt 1$, $|\bar\beta w|\lt |\bar\alpha|$, so the denominator is not zero. We have

```math
|\bar\beta w+\bar\alpha|^2-|\alpha w+\beta|^2=(|\alpha|^2-|\beta|^2)(1-|w|^2),
```

since the mixed terms $2\mathop{\mathrm{Re}}(\bar\beta w\alpha)$ and $2\mathop{\mathrm{Re}}(\alpha w\bar\beta)$ are equal. So

```math
1-|w'|^2=\frac{\Delta(1-|w|^2)}{|\bar\beta w+\bar\alpha|^2}>0,
```

and $w'\in\mathbb B^2$. As in Problem 3-7, these fractional linear maps define a smooth action.

**Isometric, orientation-preserving.** $\dfrac{dw'}{dw}=\dfrac{\alpha\bar\alpha-\beta\bar\beta}{(\bar\beta w+\bar\alpha)^2}=\dfrac{\Delta}{(\bar\beta w+\bar\alpha)^2}\neq0$, so the map is holomorphic and preserves orientation, and

```math
\frac{|dw'|^2}{(1-|w'|^2)^2}=\frac{\Delta^2|dw|^2}{|\bar\beta w+\bar\alpha|^4}\cdot\frac{|\bar\beta w+\bar\alpha|^4}{\Delta^2(1-|w|^2)^2}=\frac{|dw|^2}{(1-|w|^2)^2}.
```

**Transitive.** For $w_0\in\mathbb B^2$ take $\alpha=1$, $\beta=w_0$: $A\in G$ and $A\cdot0=\beta/\bar\alpha=w_0$. $\blacksquare$
