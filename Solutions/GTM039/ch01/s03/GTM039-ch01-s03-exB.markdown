# GTM039 · 1.3.B

- **Statement:** [ch01-s03-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s03-ex01-exercises.tex)
- **Status:** Solved

Let $\dot x$ be the image of $x$ in $A/J$ and $d=\Vert \dot x\Vert =\inf_{\ell\in J}\Vert x+\ell\Vert$. Define $f:\mathbb R\to\mathbb R$ by $f(t)=t$ for $|t|\le d$, $f(t)=d$ for $t\gt d$, $f(t)=-d$ for $t\lt -d$. Then $f$ is continuous and $f(0)=0$, so $f(x)\in A$ (Exercise 1.1.I if $A$ has no unit), and $\Vert f(x)\Vert \le d$.

The quotient map $\phi$ satisfies $\phi(f(x))=f(\phi(x))$, by approximation of $f$ by polynomials vanishing at $0$. Since $\mathop{\mathrm{sp}}(\dot x)\subseteq[-d,d]$, where $f(t)=t$, we get $\phi(f(x))=\dot x$. So $k=f(x)-x\in J$ and $\Vert x+k\Vert =\Vert f(x)\Vert \le d$. By the definition of $d$ also $\Vert x+k\Vert \ge d$. $\blacksquare$
