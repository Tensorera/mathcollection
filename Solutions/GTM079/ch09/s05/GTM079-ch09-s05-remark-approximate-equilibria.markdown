# Remark after Theorem 9.15

**Label:** Remark after Theorem 9.15

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch09-s06-remarks.tex#L80)

Use weak-star closures and retain finite entropy. Let $A_n=\{\nu\in M(X,T):h_\nu(T)+\nu(f)>P(T,f)-1/n\}$. If $\mu\in\bigcap_n\overline{A_n}$, metrizability permits a sequence $\nu_n\in A_n$ tending to $\mu$. The variational inequality gives $P(T,f+g)\geq P(T,f)-1/n+\nu_n(g)$ for every $g$. The limit is the tangent inequality at $\mu$.

Conversely let $\mu\in t_f$. By Theorem 9.14 it is invariant. The tangent inequality gives $\inf_g(P(T,g)-\mu(g))=P(T,f)-\mu(f)$. By §9.4 Remark (1) this infimum is the top height in the closure of the entropy hypograph above $\mu$. Thus there are $\nu_j\to\mu$ and $0\leq s_j\leq h_{\nu_j}(T)$ with $s_j\to P(T,f)-\mu(f)$. It follows that $h_{\nu_j}(T)+\nu_j(f)\to P(T,f)$, since these objectives are bounded above by pressure. Eventually $\nu_j\in A_n$ for every fixed $n$, proving the reverse inclusion.
