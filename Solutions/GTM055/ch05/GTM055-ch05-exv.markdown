# Chapter 5 · V.

**Label:** V.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L354)

**Status:** Solved

For $z=x+iy$ set $g(z)=u_x(x,y)-iu_y(x,y)$. Its real and imaginary parts $p=u_x$ and $q=-u_y$ have continuous first derivatives. Harmonicity gives $p_x=u_{xx}=-u_{yy}=q_y$, while equality of mixed derivatives gives $p_y=u_{xy}=u_{yx}=-q_x$. Thus the Cauchy–Riemann equations make $g$ analytic.

By simple connectivity and [Problem P(ii)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L308), $g$ has an analytic primitive $F=A+iB$. Since $F'=A_x-iA_y=g$, we obtain $A_x=u_x$ and $A_y=u_y$. The function $A-u$ has zero gradient and is constant on the connected domain. Subtract this real constant from $F$ to obtain $f=u+iB$.

The imaginary part $B$ is real harmonic by the Cauchy–Riemann equations and smoothness of analytic functions. It is the desired harmonic conjugate. If $B_1,B_2$ are two choices, the Cauchy–Riemann equations give $(B_1-B_2)_x=(B_1-B_2)_y=0$, so their difference is a real constant. Conversely adding a real constant to $B$ preserves analyticity of $u+iB$.
