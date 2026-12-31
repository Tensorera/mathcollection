# Chapter 19 · Example F.

**Label:** Example F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L439-L478)

**Status:** Solved

For $z=e^{it}$, arc measure is $dt$ on a period. Thus $\int_Zz^k\,d\theta$ is $2\pi$ for $k=0$ and zero otherwise, by integrating $e^{ikt}$. Put $u_n(z)=z^n/\sqrt{2\pi}$. Its $L_p$ norm is $(2\pi)^{1/p-1/2}$, with $1/\infty=0$. For conjugate exponents $p,q$, Hölder's inequality gives a bounded functional $\alpha_n(f)=\int_Z f u_{-n}\,d\theta$ since $u_{-n}\in L_q$. This also works at $p=1$. The integral identity gives $\alpha_m(u_n)=\delta_{mn}$.

Writing $F(t)=f(e^{it})$, we have $c_n(f)=\alpha_n(f)/\sqrt{2\pi}=(2\pi)^{-1}\int_{-\pi}^{\pi}F(t)e^{-int}\,dt$. Hence $s_N(f)(e^{is})=\sum_{|n|\le N}c_n(f)e^{ins}$. Substitution of the integral and a periodic change of variable give $(2\pi)^{-1}\int_{-\pi}^{\pi}F(s-t)D_N(t)\,dt$, where $D_N(t)=\sum_{|n|\le N}e^{int}$. The change of integration interval is valid because the integrand has period $2\pi$.
