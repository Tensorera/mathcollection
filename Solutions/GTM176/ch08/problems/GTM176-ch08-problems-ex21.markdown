# GTM176 · Problem 8-21

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

$Q(x)=\sum_{i,j}A_{ij}x^ix^j$ (with $A_{ij}=\langle Ae_j,e_i\rangle$). For $i\neq j$ the map in the hint, replacing $(x^i,x^j)$ by $(x^j,-x^i)$, is an isometry of $\mathbb S^{n-1}$ and takes the function $x^ix^j$ to $-x^ix^j$. So $\int x^ix^j\thinspace dV=0$. An isometry permuting the coordinates shows that $\int(x^i)^2dV$ is the same for all $i$; the sum over $i$ is $\int1\thinspace dV=\mathop{\mathrm{Vol}}(\mathbb S^{n-1})$. So $\int(x^i)^2dV=\frac1n\mathop{\mathrm{Vol}}(\mathbb S^{n-1})$, and

```math
\int_{\mathbb S^{n-1}}Q\,dV_{\mathring g}=\sum_iA_{ii}\frac1n\mathop{\mathrm{Vol}}(\mathbb S^{n-1})=\frac1n(\mathop{\mathrm{tr}}A)\mathop{\mathrm{Vol}}(\mathbb S^{n-1}).
```

(For $n=1$, $\mathbb S^0=\lbrace \pm1\rbrace$ with the counting measure, and the formula is $2A_{11}=2A_{11}$.) $\blacksquare$
