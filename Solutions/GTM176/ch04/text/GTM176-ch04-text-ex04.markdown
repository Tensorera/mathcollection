# GTM176 · Exercise 4.4

- **Statement:** [ch04-s02-connections.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch04-s02-connections.tex)
- **Status:** Solved

Let $X,X_1,X_2\in\mathfrak X(U)$, $Y,Y_1,Y_2\in\Gamma(E|_ U)$, $f,f_1,f_2\in C^\infty(U)$, $p\in U$. Using a bump function that is $1$ near $p$ and supported in $U$, choose global extensions $\widetilde X,\widetilde Y,\widetilde f,\dots$ that agree with the given objects near $p$. Then, for example, $\widetilde f_1\widetilde X_1+\widetilde f_2\widetilde X_2$ agrees with $f_1X_1+f_2X_2$ near $p$, so it may be used in (4.7).

(i) $\nabla^U_{f_1X_1+f_2X_2}Y|_ p=\nabla_{\widetilde f_1\widetilde X_1+\widetilde f_2\widetilde X_2}\widetilde Y|_ p=f_1(p)\nabla_{\widetilde X_1}\widetilde Y|_ p+f_2(p)\nabla_{\widetilde X_2}\widetilde Y|_ p=(f_1\nabla^U_{X_1}Y+f_2\nabla^U_{X_2}Y)|_ p$.

(ii) For $a_1,a_2\in\mathbb R$: $\nabla^U_X(a_1Y_1+a_2Y_2)|_ p=\nabla_{\widetilde X}(a_1\widetilde Y_1+a_2\widetilde Y_2)|_ p=(a_1\nabla_X^UY_1+a_2\nabla_X^UY_2)|_ p$.

(iii) $\nabla^U_X(fY)|_ p=\nabla_{\widetilde X}(\widetilde f\widetilde Y)|_ p=\widetilde f(p)\nabla_{\widetilde X}\widetilde Y|_ p+(\widetilde X\widetilde f)(p)\widetilde Y_p=(f\nabla^U_XY+(Xf)Y)|_ p$.

The sections are smooth, as noted in the text. So $\nabla^U$ is a connection. Finally (4.6): for global $X$, $Y$ one can take $\widetilde X=X$, $\widetilde Y=Y$ in (4.7). $\blacksquare$
