# III. Random walk. 2. Gambler's ruin.

**Label:** III. Random walk. 2. Gambler's ruin.

[Source](../../../../ConvertedLatex%28EN%29/GTM045/chapters/ch03-s01-ss01-the-method-of-indicators.tex#L231)

**Status:** Solved

**(a)** Conditioning on the first displacement gives $P_x=\sum_y p_{y-x}P_y$. Line 234 reverses the displacement. For nearest neighbors and $0<p,q<1$, the recurrence says $p(P_{x+1}-P_x)=q(P_x-P_{x-1})$. Sum the geometric sequence of differences using $P_0=1,P_a=0$. With $h=q/p$ this gives $(h^a-h^x)/(h^a-1)$ for $h\ne1$, and $1-x/a$ for $h=1$. Absorption occurs almost surely since every block of $a$ successive wins forces exit if still inside, with fixed positive probability.

For $n\ge1$ let $Q$ be the transition matrix restricted to $1,\ldots,a-1$, with superdiagonal $p$ and subdiagonal $q$. Ruin at $n$ has mass $q(Q^{n-1})_{x1}$. For $D_{jj}=(q/p)^{j/2}$, $D^{-1}QD$ has both off-diagonals $\sqrt{pq}$. Its orthonormal eigenvectors have entries $\sqrt{2/a}\sin(j\theta_k)$, $\theta_k=\pi k/a$, $1\le k<a$, with eigenvalues $2\sqrt{pq}\cos\theta_k$. This follows by the sine addition formula, zero endpoint values and $\sum_{j=1}^{a-1}\sin^2(j\theta_k)=a/2$ from the geometric series. Consequently

```math
P_{xn}=\frac{2^n}{a}p^{(n-x)/2}q^{(n+x)/2}\sum_{k=1}^{a-1}\cos^{n-1}\theta_k\sin\theta_k\sin(x\theta_k).
```

The mass vanishes for $n<x$ or wrong parity by path counting. At $p=0$ ruin is certain at $n=x$, and at $p=1$ it never occurs. At time zero only a start at zero gives immediate ruin among $0,\ldots,a$.

**(b)** Lines 246 and 248 disagree about the upper killing boundary. For the stated survival interval $[a,b]$ containing zero the killing sites are $a-1,b+1$. Set $L=b-a+2=c+2$. Shifting to $1,\ldots,L-1$ places the start at $1-a$. Matrix multiplication sums the weights of exactly the paths staying inside, hence survival is the corresponding row sum of $A^n$. The preceding sine diagonalization with $p=q=1/2$ gives eigenvalues $\cos\theta_j$, $\theta_j=\pi j/L$. Summing the sine entries over the row destinations gives $\sum_{h=1}^{L-1}\sin(h\theta_j)=0$ for even $j$ and $\cot(\theta_j/2)$ for odd $j$, by summing a geometric progression. Thus

```math
P_n=\frac2L\sum_{1\le j<L,\ j\text{ odd}}\cos^n\theta_j\sin((1-a)\theta_j)\cot(\theta_j/2).
```

Line 262 misses the half-angle. For literal killing at $b$ use the interval $[a,b-1]$ and $L=b-a+1$ instead, provided the start is inside. A start on a killing site dies immediately. If both killing sites lie strictly to one side of zero, only the nearer site can be reached first. For distance $d$ to it, survival is $1-\sum_{t\le n,\ t\ge d,\ t-d\text{ even}}(d/t)\binom t{(t-d)/2}2^{-t}$ by the reversed ballot argument.
