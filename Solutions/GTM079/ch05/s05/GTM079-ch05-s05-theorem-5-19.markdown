# Theorem 5.19 (Topogical Discrete Spectrum Theorem)

**Label:** Theorem 5.19 (Topogical Discrete Spectrum Theorem)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s06-remarks.tex#L148-L156)

The heading retains the source spelling. Necessity follows by pulling eigenfunctions back along a conjugacy. Suppose conversely that the eigenvalue groups coincide, and denote the common group by $L$.

(1) Choose basepoints $x_0,y_0$ and for each $\lambda\in L$ normalize the respective eigenfunctions $f_\lambda,g_\lambda$ to take value $1$ there. Uniqueness of normalized eigenfunctions gives $f_\lambda f_\mu=f_{\lambda\mu}$ and the identical rule for $g$. Linear independence makes the linear assignment $\Phi(g_\lambda)=f_\lambda$ a well-defined multiplicative bijection between their finite spans. For a finite sum, density of the two chosen orbits gives

$\|\sum c_\lambda f_\lambda\|_\infty=\sup_{n\in\mathbb Z}|\sum c_\lambda\lambda^n|=\|\sum c_\lambda g_\lambda\|_\infty$.

The spans are uniformly dense, so $\Phi$ extends to a surjective multiplicative linear isometry $C(Y)\to C(X)$. The multiplicative Banach–Stone theorem gives a homeomorphism $\phi:X\to Y$ with $\Phi g=g\circ\phi$. On the eigenfunction span, and thus everywhere by continuity, $U_T\Phi=\Phi U_S$. Evaluation on all continuous functions, which separate points, gives $\phi T=S\phi$.

(2) By Theorem 5.18 represent the systems as minimal rotations by $a\in G$ and $b\in H$. Evaluation at these elements identifies each discrete character group bijectively with $L$, since powers are dense. Their composite $\theta:\widehat H\to\widehat G$ defined by $\theta(\delta)(a)=\delta(b)$ is a group isomorphism because both evaluations are homomorphisms. Pontryagin duality gives a topological group isomorphism $C:G\to H$ characterized by $\delta(Cx)=\theta(\delta)(x)$. For every character $\delta$, $\delta(Ca)=\delta(b)$, so character separation gives $Ca=b$. Consequently $C(ax)=bC(x)$, proving the conjugacy.
