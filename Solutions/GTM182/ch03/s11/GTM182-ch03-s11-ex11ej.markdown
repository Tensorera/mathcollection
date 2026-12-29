# GTM182 · 11.XI(e)–(j)

- **Statement:** [ch10-nonlinear-oscillations-we-consider-the-differential-equation.tex](../../../../ConvertedLatex%28EN%29/GTM182/chapters/ch10-nonlinear-oscillations-we-consider-the-differential-equation.tex)
- **Status:** Solved
- **Statement corrected:** yes, see [CORRECTIONS.md](../../CORRECTIONS.md)

**(e)** On the quarter oscillation $x$ increases from $0$ to $r$ and $\dot x=\sqrt{2(H(r)-H(x))}$. Integrating $dt=dx/\dot x$ gives the formula. The integral converges at $s=r$, because $H(r)-H(s)\sim h(r)(r-s)$ with $h(r)\gt 0$.

**(f)** Let the oscillation start at $t=0$ in $(0,v_0)$. At $t=V$ it reaches the maximum $r$. By (d) with $d=V$, $x(V+t)=x(V-t)$, so $x(2V)=0$, with $\dot x(2V)=-v_0$. By (d) with $c=2V$, $x(2V+t)=-x(2V-t)$. So on $[2V,4V]$ the motion is the mirror image of the first half, and $x(4V)=-x(0)=0$, $\dot x(4V)=\dot x(0)=v_0$. Hence $x$ has the period $4V$. It is the smallest period: in $(0,4V)$, $x$ vanishes only at $2V$, where $\dot x\ne v_0$.

**(g)** For $0\le s\lt r$

```math
H(r)-H(s)=\int_s^rh\,dx\le\int_s^rh^*dx=H^*(r)-H^*(s),
```

so $V(r)\ge V^\ast (r)$. If $h(c)\lt h^\ast (c)$ and $r\ge c$, then by continuity $h\lt h^\ast$ near $c$, so the inequality is strict for all $s\lt c$. The integrands then differ on $(0,c)$, and since $V(r)\lt \infty$, $V(r)\gt V^\ast (r)$.

**(h)** Let $q\gt 1$. With $s=q\sigma$

```math
V(qr)=\frac1{\sqrt2}\int_0^r\frac{q\,d\sigma}{\sqrt{H(qr)-H(q\sigma)}}=\frac1{\sqrt2}\int_0^r\frac{d\sigma}{\sqrt{q^{-2}\big(H(qr)-H(q\sigma)\big)}} .
```

By the generalized mean value theorem with $f(x)=H(qx)$, $g(x)=q^2H(x)$, for each $\sigma\lt r$ there is a $\tau\in(\sigma,r)$ with

```math
\frac{H(qr)-H(q\sigma)}{q^2\big(H(r)-H(\sigma)\big)}=\frac{q\,h(q\tau)}{q^2h(\tau)}=\frac{h(q\tau)/(q\tau)}{h(\tau)/\tau} .
```

If $h(x)/x$ is weakly [strongly] increasing, the right side is $\ge1$ [$\gt 1$], so $V(qr)\le V(r)$ [$\lt$]. If $h(x)/x$ is decreasing, the inequalities are reversed.

*Example $h(x)=x^\alpha$ for $x\gt 0$.* $H(x)=\frac{x^{\alpha+1}}{\alpha+1}$, and with $s=r\sigma$

```math
V(r)=\gamma\,r^{(1-\alpha)/2},\qquad\gamma=\sqrt{\frac{\alpha+1}2}\int_0^1\frac{d\sigma}{\sqrt{1-\sigma^{\alpha+1}}}=\sqrt{\frac\pi{2(\alpha+1)}}\;\frac{\Gamma\big(\frac1{\alpha+1}\big)}{\Gamma\big(\frac1{\alpha+1}+\frac12\big)} .
```

So $V$ is decreasing for $\alpha\gt 1$, constant ($=\frac\pi2$) for $\alpha=1$, and increasing for $\alpha\lt 1$, as it must be.

**(i)** Let $\omega\gt 0$ and $0\lt \varepsilon\lt \omega^2$. For $0\lt x\le r_0(\varepsilon)$ we have $(\omega^2-\varepsilon)x\le h(x)\le(\omega^2+\varepsilon)x$. For $h(x)=\kappa^2x$, $V=\frac1\kappa\int_0^r\frac{ds}{\sqrt{r^2-s^2}}=\frac\pi{2\kappa}$. So by (g)

```math
\frac\pi{2\sqrt{\omega^2+\varepsilon}}\le V(r)\le\frac\pi{2\sqrt{\omega^2-\varepsilon}}\qquad(0<r\le r_0(\varepsilon)),
```

and $V(r)\to\frac\pi{2\omega}$ as $r\to0$.

**(j)** Here $h(x)=a\sin x$ and $H(x)=a(1-\cos x)=2a\sin^2\frac x2$, $0\lt r\lt \pi$. (The letter $a_0$ in the first integral of the printed statement is the constant $a$ of X.(d), and the factor in front of the second integral is $1/\sqrt a$; see the corrections.) So

```math
V(r)=\frac1{2\sqrt a}\int_0^r\frac{ds}{\sqrt{\sin^2\frac r2-\sin^2\frac s2}} .
```

With $k=\sin\frac r2$ and $\sin\frac s2=k\sin u$ we have $\frac12\cos\frac s2\thinspace ds=k\cos u\thinspace du$, the root becomes $k\cos u$, and $\cos\frac s2=\sqrt{1-k^2\sin^2u}$. Hence

```math
V(r)=\frac1{\sqrt a}\int_0^{\pi/2}\frac{du}{\sqrt{1-k^2\sin^2u}} .
```

Expand $(1-z)^{-1/2}=1+\frac12z+\frac38z^2+\cdots$ with $z=k^2\sin^2u$ and use $\int_0^{\pi/2}\sin^2u\thinspace du=\frac\pi2\cdot\frac12$, $\int_0^{\pi/2}\sin^4u\thinspace du=\frac\pi2\cdot\frac38$. This gives

```math
V(r)=\frac\pi{2\sqrt a}\Big(1+\tfrac14k^2+\tfrac9{64}k^4+\cdots\Big),\qquad a_1=\tfrac14,\quad a_2=\tfrac9{64} .
```

The period is $4V$, and that of the linearized equation is $4\cdot\frac\pi{2\sqrt a}$. The relative increase $\frac14k^2+\frac9{64}k^4+\cdots$ is

| $r$ | $5^\circ$ | $10^\circ$ | $15^\circ$ | $20^\circ$ |
|---|---|---|---|---|
| increase | $0.048\thinspace \%$ | $0.191\thinspace \%$ | $0.430\thinspace \%$ | $0.767\thinspace \%$ |
