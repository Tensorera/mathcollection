# 13.9

**Label:** 13.9

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s09-ex01-exercises.tex#L70)

## Solution

Put $\pi=\zeta_p-1$ and use the logarithmic derivative homomorphisms of §13.7. They vanish on constant $p$-adic units, and $\phi_k(\sigma_a u)=a^k\phi_k(u)$ modulo $p$ by Lemma 13.34.

**(a)** If $\varepsilon\equiv b\pmod p$ with $b\in\mathbb Z$, then $p\nmid b$ and $\varepsilon/b\equiv1\pmod{\pi^{p-1}}$. Lemma 13.33 gives $\phi_k(\varepsilon/b)=0$ for $1\le k\le p-2$. The constant $b$ contributes zero, giving the requested vanishing.

**(b)** Let $g$ be the chosen primitive root and $\xi_g=\zeta_p^{(1-g)/2}(\zeta_p^g-1)/(\zeta_p-1)$. Under $1+T=e^Z$, the operator $D=(1+T)d/dT$ becomes $d/dZ$. A formal logarithmic differentiation gives

$$\frac{d}{dZ}\log\left(e^{(1-g)Z/2}\frac{e^{gZ}-1}{e^Z-1}\right)=\frac{1-g}{2}+\frac{ge^{gZ}}{e^{gZ}-1}-\frac{e^Z}{e^Z-1}.$$

Expanding by the Bernoulli generating series, the constant terms cancel and for even $2\le k\le p-3$ the coefficient of $Z^{k-1}/(k-1)!$ is $(g^k-1)B_k/k$. These coefficients are $p$-integral in the indicated range. Hence $\phi_k(\xi_g)=(g^k-1)B_k/k\pmod p$. Regularity and primitivity of $g$ make this nonzero.

Using $E_i=\prod_{a=1}^{p-1}(\sigma_a^{-1}\xi_g)^{a^i}$, we obtain

$$\phi_k(E_i)=\phi_k(\xi_g)\sum_{a=1}^{p-1}a^{i-k}.$$

The sum is zero modulo $p$ for $i\ne k$ and $-1$ for $i=k$. This proves both assertions.

**(c)** By regularity, $p\nmid h^+$ and Corollary 8.15 gives a basis of $E^+/(E^+)^p$ consisting of the $E_i$. The full unit group modulo $p$th powers additionally has the generator $\zeta_p$ by Proposition 8.10. Write $\varepsilon=\zeta_p^b\prod_i E_i^{b_i}v^p$. Now $\phi_k(\zeta_p)=0$ for $k\ge2$ because its representative $1+T$ has constant logarithmic derivative one. Parts (a) and (b) force each $b_i\equiv0\pmod p$. Finally $\phi_1(\varepsilon)=0$ by the stronger conclusion of (a), whereas $\phi_1(\zeta_p)=1$. Thus $p\mid b$, and $\varepsilon$ is a $p$th power of a global unit.
