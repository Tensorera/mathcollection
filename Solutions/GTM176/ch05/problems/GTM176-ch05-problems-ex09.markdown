# GTM176 · Problem 5-9

- **Statement:** [ch05-s17-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch05-s17-ex01-problems.tex)
- **Status:** Solved

Normal coordinates centered at $p$ are those for which $\varphi^{-1}(x)=\exp_p(x^ib_i)$ on $\varphi(U)$ with an orthonormal basis $(b_i)$ of $T_pM$.

**Necessity.** Let the chart be normal. $g_{ij}(p)=\delta_{ij}$ by Proposition 5.24(b). For $x\in\varphi(U)$, the curve $\gamma(t)=tx$, $0\le t\le1$, lies in $\varphi(U)$ and is a geodesic (Proposition 5.24(c)). The geodesic equation is $\Gamma_{ij}^k(tx)x^ix^j=0$; at $t=1$: $x^ix^j\Gamma_{ij}^k(x)=0$.

**Sufficiency.** Suppose $g_{ij}(p)=\delta_{ij}$ and the identity holds. For $x\in\varphi(U)$ and $0\le t\le1$, $tx\in\varphi(U)$ since $\varphi(U)$ is star-shaped. The curve $\gamma(t)=tx$ satisfies $\ddot\gamma^k+\Gamma_{ij}^k(tx)x^ix^j=0$: for $t\neq0$, $x^ix^j\Gamma^k_{ij}(tx)=t^{-2}(tx^i)(tx^j)\Gamma_{ij}^k(tx)=0$, and for $t=0$ by continuity. So $\gamma$ is a geodesic with $\gamma(0)=p$ and initial velocity $x^i\partial_i|_ p$. Therefore $\varphi^{-1}(x)=\gamma(1)=\exp_p(x^i\partial_i|_ p)$. The basis $b_i=\partial_i|_ p$ is orthonormal. So $\varphi^{-1}$ is the composition of $x\mapsto x^ib_i$ with $\exp_p$, which is a diffeomorphism from the star-shaped open set $\lbrace x^ib_i:x\in\varphi(U)\rbrace$ onto $U$. So $U$ is a normal neighborhood and $\varphi$ is a normal coordinate chart. $\blacksquare$
