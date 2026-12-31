# §9.4 Remarks (3)

**Label:** §9.4 Remarks (3)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s05-remarks.tex#L14)

If $m$ is the unique invariant probability, Corollary 9.10.2 gives the affine function $P(f)=h_m(T)+m(f)$, whose Fréchet derivative everywhere is $m$.

Conversely assume $P$ is Fréchet differentiable everywhere and entropy is finite. Fix $f$ and write $L=DP(f)$. Choose ergodic $\nu_j$ with gaps $a_j=P(f)-h_{\nu_j}(T)-\nu_j(f)\to0$ using Corollary 9.10.1. For $\|u\|\leq1$ and $t>0$, the variational lower bound gives

$$t(\nu_j-L)(u)\leq P(f+tu)-P(f)-tL(u)+a_j.$$

Apply the same estimate to $-u$. Fréchet differentiability gives $\|\nu_j-L\|\leq o(1)+a_j/t$, where the first term tends to zero as $t\downarrow0$, uniformly in $u$. First take $j\to\infty$, then $t\downarrow0$. Thus $\nu_j\to L$ in dual norm. Distinct ergodic invariant probabilities are mutually singular and have norm distance two. A norm-Cauchy sequence of them is eventually constant. Consequently $DP(f)$ itself is an ergodic probability.

We next prove norm continuity of the derivative. If $g\to f$, let $L_g=DP(g)$. Convexity makes $L_g$ a supporting functional at $g$, so for $\|u\|\leq1$,

$$tL_g(u)\leq P(g+tu)-P(g)\leq P(f+tu)-P(f)+2\|g-f\|.$$

Use both signs of $u$ and the Fréchet expansion at $f$ to get $\|L_g-L\|\leq o(1)+2\|g-f\|/t$. First let $g\to f$, then $t\downarrow0$. Thus $DP$ maps the connected space $C(X,\mathbb R)$ continuously into the norm-discrete set of ergodic probabilities. It is constant, say equal to $m$. Integration along each line gives $P(f)=P(0)+m(f)$. For any invariant $\nu$, Theorem 9.11 now gives $s\nu(f)\leq P(0)+sm(f)$ for all real $s$. Both signs and unbounded magnitudes imply $\nu(f)=m(f)$ for every $f$. Hence $\nu=m$, establishing unique ergodicity.
