# GTM128 · A.15

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

**Distribution of order $\le1$.** By the mean value theorem $|\varphi(\frac1n)-\varphi(0)|\le\frac1n\max_{[0,1]}|\varphi'|$. So the series converges absolutely and $|l(\varphi)|\le\sum\frac1{n^2}\max_{[0,1]}|\varphi'|$.

**Not of order $0$.** For $N\ge1$ let $\varphi_N\in C_0^\infty(]0,2[)$, $0\le\varphi_N\le1$, $\varphi_N=1$ on a neighborhood of $[\frac1N,1]$ and $\varphi_N=0$ on a neighborhood of $[0,\frac1{N+1}]$. Then

```math
l(\varphi_N)=\sum_{n=1}^N\frac1n\to\infty,\tag{1}
```

while $\max|\varphi_N|=1$. So the order is $1$.

**Support.** If $\varphi=0$ in a neighborhood of $E=\lbrace 0\rbrace \cup\lbrace \frac1n:n\ge1\rbrace$, then $l(\varphi)=0$. $E$ is closed, so $\mathop{\mathrm{supp}}l\subset E$. For $\varphi$ supported near $\frac1n$, away from the other points of $E$, $l(\varphi)=\frac1n\varphi(\frac1n)$. So $\frac1n\in\mathop{\mathrm{supp}}l$, and since the support is closed, $0\in\mathop{\mathrm{supp}}l$. So $\mathop{\mathrm{supp}}l=\lbrace 0\rbrace \cup\lbrace \frac1n:n=1,2,\dots\rbrace$.

**No estimate by the values on the support.** On $\mathop{\mathrm{supp}}l$ the function $\varphi_N$ above takes only the values $0$ and $1$, and $\varphi_N'=0$ at all points of $\mathop{\mathrm{supp}}l$, because $\varphi_N$ is constant near each of them. So $\max_{\mathop{\mathrm{supp}}l}(|\varphi_N|+|\varphi_N'|)=1$, but $l(\varphi_N)\to\infty$ by (1). So there is no constant $c$ with the stated property. $\square$
