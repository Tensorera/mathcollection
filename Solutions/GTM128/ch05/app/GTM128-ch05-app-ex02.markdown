# GTM128 · A.2

- **Statement:** [ch05-s06-ex02-problems.tex](../../../../ConvertedLatex%28EN%29/GTM128/chapters/ch05-s06-ex02-problems.tex)
- **Status:** Solved

Let $T=|\sin x|$, $s(x)=\mathop{\mathrm{sgn}}(\sin x)$ and $S=\sum_{n\in\mathbb Z}\delta(x-n\pi)$. $T$ is continuous and piecewise smooth, so $T'=s\cos x$. At $x=n\pi$, $s\cos x$ jumps from $-1$ to $1$: near $n\pi$, $T=|\sin(x-n\pi)|$. So

```math
T'=\mathop{\mathrm{sgn}}(\sin x)\cos x,\qquad T''=-T+2S .
```

By induction, for $m\ge1$,

```math
T^{(2m)}=(-1)^m|\sin x|+2\sum_{i=0}^{m-1}(-1)^iS^{(2m-2-2i)},\qquad T^{(2m+1)}=(-1)^m\mathop{\mathrm{sgn}}(\sin x)\cos x+2\sum_{i=0}^{m-1}(-1)^iS^{(2m-1-2i)},
```

where $S^{(l)}=\sum_n\delta^{(l)}(x-n\pi)$. (Induction: differentiate $T^{(2m)}$ twice and insert $T''=-T+2S$: $T^{(2m+2)}=(-1)^{m+1}T+(-1)^m2S+2\sum_{i\lt m}(-1)^iS^{(2m-2i)}$.) $\square$
