# Chapter 15 · Example Q.

**Label:** Example Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L700-L769)

**Status:** Solved

For $f\in C^1(U)$ and a test function $\varphi$, integrate by parts on a compact interval containing its support in its interior. The boundary term vanishes, giving $T_{f'}(\varphi)=-T_f(\varphi')$. For arbitrary $T$, differentiation preserves support containment, and if $|T\psi|\leq C_K\sigma_{K,m}(\psi)$ on $\mathcal D_K$, then $|T'(\varphi)|=|T(\varphi')|\leq C_K\sigma_{K,m+1}(\varphi)$. Hence $T'$ is a distribution. Repeated application gives $T^{(n)}(\varphi)=(-1)^nT(\varphi^{(n)})$. Induction using integration by parts gives $(T_f)^{(k)}=T_{f^{(k)}}$ for $k\leq m$ whenever $f\in C^m(U)$.

For right-continuous locally BV $\alpha$, write $\nu=\zeta_\alpha$ with $\nu((s,t])=\alpha(t)-\alpha(s)$. Take $[c,d]\subset U$ containing the support of $\varphi$ in its interior. On the square, $\chi_{\{t<u\}}\varphi'(t)$ is integrable against the product of Lebesgue measure and the total variation of $\nu$, by boundedness and local finiteness. Fubini gives

$$\int_{[c,d]}\varphi(u)\,d\nu(u)=\int_c^d\varphi'(t)\nu((t,d])\,dt=\int_c^d\varphi'(t)(\alpha(d)-\alpha(t))\,dt=-T_\alpha(\varphi').$$

Here the inner interval in the printed computation should include $d$ to allow an atom there. The constant term integrates to zero. Radon–Nikodym gives a locally integrable density exactly when $\nu$ is locally absolutely continuous. The local densities agree almost everywhere on overlaps by uniqueness. Conversely, equality of integration against $\nu$ and against a locally integrable density on all tests forces equality of the local measures, by approximation of continuous compactly supported functions by smooth ones and uniqueness of regular Borel measures. Thus the criterion for regularity follows.

For the Heaviside function, $-\int_0^\infty\varphi'(t)\,dt=\varphi(0)$, so $(T_H)'=\delta_0$. The mass at zero is singular with respect to Lebesgue measure, and its distribution is not regular.
