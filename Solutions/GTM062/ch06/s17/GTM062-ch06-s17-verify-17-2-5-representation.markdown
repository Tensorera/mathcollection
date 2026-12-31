# 17.2.5. Theorem. (iv) Formula (6), faithfulness and the inverse map.

**Label:** 17.2.5. Theorem. (iv) Formula (6), faithfulness and the inverse map.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L162)

**Status:** Solved

Choose a free abelian basis $h_1,\ldots,h_n$ for the translation-invariant subgroup $H$. Write $h_k^x=\sum_l\psi_{kl}(x)h_l$. These coefficients are integral and the action of $x^{-1}$ supplies an integral inverse. The equality $(h_k^x)^y=h_k^{xy}$ implies $\psi(x)\psi(y)=\psi(xy)$ by comparing coefficients.

If $\psi(x)=I$, every coordinate function $t_i\in H$ is fixed. Evaluating at the identity gives $t_i(x)=0$ for all $i$, so $x=1$. Thus the representation is faithful.

Each $h_k$ is a polynomial, hence is killed by a sufficiently high power of $\hat x-I$ by the monomial argument. Taking the maximum of these finitely many bounds makes a single power kill all of $H$. Thus $(\psi(x)-I)^m=0$ for some $m$, proving unipotence. The minimal polynomial divides $(z-1)^m$, and the characteristic polynomial is $(z-1)^n$.

Evaluation at the identity yields $h_k(x)=\sum_lh_l(1)\psi_{kl}(x)$. Each $t_i$ is an integral linear combination of the $h_k$, so the coordinates $t_i(x)$ are fixed linear functions of the matrix entries. These functions give the inverse map on the image.
