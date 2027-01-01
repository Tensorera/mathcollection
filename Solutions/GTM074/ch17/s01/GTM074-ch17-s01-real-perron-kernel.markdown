# 17 THE EXPLICIT FORMULA FOR ψ(x)

**Label:** §17, footnote 1 — Real-variable proof of the truncated Perron inequalities

**Status:** Solved

[Source, lines 54–96](../../../../ConvertedLatex%28EN%29/GTM074/chapters/ch17-the-explicit-formula-for-psi-x.tex#L54-L96)

Put $x=\log y\ne0$, $H(x)=1$ for $x>0$ and $0$ for $x<0$, and $K_T(v)=\sin(Tv)/(\pi v)$ with its continuous value at zero. Parametrizing the finite integral and using $1/(c+it)=\int_0^\infty e^{-(c+it)u}\,du$ gives, by absolute integrability before evaluating the finite inner integral,

$$e^{-cx}I(y,T)=\int_0^\infty e^{-cu}K_T(x-u)\,du.$$

Define $F_T(v)=\pi^{-1}\int_0^{Tv}(\sin w)/w\,dw-\tfrac12\operatorname{sgn}v$ away from zero. Its derivative there is $K_T$, and its jump at zero is $-1$. Integration by parts, splitting at $u=x$ when $x>0$, therefore gives

$$e^{-cx}(I(y,T)-H(x))=F_T(x)-c\int_0^\infty e^{-cu}F_T(x-u)\,du.$$

For $z>0$, $0<\int_0^z\sin w/w\,dw<\pi$. Indeed the successive half-wave integrals alternate with strictly decreasing absolute sizes, and the first is less than $\pi$. Thus $|F_T(v)|<1/2$ for $v\ne0$. The integral weights have total mass one, proving the strict bound $|I-H|<y^c$.

For the sharper bound first let $T\to\infty$ in the preceding identity. The Dirichlet integral is $\pi/2$ on the positive half-line, so $F_T(v)\to0$ for $v\ne0$ and dominated convergence applies. For completeness, inserting $e^{-aw}$ with $a>0$ gives the integral $\arctan(1/a)$ by differentiating in $a$ and using its limit zero at infinity. Integration by parts bounds the tails uniformly in $a\ge0$ by $2/R$ beyond $R$, justifying $a\downarrow0$.

Consequently the error divided by $y^c$ is the negative of $\pi^{-1}\Re\int_T^\infty e^{itx}/(c+it)\,dt$. This notation abbreviates two real sine and cosine integrals. Integration by parts bounds its absolute value by

$$\frac1{\pi|x|}\left(\frac1{\sqrt{c^2+T^2}}+\int_T^\infty\frac{dt}{c^2+t^2}\right)\le\frac2{\pi T|x|}<\frac1{T|x|}.$$

Combining both estimates yields $|I(y,T)-\delta(y)|<y^c\min(1,1/(T|\log y|))$ for both $y<1$ and $y>1$, without moving a contour.
