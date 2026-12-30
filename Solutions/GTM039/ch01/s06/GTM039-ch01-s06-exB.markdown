# GTM039 · 1.6.B

- **Statement:** [ch01-s06-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s06-ex01-exercises.tex)
- **Status:** Solved

Let $\pi$ act on $\mathcal H$ and $\sigma$ on $\mathcal K$. For $x\in A$,

```math
\|\pi(x)\xi\|^2=(\pi(x^*x)\xi,\xi)=(\sigma(x^*x)\eta,\eta)=\|\sigma(x)\eta\|^2 .
```

So $U_0:\pi(x)\xi\mapsto\sigma(x)\eta$ is well defined (if $\pi(x)\xi=\pi(y)\xi$, apply this to $x-y$), linear and isometric. Its domain is dense in $\mathcal H$ and its range is dense in $\mathcal K$, because the vectors are cyclic. So $U_0$ extends to a unitary operator $U:\mathcal H\to\mathcal K$. For $x,y\in A$,

```math
U\pi(x)\,\pi(y)\xi=\sigma(xy)\eta=\sigma(x)\,U\pi(y)\xi,
```

so $U\pi(x)=\sigma(x)U$ on a dense set, hence everywhere. $\blacksquare$
