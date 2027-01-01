# 10.8

**Label:** 10.8

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch10-s04-ex01-exercises.tex#L72)

## Solution

**(a)** Use the perfect Kummer pairing $\langle h,b\rangle=h(\beta)/\beta$ with $\beta^p=b$, where representatives in $L^\times$ are understood. Since $H$ fixes $W_p$, the ratio does not change on changing the root. Multiplication of the representative by a $p$th power also leaves it unchanged. The pairing defines the Kummer isomorphism $h\mapsto f_h$ from $H$ to $\operatorname{Hom}_{\mathbb Z}(B,W_p)$.

For $g\in G$ choose a lift $\widetilde g$ to $\operatorname{Gal}(L'/K)$. A root representing $g^{-1}b$ is $\widetilde g^{-1}\beta$. Thus

$$f_{ghg^{-1}}(b)=\frac{\widetilde g h\widetilde g^{-1}(\beta)}{\beta}=g\bigl(f_h(g^{-1}b)\bigr).$$

Conjugation is independent of the lift since $H$ is abelian. This proves precisely the prescribed equivariance.

**(b)** Write $D=\operatorname{Hom}_{\mathbb Z}(B,W_p)$ and use additive notation on the exponent-$p$ groups. The action on $W_p$ is multiplication by $\omega(g)$. Put $\rho=\omega\chi^{-1}$. Averaging in the idempotent gives, for $f\in D$,

$$\begin{aligned}(\varepsilon_\rho f)(b)&=|G|^{-1}\sum_{g\in G}\rho(g)\omega(g)^{-1}f(gb)\\&=f\left(|G|^{-1}\sum_{g\in G}\chi(g)^{-1}gb\right)=f(\varepsilon_\chi b).\end{aligned}$$

The averaging is legitimate because the coefficient of the identity in the stipulated integral one-dimensional idempotent is $1/|G|$, so $p\nmid|G|$. The resulting maps are exactly those that vanish on $(1-\varepsilon_\chi)B$. Restriction to $\varepsilon_\chi B$ is an isomorphism onto its dual, with inverse extension by composition with $\varepsilon_\chi$. Equivariance follows because the idempotent is central. Therefore $\operatorname{Hom}_{\mathbb Z}(\varepsilon_\chi B,W_p)\simeq\varepsilon_{\omega\chi^{-1}}D$ as claimed. For $\chi=\omega^i$ the reflected character is $\omega^{1-i}$, explaining the index relation in Theorem 10.9.
