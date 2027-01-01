# Theorem 6.26, lower derivative induction

**Label:** Theorem 6.26, lower derivative induction

**Status:** Solved

[Statement](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch06-s04-differential-operators-on-l-2-a-b-with-constant-coefficients.tex#L24) · [Induction step](../../../../ConvertedLatex%28EN%29/GTM068/chapters/ch06-s04-differential-operators-on-l-2-a-b-with-constant-coefficients.tex#L100)

Let $I_j=\int_a^b|f^{(j)}|^2$. The preceding estimate at order $k+1$ gives $I_k\le\epsilon I_{k+1}+C_0I_0$ for any prescribed $\epsilon>0$. The induction hypothesis at order $k$ with parameter one gives $I_j\le I_k+C_jI_0$ for every $j<k$. Combining them yields $I_j\le\epsilon I_{k+1}+(C_0+C_j)I_0$. Taking a maximum over the finitely many constants gives a common bound for all $j\le k$.

For clarity, the absorption used immediately before line 100 can be justified without subtracting infinite integrals. Apply the estimates on finite interior intervals tiled by subintervals of a fixed sufficiently small length, where all derivative integrals are finite. The constants in the second-derivative estimate depend on that length. The lower-order estimates can likewise be applied separately on those equal-length subintervals with a common constant by translation. Sum and absorb on a finite union, then exhaust the original interval using a fixed equal-length partition when endpoints allow it. On a bounded interval use lengths dividing the interval and take the endpoint traces by first applying the estimates on interior subintervals with lengths bounded below and above by fixed positive multiples of the chosen length. Rescaling to a fixed interval gives uniform constants. Monotone convergence then supplies the estimate on the full interval. If either $I_0$ or $I_{k+1}$ is infinite the asserted extended-real inequality is automatic.
