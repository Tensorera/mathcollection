# GTM176 · Problem 2-5

- **Statement:** [ch02-s23-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch02-s23-ex01-problems.tex)
- **Status:** Solved

Let $V_x=\ker d\pi_x$, $H_x=V_x^\perp$.

**(b)** Since $\pi$ is a submersion, $d\pi_x$ restricts to an isomorphism $H_x\to T_{\pi(x)}M$. So for $X\in\mathfrak X(M)$ the horizontal lift must be $\widetilde X_x=(d\pi_x|_ {H_x})^{-1}(X_{\pi(x)})$; it exists and is unique as a rough vector field. *Smoothness:* near $x_0$ choose coordinates in which $\pi(x^1,\dots,x^m)=(x^1,\dots,x^n)$. If $X=X^i\partial_i$ near $\pi(x_0)$, then $Z=\sum_{i\le n}X^i(x^1,\dots,x^n)\partial/\partial x^i$ is a smooth vector field near $x_0$ with $d\pi(Z)=X\circ\pi$. By part (a), $Z=Z^H+Z^V$ with smooth components, and $d\pi(Z^H)=d\pi(Z)=X\circ\pi$. So $\widetilde X=Z^H$ is smooth.

**(c)** Let $x\in\widetilde M$, $v\in H_x$. Put $w=d\pi_x(v)\in T_{\pi(x)}M$ and choose $X\in\mathfrak X(M)$ with $X_{\pi(x)}=w$ (e.g. constant coefficients in a chart times a bump function). Then $\widetilde X_x$ is the vector of $H_x$ with $d\pi_x(\widetilde X_x)=w=d\pi_x(v)$. As $d\pi_x|_ {H_x}$ is injective, $\widetilde X_x=v$. $\blacksquare$
