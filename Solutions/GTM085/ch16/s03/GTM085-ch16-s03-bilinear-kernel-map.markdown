# 16.3.12 (continuity of the map from g to A_g)

**Label:** 16.3.12 (continuity of the map from g to A_g)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L433)

For fixed $g$, the continuous translation-commuting map $f\mapsto B(f,g)$ has the unique convolution kernel $A_g$ by 16.3.1. Uniqueness and bilinearity imply $A_{ag+bh}=aA_g+bA_h$. Also $A_{T_xg}*f=B(f,T_xg)=T_xB(f,g)=(T_xA_g)*f$, so uniqueness gives $A_{T_xg}=T_xA_g$.

For an arbitrary smooth test function $h$, factor $h=\check f*\psi$ with smooth $f,\psi$ by splitting the rapidly decreasing Fourier coefficients into square-root factors as in 16.3.1. Then $A_g(h)=(A_g*f)(\psi)=B(f,g)(\psi)$. The right side is continuous in $g$. This proves distributional continuity. For the strong dual topology, given a bounded set $E$ of tests, the functionals $g\mapsto A_g(h)$ for $h\in E$ are pointwise bounded since each $A_g$ is a distribution. Uniform boundedness on $C^\infty$ gives equicontinuity and hence strong continuity as well.

If $B$ is positive and $g\geq0$, then $A_g(\psi)=B(\check\psi,g)(0)\geq0$ for smooth $\psi\geq0$, since the convolution output is smooth. Thus $A_g$ is a positive measure for nonnegative $g$. The positivity qualification on $g$ is required in the sentence at line 429.
