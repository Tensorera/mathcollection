# 17.2.5. Theorem. (iii) Collecting the product.

**Label:** 17.2.5. Theorem. (iii) Collecting the product.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s17-ss02-finitely-generated-nilpotent-groups.tex#L98)

**Status:** Solved

Write $x=a_1^{\xi_1}a_2^{\xi_2}\cdots a_s^{\xi_s}$ and $y=a_1^{\eta_1}a_2^{\eta_2}\cdots a_s^{\eta_s}$. Moving the initial power of $a_1$ in $y$ past the remaining factors of $x$ gives

$$xy=a_1^{\xi_1+\eta_1}\prod_{i=2}^s(a_1^{-\eta_1}a_i a_1^{\eta_1})^{\xi_i}\prod_{i=2}^s a_i^{\eta_i},$$

with products in increasing index order. Conjugation preserves products and integer powers. Replacing each conjugated $a_i$ by the inverse of the conjugated $a_i^{-1}$ yields exactly the source's expression with exponent $-\xi_i$.

Under the stated commutator convention $[a_1^\eta,a_i]a_i^{-1}=a_1^{-\eta}a_i^{-1}a_1^\eta$. Every factor after $a_1^{\xi_1+\eta_1}$ lies in $G_2$. If the coordinates of these commutators are polynomial in $\eta$, the inductive multiplication and powering formulas for the shorter basis of $G_2$ consequently make the entire tail polynomial in the original coordinates. The first coordinate is $\xi_1+\eta_1$.
