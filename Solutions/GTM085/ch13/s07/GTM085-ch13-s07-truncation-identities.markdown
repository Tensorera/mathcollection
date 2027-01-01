# 13.7.2 (verification of (13.7.2))

**Label:** 13.7.2 (verification of (13.7.2))

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s07-operators-of-weak-type.tex#L56-L76) · [Formula (13.7.2)](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch13-s07-operators-of-weak-type.tex#L101-L108)

The truncation keeps the phase of $f$ and caps its magnitude at $a$. Hence $|f_{1,a}|=\min(|f|,a)$ and $|f_{2,a}|=(|f|-a)_+$, with the stated conventions at infinite values.

For $0<t<a$, the inequality $\min(|f|,a)>t$ is equivalent to $|f|>t$. For $t\geq a$ the first inequality is impossible, including $t=a$ because the level inequality is strict. Finally for $t>0$ the inequality $(|f|-a)_+>t$ is equivalent to $|f|>a+t$. Taking the measures of these three level sets yields

```math
D_{f_{1,a}}^\mu(t)=\begin{cases}D_f^\mu(t)&0<t<a,\\0&t\geq a,\end{cases}\qquad D_{f_{2,a}}^\mu(t)=D_f^\mu(t+a)\quad(t>0).
```
