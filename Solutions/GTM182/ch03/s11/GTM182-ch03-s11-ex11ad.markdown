# GTM182 · 11.XI(a)–(d)

- **Statement:** [ch10-nonlinear-oscillations-we-consider-the-differential-equation.tex](../../../../ConvertedLatex%28EN%29/GTM182/chapters/ch10-nonlinear-oscillations-we-consider-the-differential-equation.tex)
- **Status:** Solved

**(a)** Let $h$ be only continuous, with $xh(x)\gt 0$ for $x\ne0$. By continuity $h(0)=0$. Equation (11) is $\ddot x=f(x)$ with $f=-h$. Exercise XIII gives local uniqueness for the initial values $x(t_0)=\eta_0$, $\dot x(t_0)=\eta_1$ in all cases: if $\eta_1\neq0$, by (a); if $\eta_1=0$, $\eta_0\ne0$, by (b), because $f(\eta_0)\ne0$; if $\eta_1=0$, $\eta_0=0$, by (c), because $x(f(x)-f(0))=-xh(x)\le0$. Local uniqueness at every point implies uniqueness. The proof of Theorem X used the Lipschitz condition only for uniqueness. (Existence follows from Peano's theorem, and solutions with bounded level sets $K_\alpha$ exist for all $t$.) So Theorem X remains true.

**(b)** $H$ is strictly increasing on $[0,\infty)$ with limit $B$ and strictly decreasing on $(-\infty,0]$ with limit $A$ at $-\infty$. So $0\lt H(x)\lt A$ for $x\lt 0$ and $0\lt H(x)\lt B$ for $x\gt 0$. On a solution $\frac12\dot x^2+H(x)=E$, so $|\dot x|\le\sqrt{2E}$, and all solutions exist for all $t$.

- (i) $0\lt E\lt A$: there are $r_1\lt 0\lt r_2$ with $H(r_1)=H(r_2)=E$. The level set is a closed curve, and the solution is periodic, as in Theorem X.
- (ii) $A\le E\lt B$: there is one $r_2\gt 0$ with $H(r_2)=E$, and $H(x)\lt E$ for all $x\lt r_2$. The level set is the curve $\dot x=\pm\sqrt{2(E-H(x))}$, $x\le r_2$, open to the left. The solution comes from $-\infty$, reaches its maximum $r_2$ (after finite time from any point, as in Theorem X), and returns. It is not periodic: $x(t)\to-\infty$ as $t\to\infty$ and as $t\to-\infty$. (For large $|t|$, $x$ is monotone; a finite limit would be a stationary point different from $0$, and there is none.)
- (iii) $E\ge B$: $H(x)\lt E$ for all $x$, so $\dot x$ has no zero. If $\eta\gt 0$, $x$ increases from $-\infty$ (as $t\to-\infty$) to $+\infty$ (as $t\to\infty$); if $\eta\lt 0$, it decreases from $+\infty$ to $-\infty$.

*Phase portrait:* closed curves around $0$ for $E\lt A$; curves open to the left, crossing the $x$-axis once at $r_2$, for $A\le E\lt B$; and for $E\ge B$ two separate curves, one in each half-plane $\dot x\gt 0$, $\dot x\lt 0$, running over all $x$.

**(c)** The statement is true exactly for $A=B$. If $A\lt B$, a solution in case (ii) has a zero of $\dot x$ (at $x=r_2$) and a zero (since $x\to-\infty$ and $r_2\gt 0$), but it is not periodic. If $A=B$, case (ii) does not occur. Solutions in case (iii) have no zero of $\dot x$, and all others are periodic.

**(d)** $\ddot v(t)=\ddot x(c-t)=-h(x(c-t))=-h(v(t))$, and because $h$ is odd, $\ddot w=-\ddot x=h(x)=-h(-x)=-h(w)$. So $v$ and $w$ are solutions.

Let $x(c)=0$. The functions $x(c+t)$ and $-x(c-t)$ are solutions of (11) by what we have just shown and (X.a). At $t=0$ both have the value $0$ and the derivative $\dot x(c)$. By uniqueness they are equal.

Let $\dot x(d)=0$. The solutions $x(d+t)$ and $x(d-t)$ have the value $x(d)$ and the derivative $0$ at $t=0$. So they are equal. $\square$
