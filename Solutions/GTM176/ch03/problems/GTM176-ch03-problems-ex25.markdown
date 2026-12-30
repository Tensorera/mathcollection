# GTM176 · Problem 3-25

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved

Let $\Lambda=\sqrt{R^2-|w|^2}$, so $F(w,t)=(\xi,\tau^1,\tau^2)=\big(\frac{Rw}\Lambda,\frac{R^2\cos t}\Lambda,\frac{R^2\sin t}\Lambda\big)$.

**Image.** $|\xi|^2-|\tau|^2=\frac{R^2|w|^2-R^4}{\Lambda^2}=-R^2$. So $F$ maps into $\mathbb H^{r,1}(R)$. Conversely for $(\xi,\tau)\in\mathbb H^{r,1}(R)$, $|\tau|\ge R\gt 0$; put $w=R\xi/|\tau|$. Then $R^2-|w|^2=\frac{R^2(|\tau|^2-|\xi|^2)}{|\tau|^2}=\frac{R^4}{|\tau|^2}$, so $|w|\lt R$, $\Lambda=R^2/|\tau|$, $\frac{Rw}\Lambda=\xi$ and $\frac{R^2}\Lambda=|\tau|$. Choosing $t$ with $\tau=|\tau|(\cos t,\sin t)$ we get $F(w,t)=(\xi,\tau)$. So $F$ is onto.

**Covering.** The map $\mathbb H^{r,1}(R)\to\mathbb K^r(R)\times\mathbb S^1$, $(\xi,\tau)\mapsto(R\xi/|\tau|,\tau/|\tau|)$, is a diffeomorphism by the above computation, and composed with $F$ it is $(w,t)\mapsto(w,(\cos t,\sin t))$, a smooth covering map. So $F$ is a smooth covering map.

**Metric.** For fixed $t$, with $\sigma=R^2/\Lambda=|\tau|$ the map $w\mapsto(\xi,\sigma)$ is $c^{-1}$ from (3.12), the isometry from $(\mathbb K^r(R),\breve g_R^2)$ to $\mathbb H^r(R)$ with the metric $|d\xi|^2-d\sigma^2$. So $|d\xi|^2-d\sigma^2=\breve g_R^2$. With $\tau=\sigma(\cos t,\sin t)$, $|d\tau|^2=d\sigma^2+\sigma^2dt^2$. Therefore

```math
F^*\overline q^{(r,2)}=|d\xi|^2-|d\tau|^2=(|d\xi|^2-d\sigma^2)-\sigma^2dt^2=\breve g_R^2-f(w)^2dt^2=q,
```

since $\sigma=R^2/\sqrt{R^2-|w|^2}=f(w)$. So $F$ is a pseudo-Riemannian covering. $\blacksquare$
