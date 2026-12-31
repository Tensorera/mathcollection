# GTM064 · Chapter 3 · 3.1 (direct verification of associativity)

- **Label:** 3.1 (direct verification of associativity)
- **Statement:** [§3.1, line 59](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch03-s01-definition-and-first-properties-of-convolution.tex#L59)
- **Status:** Solved

With normalized measure $\mu$, the integral of $|f(x-y-z)g(y)h(z)|$ over the three variables is $\|f\|_1\|g\|_1\|h\|_1$ by translation invariance and Tonelli. The double integral in $y,z$ is therefore absolutely convergent for almost every $x$. For these $x$, Fubini gives

```math
((f*g)*h)(x)=\iint f(x-y-z)g(y)h(z)\,d\mu(y)d\mu(z).
```

Substitute $u=y+z$ in the inner integration and interchange the integrations. This becomes $\int f(x-u)[\int g(u-z)h(z)\,d\mu(z)]\,d\mu(u)=(f*(g*h))(x)$. The equality is consequently valid in $L^1$.
