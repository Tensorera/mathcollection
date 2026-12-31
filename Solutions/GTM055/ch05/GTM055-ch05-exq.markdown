# Chapter 5 · Q.

**Label:** Q.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L313)

**Status:** Solved

Since $f$ has no zeros, $f'/f$ is analytic. By [Problem P(ii)](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L308) it has a primitive $F$. Differentiation gives $(fe^{-F})'=0$, so $fe^{-F}=b$ is a nonzero constant on the connected domain. Choose $a$ with $e^a=b$. Then $L=F+a$ satisfies $e^L=f$. Any two such analytic logarithms differ by a continuous function with values in the discrete set $2\pi i\mathbb Z$, hence by a single constant in that set.

Apply this to $f(z)=z$ when $0\notin\Delta$. For the stated example of a closed connected unbounded set $C$ containing zero, its spherical closure $C\cup\{\infty\}$ is connected. The complement of any component $D$ of $\mathbb C\setminus C$ is the union of this connected set and all other components. Each other component has nonempty boundary in $C$ and thus closure meeting the connected set. Their union with it remains connected. Problem P(i) therefore makes $D$ simply connected.

Writing $L=u+iv$ gives $u=\log|z|$ and $z=|z|e^{iv}$. The imaginary part $v$ is harmonic by the Cauchy–Riemann equations. Two continuous arguments differ by a constant in $2\pi\mathbb Z$. On the positive ray the argument is a constant multiple of $2\pi$ by connectedness, so subtracting that constant gives the unique branch vanishing there.

For the normalized logarithm $L$ define $f_\alpha(z)=\exp(\alpha L(z))$. This analytic determination satisfies $f_0=1$, $f_1=z$, $f_{\alpha+\beta}=f_\alpha f_\beta$, $f_{-\alpha}=1/f_\alpha$, and $(f_\alpha)^n=f_{n\alpha}$ for integers $n$. On $s>0$ it equals $\exp(\alpha\log s)$, in particular the usual $s^t$ for real exponent $t$. Its prescribed values on the positive ray determine it uniquely by the identity theorem.

The printed condition $f_i(s)=s^t$ for all real $t$ is inconsistent, since taking $s=2$ and $t=0,1$ would prescribe two different values for $f_i(2)$. The natural normalization is $f_t(s)=s^t$ for real $t$, or $f_\alpha(s)=\exp(\alpha\log s)$ for every complex $\alpha$. For a family of determinations obtained from a single analytic logarithm, the real-exponent normalization fixes that logarithm, since $e^{2\pi ikt}=1$ for every real $t$ forces $k=0$. The usual exponent identities above hold for a fixed base and chosen logarithm. Unrestricted identities involving products of different bases or repeated noninteger powers can fail for branches. For example on the principal slit plane, $z=w=e^{3\pi i/4}$ gives $\sqrt z\sqrt w=e^{3\pi i/4}$ whereas the principal square root of $zw=-i$ is $e^{-\pi i/4}$.
