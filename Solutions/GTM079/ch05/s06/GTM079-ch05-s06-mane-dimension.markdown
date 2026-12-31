# §5.6 — Mañé’s dimension assertions

**Label:** §5.6 — Mañé’s dimension assertions

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-expansive-homeomorphisms.tex#L254)

The finite-dimensional conclusion follows using Fathi's adapted metric theorem for expansive homeomorphisms of compact metric spaces. This external theorem supplies a compatible metric $\rho$, a number $\lambda>1$ and a threshold $b>0$ such that

$\max\{\rho(Tx,Ty),\rho(T^{-1}x,T^{-1}y)\}\ge\min\{\lambda\rho(x,y),b\}$.

Choose a finite cover of $r$ sets of $\rho$-diameter at most $a<b$. If two points have corresponding images in common cover members for times $-n$ through $n$, their distances throughout this window are at most $a$. The metric inequality applied at interior times bounds distances on the window shortened at both ends by $a/\lambda$. Iterating gives initial distance at most $a\lambda^{-n}$. Thus $X$ has a cover by at most $r^{2n+1}$ sets of diameter at most $a\lambda^{-n}$. Its Hausdorff dimension is at most $2\log r/\log\lambda$, by summing diameter powers for larger exponents. The standard inequality between covering and Hausdorff dimensions gives finite covering dimension.

For a minimal subsystem of a finite-alphabet shift the second assertion follows from the clopen cylinder basis, which restricts to a clopen basis of the subsystem. In general Theorem 5.24 only provides a surjective symbolic factor map, which need not preserve zero-dimensionality. The general zero-dimensionality of minimal sets attributed to Mañé has not been proved here.
