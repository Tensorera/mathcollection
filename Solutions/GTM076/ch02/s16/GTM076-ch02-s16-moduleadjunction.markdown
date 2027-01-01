# §2.16.b, inverse-image module adjunction

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch02-s16-inverse-image-sheaves.tex#L36)

**Label:** §2.16.b, inverse-image module adjunction

**Status:** Solved

Let $u:\mathcal G\to f_*\mathcal F$ be $\mathcal O_Y$-linear. On an open $U\subseteq\psi^{-1}V$ take a representative $a\in\mathcal G(V)$ and $b\in\mathcal O_X(U)$. Define the image of $\psi^*a\otimes b$ to be $b\,u_V(a)|_U$. This is well defined on local representatives by the germ argument of Lemma 2.27. It is balanced over $\psi^*\mathcal O_Y$ because multiplication by a scalar upstairs corresponds through the structure homomorphism to the action used in the $\mathcal O_Y$-linearity of $u$. Thus it defines an $\mathcal O_X$-linear map $k(u):f^*\mathcal G\to\mathcal F$ after sheafification.

The unit sends $a$ to $\psi^*a\otimes1$, so $h(k(u))=u$. Conversely an $\mathcal O_X$-linear map is determined on all local tensors by its values on $\psi^*a\otimes1$. This gives $k(h(\eta))=\eta$. In particular $k(\mathrm{id}_{f_*\mathcal F})=\rho_{\mathcal F}$ and its image under $h$ is the identity.
