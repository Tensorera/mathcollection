# Example. Gaussian integers.

**Label:** Example. Gaussian integers.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch03-s01-ss03-factorization-in-commutative-rings.tex#L131-L145)

The Gaussian integers form a subring of $\mathbf C$ containing one, and they inherit the absence of zero divisors. For $z=a+bi$ let $N(z)=z\bar z=a^2+b^2$. It is a positive integer for $z\ne0$, and $N(zw)=N(z)N(w)$ by multiplicativity of complex conjugation. Thus $N(z)\le N(zw)$ whenever $zw\ne0$.

For $x,y\in\mathbf Z[i]$ with $x\ne0$, write $y/x=u+vi$ in $\mathbf C$. Choose integers $m,n$ with $|u-m|,|v-n|\le1/2$. Put $q=m+ni$ and $r=y-qx$. Then $r\in\mathbf Z[i]$ and

$$N(r)=N(x)((u-m)^2+(v-n)^2)\le\tfrac12N(x)<N(x).$$

Thus $y=qx+r$ with zero remainder or strictly smaller norm, establishing Definition 3.8(ii). Both Euclidean conditions hold.
