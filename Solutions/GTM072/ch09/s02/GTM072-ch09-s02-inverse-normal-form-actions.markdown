# 9.2.3 Uniqueness of Normal Forms

**Label:** 9.2.3 embedded verification — the relators tt⁻¹ and t⁻¹t

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM072/chapters/ch09-s02-ss03-uniqueness-of-normal-forms.tex#L19-L25)

Let $N=[g]W$ be a normal form, with $W$ empty or beginning in a stable letter. Write $g=br$ using $b\in B$ and the fixed representative $r$ of $Bg$. Applying $\Phi_{t^{-1}}$ initially produces $[\phi(b)]t^{-1}[r]W$.

If no cancellation occurs, the leading coefficient $\phi(b)$ belongs to $C$, so applying $\Phi_t$ passes it through as $b$ with residue 1. The newly inserted $t$ cancels $t^{-1}$ and the remaining coefficient is $br=g$. We recover $N$.

If the first application cancels a stable letter, then $r=1$ and $W=t[h]V$ with $h$ the chosen representative of $Ch$. Its result is $[\phi(b)h]V$. The unique $C$-factorization of this coefficient is precisely $\phi(b)\cdot h$. Applying $\Phi_t$ consequently reconstructs $[b]t[h]V$, with no further cancellation because the original form was normal. Again the result is $N$.

Hence $\Phi_t\Phi_{t^{-1}}$ is the identity. Interchanging $B,C$, replacing $\phi$ by $\phi^{-1}$ and interchanging the stable letters gives the identical two-case proof for $\Phi_{t^{-1}}\Phi_t$. Both omitted relators therefore act trivially.
