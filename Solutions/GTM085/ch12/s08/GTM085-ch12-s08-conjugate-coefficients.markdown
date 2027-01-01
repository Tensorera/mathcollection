# 12.8.2(1)

**Label:** 12.8.2(1)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch12-s08-hilbert-s-distribution-and-conjugate-series.tex#L103-L147)

Use normalized circle measure $dm$. For $n\geq1$ the elementary identity

```math
\sin(ny)\cot(y/2)=1+2\sum_{k=1}^{n-1}\cos(ky)+\cos(ny)
```

follows by averaging the Dirichlet kernels of orders $n-1$ and $n$. Its integral from zero to $\pi$ is $\pi$. Oddness in $n$ gives $\pi\operatorname{sgn}n$ for every integer $n$. Whenever the absolute double integral of the difference against $\cot(y/2)$ is finite, Fubini and translation give

```math
\widehat{f^c}(n)=\frac{\widehat f(n)}{2\pi}\int_0^\pi(e^{-iny}-e^{iny})\cot(y/2)\,dy=-i\operatorname{sgn}(n)\widehat f(n).
```

The stated bound by $h(x)y^\alpha$ ensures this double integrability because $y^\alpha\cot(y/2)$ is integrable for $\alpha>0$. For absolutely continuous $f$ with $Df\in L^p$, $p>1$, Hölder on the arc of length $2y$ bounds the difference by $C\|Df\|_p y^{1-1/p}$, also covering $p=\infty$.

The general hypotheses in lines 120–131 give pointwise absolute integrability and $f^c\in L^1$. They do not directly justify the double-integral application of Fubini at line 137. The following argument handles that gap. It suffices to treat real $f$ by taking real and imaginary parts. Let

```math
A(z)=\int\frac{e^{it}+z}{e^{it}-z}f(t)\,dm(t),\qquad |z|<1.
```

Its real part is the Poisson integral. Its imaginary part at $re^{ix}$ is the convolution with $Q_r(y)=2r\sin y/(1-2r\cos y+r^2)$. For $0<y<\pi$, $0\leq Q_r(y)\leq\cot(y/2)$ and $Q_r(y)\to\cot(y/2)$. Pair positive and negative $y$ and use the assumed pointwise absolute integral to obtain $A(re^{ix})\to a(x)=f(x)+if^c(x)$ almost everywhere. By hypothesis $a\in L^1$.

Here is a justification that this analytic function has its stated boundary coefficients. For $0<q<1$, the radial $L^q$ integrals of $A$ are uniformly bounded. Indeed split $f=f_+-f_-$ and use the corresponding analytic integrals $A_\pm$, each either zero or having strictly positive real part. The principal power satisfies $\operatorname{Re}(A_\pm^q)\geq\cos(q\pi/2)|A_\pm|^q$. The mean-value property bounds the integral of $|A_\pm|^q$ by $\|f_\pm\|_1^q/\cos(q\pi/2)$, and $|A|^q\leq|A_+|^q+|A_-|^q$.

Choose $0<s<q$. The uniform $L^q$ bound implies uniform integrability of $|A(re^{it})|^s$, so these powers converge in $L^1$ to $|a|^s$. Subharmonicity of $|A|^s$ on disks of radii tending to one gives $|A(z)|^s\leq P_z(|a|^s)$, where $P_z$ denotes Poisson averaging. Jensen's inequality for the concave power gives $|A(z)|\leq P_z(|a|)$. The radial Poisson averages of $|a|$ converge in $L^1$ as $r\uparrow1$, hence are uniformly integrable there. The domination and almost-everywhere convergence now give $A(re^{it})\to a$ in $L^1$.

Finally $A(z)=\widehat f(0)+2\sum_{n>0}\widehat f(n)z^n$ by the geometric series. Passing to the limit in its Fourier coefficients yields $\widehat{f^c}(n)=-i\operatorname{sgn}(n)\widehat f(n)$ also under the general hypotheses. Fourier uniqueness gives $f^c=H*f$ distributionally.
