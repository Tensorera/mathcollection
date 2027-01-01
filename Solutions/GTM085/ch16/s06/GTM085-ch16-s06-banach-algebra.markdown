# 16.6 (the Banach algebra of multipliers)

**Label:** 16.6 (the Banach algebra of multipliers)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s06-banach-algebras-applied-to-multipliers.tex#L4)

Linearity and Fourier uniqueness give $U_{a\phi+b\psi}=aU_\phi+bU_\psi$ and $U_{\phi\psi}=U_\phi U_\psi=U_\psi U_\phi$. Thus the multiplier norm is submultiplicative. The constant symbol one gives the identity operator and has norm one. Testing on characters proves that zero norm forces every coefficient of the symbol to vanish.

For completeness, suppose $\phi_j$ is Cauchy in multiplier norm. Then $U_{\phi_j}$ converges in the Banach space of bounded operators on $L^p$ to some $U$. The inequality $|\phi_j(n)-\phi_k(n)|\leq\|U_{\phi_j}-U_{\phi_k}\|$ gives uniform convergence of the symbols to a bounded sequence $\phi$. For every $f\in L^p$, coefficient evaluation is continuous, so $\widehat{Uf}(n)=\lim_j\phi_j(n)\widehat f(n)=\phi(n)\widehat f(n)$. Hence $U=U_\phi$ and $\phi_j\to\phi$ in multiplier norm. This proves completeness, including $p=\infty$.
