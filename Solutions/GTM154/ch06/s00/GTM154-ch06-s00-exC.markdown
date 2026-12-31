# GTM154 · Chapter 6 · C.

- **Statement:** [ch04-s05-ex02-problems.tex · C.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch04-s05-ex02-problems.tex)
- **Status:** Solved

(i) Solving gives $q=p/(p-1)$. For $v\ge0$ the derivative $u^{p-1}-v$ changes from nonpositive to nonnegative at $u=v^{1/(p-1)}$ on the nonnegative ray. The minimum of $u^p/p-uv$ is thus $-v^q/q$. Apply this inequality to moduli normalized by their respective norms and sum. The normalized sum of products is at most $1/p+1/q=1$, proving Hölder by the scalar triangle inequality and rescaling. Zero vectors are immediate.

For $z=x+y$, multiply the coordinate triangle bound by $|z_i|^{p-1}$ and sum. Hölder gives
$\|z\|_p^p\le(\|x\|_p+\|y\|_p)\|z\|_p^{p-1}$
since $(p-1)q=p$. Cancel for nonzero $z$, with zero automatic. Homogeneity and separation follow from the powers of moduli.

(ii) Two distinct coordinate units have sum of size $2^{1/p}>2$ for $p<1$. In dimension one the expression is always modulus.

(iii) For nonzero $a$ normalize to $p$-size one. Each modulus is at most one so raising the exponent cannot increase the sum beyond one. Rescaling gives monotonicity. The bounds $\|a\|_\infty\le\|a\|_p\le n^{1/p}\|a\|_\infty$ give the limit including zero.
