# GTM023 · Chapter XII · §4.* · 12.14. The lattice of ideals in $\Gamma(\bar t)$.

**Label:** 12.14. The lattice of ideals in Γ(t̄).

[Source, lines 6–33](../../../../ConvertedLatex%28EN%29/GTM023/chapters/ch12-s04-centering-4-the-structure-of-factor-algebras.tex#L24)

**Status:** Solved

The embedded verification concerns the order properties of $\Phi:g\mapsto I_{\bar g}$ and its inverse. Let $\pi:\Gamma[t]\to\Gamma[t]/(f)$ be the quotient map. For every monic divisor $g$ of $f$,
$$
\pi^{-1}(I_{\bar g})=(g)+(f)=(g).
$$
Indeed a representative of an element of $I_{\bar g}$ differs from a multiple of $g$ by a multiple of $f$, itself divisible by $g$. Conversely every multiple of $g$ has image in that ideal.

For monic divisors $g,h$ this gives
$$
I_{\bar g}\subseteq I_{\bar h}\iff(g)\subseteq(h)\iff h\mid g\iff g\leq h,
$$
where the last order is the reverse-divisibility convention of §12.8. Thus the bijection and its inverse are both order preserving. An order isomorphism sends least upper bounds to least upper bounds and greatest lower bounds to greatest lower bounds. In the ideal lattice these are sums and intersections, respectively. Consequently
$$
\Phi\left(\bigvee_i f_i\right)=\sum_i I_{\bar f_i},\qquad
\Phi\left(\bigwedge_i f_i\right)=\bigcap_i I_{\bar f_i}.
$$
