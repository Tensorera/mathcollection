# GTM176 · Problem 8-8

- **Statement:** [ch08-s12-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch08-s12-ex01-problems.tex)
- **Status:** Solved

The part of $M_w$ in $|z|\le h$ is bounded by the circles of radius $w\cosh(h/w)$ in the planes $z=\pm h$. So its boundary is $C_h$ if and only if $w\cosh(h/w)=1$. (It is a minimal surface by Problem 8-7.)

Put $s=h/w\gt 0$. The condition is $h=\dfrac s{\cosh s}=:\phi(s)$, and $w=h/s=1/\cosh s$. $\phi'(s)=\dfrac{\cosh s-s\sinh s}{\cosh^2s}=\dfrac{1-s\tanh s}{\cosh s}$. The function $s\tanh s$ increases strictly from $0$ to $\infty$ on $(0,\infty)$, so there is a unique $c\gt 0$ with $c\tanh c=1$; $\phi$ increases strictly on $(0,c]$ from $0$ to $\phi(c)$ and decreases strictly on $[c,\infty)$ to $0$. The maximum is $\phi(c)=\frac c{\cosh c}=\frac1{\sinh c}=h_0$, because $c=\coth c$.

So the equation $\phi(s)=h$ has exactly two solutions $s_2\lt c\lt s_1$ if $0\lt h\lt h_0$, one ($s=c$) if $h=h_0$, and none if $h\gt h_0$. The corresponding $w=1/\cosh s$ are distinct for distinct $s$: $w_1=1/\cosh s_1\lt w_2=1/\cosh s_2$. (Numerically $c\approx1.1997$, $h_0\approx0.6627$.) $\blacksquare$
