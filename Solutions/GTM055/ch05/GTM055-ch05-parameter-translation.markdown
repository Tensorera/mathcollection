# Chapter 5 · Translation of the parameter interval

**Label:** The reader may check at each appropriate point as we go along that the concept or construction under discussion is unaffected by thus translating the parameter interval.

[Embedded verification](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex04-problems.tex#L445-L485)

**Status:** Solved

For an arc $\alpha:[a,b]\to\mathbb C$ put $\beta(s)=\alpha(s-c)$ on $[a+c,b+c]$. Translation is an increasing homeomorphism of parameter intervals. Thus the range, endpoints, order of traversal, closedness and any injectivity conditions are preserved. A partition $t_0<\cdots<t_n$ corresponds bijectively to $t_0+c<\cdots<t_n+c$, with the same mesh, the same ordered subarc ranges and the same increments. Subdivision and concatenation therefore correspond after the appropriate translations of the component intervals.

The reversed arc satisfies $\widetilde\beta(s)=\alpha(-s-c)=\widetilde\alpha(s+c)$ on $[-b-c,-a-c]$, a translation of the reversed original. Wherever the derivatives exist, $\beta'(s)=\alpha'(s-c)$, including the corresponding one-sided derivatives. Thus smoothness, piecewise smoothness and regularity are unchanged. Equality of the corresponding variation sums gives equality of total variation, preserving rectifiability and length.

For corresponding tagged partitions use the same image tags $\zeta_i$. Each Riemann sum agrees term by term because $\beta(t_i+c)-\beta(t_{i-1}+c)=\alpha(t_i)-\alpha(t_{i-1})$. Translation preserves refinements and mesh, so existence and value of the line integral are unchanged. Consequently constructions depending on those integrals, including the winding integral for a point off the arc, are unchanged too.
