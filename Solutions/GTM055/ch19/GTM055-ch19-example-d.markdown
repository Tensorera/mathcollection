# Chapter 19 · Example D.

**Label:** Example D.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex08-problems.tex#L356-L374)

**Status:** Solved

Write the tent function with a consistent variable as $g(t)=2t$ on $[0,1/2]$, $g(t)=2(1-t)$ on $[1/2,1]$, and zero elsewhere. Let $h_{n,q}(t)=g(2^nt-q+1)=f_{2^n+q}(t)$ for $1\le q\le2^n$. Its support is $[a_{n,q},b_{n,q}]=[(q-1)/2^n,q/2^n]$. It is one at the midpoint $m_{n,q}=(2q-1)/2^{n+1}$ and zero at both endpoints. Other tents of the same level vanish at this midpoint. Every later-level tent vanishes there because it is already a grid point on every finer supporting grid. Thus the unique new term contributing at this midpoint has index $2^n+q$. The upper index $2^{n+q}$ and the reused summation variable in line 367 should be replaced by a partial sum $\sum_{j=2}^{2^n+q}\alpha_jf_j$.

For $f$ continuous with $f(0)=f(1)=0$, start with the zero interpolant. At each level choose

$$\alpha_{2^n+q}=f(m_{n,q})-\frac{f(a_{n,q})+f(b_{n,q})}{2}.$$

Inductively the preceding completed levels interpolate $f$ linearly between the grid points $j/2^n$. On the indicated interval the old midpoint value is the endpoint average. Adding the specified tent adjusts the midpoint to $f(m_{n,q})$, preserves the endpoints and produces linear interpolation on the two halves. Other intervals at the same level are unaffected. This gives the initial coefficients $f(1/2)$, $f(1/4)-f(1/2)/2$ and $f(3/4)-f(1/2)/2$. It also proves uniqueness, since evaluation at each new midpoint forces its coefficient and all later terms vanish there.

After completing the grid of spacing $2^{-n}$, every subsequent partial sum is the linear interpolant at a refinement with maximal interval length at most $2^{-n}$. At a point in such an interval the interpolant is a convex combination of its endpoint values, so its error is at most the modulus of continuity $\omega_f(2^{-n})\to0$. This proves convergence of all partial sums and the Schauder basis assertion for the endpoint-zero subspace.

For general $f\in C([0,1])$, subtract $f(1)t+f(0)(1-t)$ to obtain a member of that subspace. Endpoint evaluation uniquely fixes the first two coefficients, and the preceding construction supplies the rest. Thus adjoining $f_0(t)=t$ and $f_1(t)=1-t$ gives a Schauder basis for the full space. Here the source's $C_0([0,1])$ means the endpoint-zero subspace, a different convention from vanishing at infinity in Chapter 18.
