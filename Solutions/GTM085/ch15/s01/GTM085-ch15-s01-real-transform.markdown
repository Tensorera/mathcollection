# 15.1.5 (real-part reduction and coefficient bound)

**Label:** 15.1.5 (real-part reduction and coefficient bound)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s01-introduction-of-sidon-sets.tex#L273-L307)

For the measure involution $\mu^*$, the Fourier transform is $\overline{\widehat\mu(n)}$. Hence $\lambda=(\mu+\mu^*)/2$ has transform $\operatorname{Re}\widehat\mu$. Because the prescribed signs are real, $|\phi-\widehat\lambda|\leq|\phi-\widehat\mu|\leq1-\delta$. Thus $\phi\widehat\lambda\geq\delta$. If $\widehat f$ is real and $\phi\widehat f=|\widehat f|$, then $g=\lambda*f$ is continuous and $\widehat g=\widehat\lambda\widehat f\geq\delta|\widehat f|$ on $E$, with zero coefficients elsewhere.

The Fejér means at zero are nonnegative and bounded by $\|g\|_\infty$. Monotone convergence of their weights yields $\delta\sum|\widehat f(n)|\leq\sum\widehat g(n)\leq\|g\|_\infty$. For complex coefficients put $f^*(x)=\overline{f(-x)}$, $f_1=(f+f^*)/2$ and $f_2=(f-f^*)/(2i)$. Their transforms are respectively the real and imaginary parts of $\widehat f$, so both retain the spectrum in $E$. The real-coefficient conclusion for each proves $\widehat f\in\ell^1$. Criterion (c) gives sufficiency. Necessity follows by exact interpolation in (d).

**Source defect.** In the last coefficient identity at line 305 the second term must be $i\widehat f_2$, since Fourier transformation is linear.
