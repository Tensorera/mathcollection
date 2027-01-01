# Lemma 4.4, localization and coherence verification

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch04-s05-finiteness-theorem.tex#L16)

**Label:** Lemma 4.4, localization and coherence verification

**Status:** Solved

Work on a normal affine open $V=\operatorname{Spec}A$ and put $M=\Gamma(V,\mathcal O(D))$. For $f\ne0$, restriction embeds $M_f$ into the rational-function field because $A$ is a domain. Given a nonzero section $s$ on $D(f)$, every prime divisor outside the support of $\operatorname{div}(f)$ already satisfies the required inequality $\operatorname{ord}_P(s)+D_P\ge0$. For the finitely many remaining divisors, $\operatorname{ord}_P(f)>0$. Choose one $N\ge0$ so that $N\operatorname{ord}_P(f)+\operatorname{ord}_P(s)+D_P\ge0$ for all of them. Then $f^Ns\in M$, proving that the localized module gives all sections on $D(f)$. The zero section and the empty open are immediate. These identifications commute with restriction, so $\mathcal O(D)|_V\cong\widetilde M$.

For each positive coefficient $D_P$ choose a nonzero $a_P$ in the height-one prime defining $P$, and take $\psi=\prod_{D_P>0}a_P^{D_P}$. Its divisor dominates $D$, since regular functions have nonnegative orders and $a_P$ has positive order at $P$. Thus $\psi M\subseteq A$ by normality. This is an ideal of the Noetherian ring $A$, hence finitely generated, and multiplication by $\psi$ identifies it with $M$. Therefore $\mathcal O(D)$ is coherent locally and hence globally.
