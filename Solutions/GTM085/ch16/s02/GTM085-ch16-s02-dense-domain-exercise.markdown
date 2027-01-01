# 16.2.7 (exercise on dense polynomial domains)

**Label:** 16.2.7 (exercise on dense polynomial domains)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s02-operators-commuting-with-translations-and-convolutions-m-operators.tex#L130)

Fix a polynomial $t$. Since $U$ commutes with every translation, $T_aUe_n=e^{-ina}Ue_n$ for every $a$. Comparing Fourier coefficients shows $Ue_n=\lambda_ne_n$. Therefore

$$U(t*e_n)=\widehat t(n)\lambda_ne_n=t*(Ue_n).$$

Linearity gives the same identity for every polynomial input $s$. Choose polynomials $s_j\to f$ in $F$. Continuity of convolution by $t$ on $F$ and continuity of $U$ give $U(t*s_j)\to U(t*f)$ in $G$. Continuity of $U$ followed by continuity of convolution by $t$ on $G$ gives $t*Us_j\to t*Uf$. The sequences agree term by term, so the limits agree. Since $t$ and $f$ were arbitrary, condition (b) follows.
