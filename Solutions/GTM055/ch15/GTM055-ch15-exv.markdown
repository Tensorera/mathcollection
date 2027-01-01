# Chapter 15 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L280-L292)

**Status:** Solved

Differentiation sends $\mathcal D_K(U)$ into itself and $\sigma_{K,m}(\partial_i\varphi)\leq\sigma_{K,m+1}(\varphi)$. A distribution bound $|T\psi|\leq C_K\sigma_{K,m}(\psi)$ therefore gives $|(D_iT)(\varphi)|\leq C_K\sigma_{K,m+1}(\varphi)$. This proves continuity on every stage and hence the distribution property. Linearity in $T$ follows by evaluation on each test function.

Twice applying the definition gives $(D_iD_jT)(\varphi)=T(\partial_j\partial_i\varphi)=T(\partial_i\partial_j\varphi)=(D_jD_iT)(\varphi)$ by smoothness. The operators commute, so induction on $|\alpha|$ yields $(D^\alpha T)(\varphi)=(-1)^{|\alpha|}T(D^\alpha\varphi)$, including the identity for order zero.

For $f\in C^1(U)$, the function $f\varphi$ extends by zero to a compactly supported $C^1$ function on $\mathbb R^n$. Its $i$th partial derivative has integral zero by Fubini and the one-dimensional fundamental theorem of calculus. Expanding the derivative gives $-\int_U f\partial_i\varphi=\int_U(\partial_i f)\varphi$. Thus $D_iT_f=T_{\partial_i f}$. Applying this to each successive derivative when $f\in C^m(U)$ proves $D^\alpha T_f=T_{D^\alpha f}$ for $|\alpha|\leq m$.
