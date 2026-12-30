# GTM128 · A.1

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved
- **Statement issue:** The problems A.1–A.15 belong to the appendix, "A Crash Course in Distribution Theory".

**$j$ even:** $|x|^j=x^j$ is a polynomial, so $(\frac d{dx})^k|x|^j=\frac{j!}{(j-k)!}x^{j-k}$ for $k\le j$ and $0$ for $k\gt j$.

**$j$ odd:** $|x|^j=x^j\mathop{\mathrm{sgn}}x$. If $g\in C^1$ and $g(0)=0$, $(g\mathop{\mathrm{sgn}}x)'=g'\mathop{\mathrm{sgn}}x+2g(0)\delta=g'\mathop{\mathrm{sgn}}x$. So

```math
\Bigl(\frac d{dx}\Bigr)^k|x|^j=\begin{cases}\dfrac{j!}{(j-k)!}x^{j-k}\mathop{\mathrm{sgn}}x,&k\le j,\\[1mm]2\,j!\,\delta^{(k-j-1)},&k\ge j+1.\end{cases}
```

For $k=j$ this is $j!\mathop{\mathrm{sgn}}x$, and $(\mathop{\mathrm{sgn}}x)'=2\delta$. For example $|x|'=\mathop{\mathrm{sgn}}x$, $|x|''=2\delta$, $|x|'''=2\delta'$. $\square$
