# 15.5.4, Remark (2)

**Label:** 15.5.4, Remark (2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s05-sets-of-type-p-q-and-of-type-lambda-p.tex#L163-L165)

**Source defect.** The exponent $p$ on the right is unspecified in relation to $k$. The usual even-exponent assertion uses $p=2k$ with $k>1$. For $k=1$, the stated coefficient property in $L^2$ is automatic by Parseval and Riesz–Fischer, whereas $\mathbb Z$ is not $\Lambda(2)$, as the Fejér kernels have $L^1$ norm one and unbounded $L^2$ norms.

For $k>1$ assume $E\in\Lambda(2k)$. Then $L_E^2=L_E^{2k}$ by the type criterion. If $f\in L_E^{2k}$, the sequence $|\widehat f|$ belongs to $\ell^2$ and is supported on $E$. Its inverse $L^2$ transform is therefore in $L_E^{2k}$.

Conversely suppose $|\widehat f|\in\mathcal FL^{2k}$ whenever $f\in L_E^{2k}$. Given $a\in\ell^2(E)$, randomization as in 14.3.2 supplies a choice of signs for which the series with coefficients $\pm a_n$ represents a function in $L^{2k}$. Its absolute coefficients $|a_n|$ consequently represent some $h\in L^{2k}$. Let $g$ be the $L^2$ inverse transform of $a$. For the Fejér means, expansion of the $2k$th moment followed by the triangle inequality gives $\|\sigma_Ng\|_{2k}^{2k}\leq\|\sigma_Nh\|_{2k}^{2k}$ because every coefficient of $\sigma_Nh$ is the absolute value of the corresponding coefficient of $\sigma_Ng$. The latter norm is at most $\|h\|_{2k}$. Passing along an almost everywhere convergent subsequence of the $L^2$ approximants and using Fatou yields $g\in L^{2k}$. Thus $L_E^2=L_E^{2k}$, proving the corrected criterion.
