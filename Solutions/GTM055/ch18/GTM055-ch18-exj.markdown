# Chapter 18 · J.

**Label:** J.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L60-L80)

**Status:** Solved

Fix $t_0\in[a,b]$ and put $(Vg)(x)=\int_{t_0}^x g(t)\,dt$. Then $D Vg=g$, $Vg(t_0)=0$ and $\|Vg\|_{(1)}\le(1+b-a)\|g\|_\infty$. Every $f\in C^{(1)}$ has the unique decomposition $f=f(t_0)1+V(f')$. For $\varphi\in(C^{(1)})^*$ set $\alpha=\varphi(1)$. The bounded functional $g\mapsto\varphi(Vg)$ on $C([a,b])$ has a unique representing complex Borel measure $\xi$ by Theorem 18.3 and metrizability. Thus

$$\varphi(f)=\alpha f(t_0)+\int_{[a,b]}f'(t)\,d\xi(t).$$

Conversely this expression is bounded by $|\alpha|\|f\|_\infty+\|\xi\|\|f'\|_\infty$. Testing on one and then on $Vg$ proves uniqueness.

For $k\ge1$, write $u_j(x)=(x-t_0)^j/j!$. Repeated application of the fundamental theorem of calculus gives $f=\sum_{j=0}^{k-1}f^{(j)}(t_0)u_j+V^kf^{(k)}$. For $0\le j\le k$, $\|(V^kg)^{(j)}\|_\infty\le(b-a)^{k-j}\|g\|_\infty/(k-j)!$, proving boundedness of $V^k:C\to C^{(k)}$. Consequently every bounded functional has the unique form

$$\varphi(f)=\sum_{j=0}^{k-1}\alpha_j f^{(j)}(t_0)+\int_{[a,b]}f^{(k)}\,d\xi,$$

where $\alpha_j=\varphi(u_j)$ and $\xi$ represents $g\mapsto\varphi(V^kg)$. These data also give bounded functionals by the norm in Problem 11F. For $k=0$ the usual Riesz representation applies.
