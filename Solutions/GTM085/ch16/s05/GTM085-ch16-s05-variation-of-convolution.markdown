# 16.5.3(2) (bounded variation of ψ)

**Label:** 16.5.3(2) (bounded variation of ψ)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch16-s05-a-theorem-of-kaczmarz-stein.tex#L94)

Write $B=B_{p'}(\Phi)$ for the supremum in (16.5.1). Hölder's inequality gives

$$\left|\sum_k[\psi(b_k)-\psi(a_k)]\right|\leq\left\|\sum_k[\Phi(b_k-\cdot)-\Phi(a_k-\cdot)]\right\|_{p'}\|f\|_p\leq B\|f\|_p.$$

For the second inequality reflect the integration variable and replace each interval by $[-b_k,-a_k]$. The reversed increments contribute one common minus sign, which leaves the norm unchanged.

For a partition let $d_j$ be the successive complex increments of $\psi$. The estimate applies to every subset of these increments. Selecting separately those with positive and negative real parts gives $\sum_j|\Re d_j|\leq2B\|f\|_p$. The same argument for imaginary parts gives $\sum_j|\Im d_j|\leq2B\|f\|_p$. Consequently $\operatorname{Var}(\psi)\leq4B\|f\|_p$. This supplies the passage from bounds on sums to the absolute variation.
