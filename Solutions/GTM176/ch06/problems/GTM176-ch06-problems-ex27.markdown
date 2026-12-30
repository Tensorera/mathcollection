# GTM176 · Problem 6-27

- **Statement:** [ch06-s10-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch06-s10-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $f$ must be nonnegative, $f:M\to[0,\infty)$: for $M=\mathbb R$, $S=\lbrace 0\rbrace$, $f(x)=x$ all hypotheses as printed hold, but $f(x)\ne\lvert x\rvert$ for $x\lt 0$. Without the sign condition the conclusion is $\lvert f(x)\rvert=d_g(x,S)$
- **Check:** we prove $\lvert f(x)\rvert=d_g(x,S)$

Let $h=|f|$. It is continuous, $h^{-1}(0)=S$, and on $M\setminus S$ it is smooth (locally $\pm f$) with unit gradient. For $x\in S$ both sides are $0$. Let $x\in M\setminus S$, $h(x)=c\gt 0$.

**$d_g(x,S)\le c$ (and $S\neq\varnothing$).** Let $\sigma:[0,b)\to M\setminus S$ be the maximal integral curve of $-\mathop{\mathrm{grad}}h$ with $\sigma(0)=x$. It has unit speed, and $\frac d{dt}h(\sigma(t))=-|\mathop{\mathrm{grad}}h|^2=-1$, so $h(\sigma(t))=c-t$. As $h\gt 0$ on $M\setminus S$, $b\le c$. $\sigma$ is Lipschitz, so by completeness of $M$, $\sigma(t)\to z\in M$ as $t\nearrow b$, and $h(z)=c-b$. If $b\lt c$, then $z\in M\setminus S$, and $\sigma([0,b))$ is contained in the compact subset $\sigma([0,b))\cup\lbrace z\rbrace$ of $M\setminus S$, contradicting the escape lemma. So $b=c$, $h(z)=0$, $z\in S$, and $d_g(x,S)\le d_g(x,z)\le c$.

**$d_g(x,S)\ge c$.** Let $\gamma:[0,1]\to M$ be an admissible curve from $x$ to a point of $S$, and let $t_1$ be the first time with $\gamma(t_1)\in S$. On $[0,t_1)$, $\big|\frac d{dt}h(\gamma(t))\big|=|\langle\mathop{\mathrm{grad}}h,\gamma'\rangle|\le|\gamma'(t)|$. So $c=h(\gamma(0))-h(\gamma(t_1))\le L(\gamma)$. Taking the infimum, $c\le d_g(x,S)$. $\blacksquare$
