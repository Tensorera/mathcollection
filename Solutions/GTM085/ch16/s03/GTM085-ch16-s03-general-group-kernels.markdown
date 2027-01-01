# 16.3.10 (the general group kernel question)

**Label:** 16.3.10 (the general group kernel question)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s03-representation-theorems-for-m-operators.tex#L372)

The conclusion depends on the meaning of convolution and the exponent. If principal values are admitted, the periodic Hilbert kernel $\cot(x/2)$, up to normalization, has a nonintegrable singularity of order $1/x$ at zero. Its principal-value operator is bounded on $L^q$ for $1<q<\infty$ by the conjugate-function theorem, with pointwise principal values understood almost everywhere. Thus a bounded convolution operator need not have an absolutely integrable kernel.

Even with ordinary integrals and a locally integrable kernel, take $G=\mathbb Z$ with counting measure and $k(0)=0$, $k(n)=1/n$ for $n\ne0$. Convolution with finitely supported inputs is an ordinary finite sum at every point. The discrete Hilbert transform is bounded on $\ell^q$ for $1<q<\infty$. In particular at $q=2$ this follows directly because $\sum_{n\ne0}e^{inx}/n=i(\pi-x)$ for $0<x<2\pi$, a bounded Fourier multiplier. Yet $\sum_n|k(n)|=\infty$. Endpoint bounds for locally integrable kernels give stronger conclusions, as shown in the following argument.
