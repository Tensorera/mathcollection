# 16.5.3(2)

**Label:** 16.5.3(2)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L44)

Assume $\Phi\in V_{p'}$ and remove the zero coefficient of $\phi$. For each $f\in L^p$ put $\psi=\Phi*f$. Hölder's inequality and the defining bound of $V_{p'}$ bound the sum of increments of $\psi$ over every nonoverlapping interval family by $B_{p'}(\Phi)\|f\|_p$. Applying this to subfamilies selected by the signs of the real and imaginary increments gives $\operatorname{Var}(\psi)\leq4B_{p'}(\Phi)\|f\|_p$.

The difference quotient operators $U^mf=m(T_{-1/m}\Phi-\Phi)*f$ are bounded m-operators on $L^p$. Their outputs converge almost everywhere to the finite derivative $\psi'$ by bounded variation. Stein's theorem 16.2.8 therefore gives a weak $(p,p)$ bound for the maximal operator and hence for $\psi'$. When $f$ is smooth, $\psi'=D\psi=U_\phi f$. Approximation in $L^2$ and the $L^2$ boundedness of $U_\phi$ extend this weak bound to all $L^2$ inputs.

Marcinkiewicz interpolation with the strong $(2,2)$ bound gives boundedness on $L^r$ for $p<r<2$. Plancherel supplies $r=2$ and duality supplies $2<r<p'$. The removed constant-frequency projection is bounded at every exponent. For $p=2$ the claimed open interval is empty, so there is no additional assertion.
