# GTM182 · D.IX

- **Statement:** [ch03-s02-d-functional-analysis.tex](../../../../ConvertedLatex%28EN%29/GTM182/chapters/ch03-s02-d-functional-analysis.tex)
- **Status:** Solved

Here $(Ku)(x)=\int_a^xu(t)\thinspace dt$, and $\Vert u\Vert =\int_a^b|u|\thinspace dt$ in $L_1(a,b)$.

**Norm.** By Fubini's theorem

```math
\|Ku\|\le\int_a^b\int_a^x|u(t)|\,dt\,dx=\int_a^b(b-t)\,|u(t)|\,dt\le(b-a)\|u\| .
```

For $u_n=n\thinspace \chi_{[a,a+1/n]}$ we have $\Vert u_n\Vert =1$ and $\Vert Ku_n\Vert =\int_a^b(b-t)u_n\thinspace dt\ge b-a-\frac1n$. So $\Vert K\Vert =b-a$. (It is not attained.)

**Weighted norm.** For $\alpha\gt 0$

```math
\|Ku\|_\alpha\le\int_a^b|u(t)|\int_t^be^{-\alpha x}dx\,dt=\int_a^b|u(t)|\,e^{-\alpha t}\,\frac{1-e^{-\alpha(b-t)}}\alpha\,dt\le\frac{1-e^{-\alpha(b-a)}}\alpha\,\|u\|_\alpha .
```

So $\Vert K\Vert _\alpha\le\frac1\alpha\big(1-e^{-\alpha(b-a)}\big)\lt \frac1\alpha$. (With the same $u_n$ one sees that equality holds in the first inequality.)

**$K$ is quasinilpotent.** On $(a,b)$ the weight $e^{-\alpha t}$ lies between two positive constants, so $\Vert \cdot\Vert _\alpha$ is equivalent to $\Vert \cdot\Vert$. The spectral radius is the same for equivalent norms and is not larger than the operator norm. So $r(K)\le\Vert K\Vert _\alpha\lt \frac1\alpha$ for every $\alpha\gt 0$, and $r(K)=0$. (Directly: $(K^nu)(x)=\int_a^x\frac{(x-t)^{n-1}}{(n-1)!}u(t)\thinspace dt$, so $\Vert K^n\Vert \le\frac{(b-a)^n}{n!}$ and $\Vert K^n\Vert ^{1/n}\to0$.) $\square$
