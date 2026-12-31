# Chapter 5 · B.

**Label:** B.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L34-L45)

**Status:** Solved

**(i)** At $z\in\Delta$ the difference quotient of $\bar f$ is

```math
\frac{\overline{f(z+h)}-\overline{f(z)}}{h}=\frac{\bar h}{h}\overline{\frac{f(z+h)-f(z)}{h}}.
```

Along real increments the limit is $\overline{f'(z)}$, whereas along purely imaginary increments it is $-\overline{f'(z)}$. Thus differentiability requires $f'(z)=0$. Conversely this condition makes the quotient tend to zero since $|\bar h/h|=1$. If $\bar f$ is analytic on any nonempty open subdomain, $f'$ vanishes there and hence everywhere by the identity theorem. Connectedness makes $f$ constant.

If the image of a nonempty open set lies in a straight line, an affine change $g=af+b$ with $a\ne0$ makes $g$ real-valued there. Then $g=\bar g$ there and the preceding argument gives constancy. For a circle of center $b$ and positive radius $r$, put $g=f-b$. On the specified open set $\bar g=r^2/g$, which is analytic there since $g$ never vanishes there. Again $g$ is constant. A circle of radius zero gives constancy directly by the identity theorem. These arguments include the real-valued and constant-modulus cases.

**(ii)** The reflected domain is open and connected because reflection is a homeomorphism. For $z$ in it,

```math
\frac{f^{\wedge}(z+h)-f^{\wedge}(z)}{h}=\overline{\frac{f(\bar z+\bar h)-f(\bar z)}{\bar h}}\longrightarrow\overline{f'(\bar z)}.
```

This proves analyticity and the derivative formula. If $\Delta=\bar\Delta$, equality $f=f^{\wedge}$ immediately gives real values on the real axis. Conversely a nonempty connected reflection-invariant domain must meet the real axis, since otherwise its upper and lower halves disconnect it. Its intersection with that axis contains an interval by openness. Real values there give equality of the two analytic functions on that interval, hence on all of $\Delta$ by the identity theorem.
