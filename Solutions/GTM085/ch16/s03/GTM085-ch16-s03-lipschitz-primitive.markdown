# 16.3.9 Remarks (the primitive and second differences)

**Label:** 16.3.9 Remarks (the primitive and second differences)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L352)

Let $A$ be the distribution with Fourier coefficients $\phi(n)$ and define $\widehat\Phi(0)=0$, $\widehat\Phi(n)=\phi(n)/(in)$ for $n\ne0$. Then $\Phi'=A-\phi(0)$ in distributions, since differentiation multiplies the $n$th coefficient by $in$. If $A=k\in L^1$, $\Phi$ is the periodic primitive of $k-\int k\,dm$ with its mean adjusted to zero. This identifies the omitted constant-frequency term.

For $a>0$, the absolutely continuous representative satisfies

$$\Phi(x+a)+\Phi(x-a)-2\Phi(x)=\int_0^a[k(x+t)-k(x-a+t)]\,dt.$$

Consequently the $L^1$ norm of the second difference is bounded by $a\|T_ak-k\|_1$. The Fourier multiplier of this second difference is $2\cos(na)-2$, explaining its appearance in the stated Zygmund condition. This primitive identity does not require that every multiplier in the cited self-map theorem have an integrable kernel.
