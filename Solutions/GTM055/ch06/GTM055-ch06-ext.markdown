# Chapter 6 · T.

**Label:** T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L137-L140) · [Theorem 6.5](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L483)

**Status:** Solved

**(i)–(ii)** The constants give $\chi_X=1$ and $\chi_\varnothing=0$ in $\mathcal A$. Complements and intersections preserve membership of their indicators because $\chi_{E^c}=1-\chi_E$ and $\chi_{E\cap F}=\chi_E\chi_F$. This gives finite unions and differences too. For $E_n\in\mathbf S$, the indicators of $\bigcup_{j=1}^n E_j$ converge pointwise to $\chi_{\bigcup_jE_j}$. Sequential closure shows that this limit lies in $\mathcal A$. Thus $\mathbf S$ is a sigma-ring containing $X$ and defines a measurable space.

**(iii)** For open $U\subseteq\mathbb R$, [Problem M](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L83) provides continuous real functions $h_n$ converging pointwise to $\chi_U$. The Weierstrass approximation theorem on the compact interval $[-n,n]$ supplies a real polynomial $p_n$ with $\sup_{|t|\le n}|p_n(t)-h_n(t)|<1/n$. Every fixed real $t$ belongs to all sufficiently large intervals, so $p_n(t)\to\chi_U(t)$. If $f\in\mathcal A$, each $p_n(f)$ belongs to the algebra. Their pointwise limit $\chi_{f^{-1}(U)}$ belongs to it as well. Hence $f^{-1}(U)\in\mathbf S$ for every open $U$, proving measurability.

**(iv)** Every measurable simple real function is a finite real linear combination of indicators of measurable sets, hence belongs to $\mathcal A$. By [Problem S(i)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L128) every measurable real-valued function is a pointwise sequential limit of these functions, so belongs to $\mathcal A$. This proves equality. Finally any sigma-algebra giving this same family of measurable functions must contain exactly those sets whose indicators lie in $\mathcal A$, proving the uniqueness in the real version of Theorem 6.5.
