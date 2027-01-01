# Chapter 17 · Example K.

**Label:** Example K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L864-L892)

**Status:** Solved

For finite $p$, Example E makes $\Psi_f(\gamma)=R_\gamma f$ continuous. Its norm is constantly $\|f\|_p$, so the finite arc-length measure makes it integrable. Write $\Omega=\int_Z\Psi_f\,d\theta$. For every $\eta\in Z$, Proposition 17.15 and Example I give

$$R_\eta\Omega=\int_Z R_{\eta\gamma}f\,d\theta(\gamma)=\Omega.$$

To justify essential constancy, choose a Borel representative $u$ of $\Omega$. The function $(\eta,\zeta)\mapsto|u(\eta\zeta)-u(\zeta)|$ is measurable, nonnegative and has integral zero in $\zeta$ for every fixed $\eta$. Tonelli gives zero integral in $\eta$ for almost every fixed $\zeta$. Fix such a $\zeta_0$ with finite value. Then $u(\eta\zeta_0)=u(\zeta_0)$ for almost every $\eta$, and rotation invariance makes $u$ essentially constant, say $\omega$.

Example J and scalar rotation invariance give $2\pi\omega=\int_Z\int_ZR_\gamma f\,d\theta\,d\theta(\gamma)=2\pi\int_Zf\,d\theta$. Therefore $\Omega=(\int_Z f\,d\theta)\mathbf1$ in $L_p(Z)$. In the last printed assertion the almost-everywhere variable is the output coordinate on $Z$. The integration parameter $\gamma$ is already bound by the integral.
