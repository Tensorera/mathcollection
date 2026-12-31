# Chapter 17 · Theorem 17.5.

**Label:** Theorem 17.5.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L458-L559)

**Status:** Solved

For conjugate $1<p,q<\infty$, Hölder gives $\|\varphi_g\|\le\|g\|_q$. With $u=\overline g|g|^{q-2}$ on $g\ne0$ and zero elsewhere, $ug=|g|^q$ and $|u|^p=|g|^q$. Testing on $u$ gives equality for nonzero $g$, and the zero case is immediate. This proves isometry and uniqueness.

Let $\varphi\in L_p^*$ and $C=\|\varphi\|$. For each finite-measure set $E$, define $\nu(A)=\varphi(\chi_A)$ for measurable $A\subset E$. Countable additivity follows from $L_p$ convergence of indicators of finite partial unions of disjoint sets. Null sets give zero. For any finite disjoint partition choose unimodular coefficients making the values of $\nu$ nonnegative after multiplication. Testing the corresponding simple function gives total variation at most $C\mu(E)^{1/p}$. Radon–Nikodym gives a density $g_E\in L_1(E)$. The identity extends from simple to bounded measurable functions on $E$ by uniform approximation. Test with $\overline{g_E}|g_E|^{q-2}\chi_{\{0<|g_E|\le m\}}$, defined as zero at zero. Writing $I_m=\int_{|g_E|\le m}|g_E|^q\,d\mu$ yields $I_m\le C I_m^{1/p}$, hence $I_m\le C^q$. Monotone convergence gives $\|g_E\|_q\le C$. Density now gives representation on all $L_p(E)$. Uniqueness gives agreement almost everywhere on overlaps.

Set $a=\sup_{\mu(E)<\infty}\|g_E\|_q$. Choose finite-measure sets approaching this supremum and replace them by successive finite unions $E_n$, using agreement on overlaps to preserve the limiting supremum. On $E_0=\bigcup E_n$ paste the densities along successive differences, and set $g=0$ elsewhere. Then $g=g_{E_n}$ almost everywhere on each $E_n$ and $\|g\|_q^q=\lim_n\|g_{E_n}\|_q^q=a^q$. For any finite-measure $F$ disjoint from $E_0$, coherence gives $\|g_{E_n\cup F}\|_q^q=\|g_{E_n}\|_q^q+\|g_F\|_q^q\le a^q$. Passage to the limit forces $g_F=0$ almost everywhere.

On $E_0$, truncation to $E_n$ converges in $L_p$ by dominated convergence. Outside $E_0$, truncation of $f$ to $\{|f|>1/n\}\setminus E_0$ also converges in $L_p$ and each such set has finite measure by the integral bound. The preceding identities therefore give $\varphi(f)=\int fg\,d\mu$ on both parts and hence globally. No countability assumption on the original space is needed.
