# Theorem 22.2 — Robinson's consistency theorem

**Label:** Theorem 22.2

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch22-the-interpolation-theorem.tex#L82)

**Status:** Solved

Suppose $\Gamma_1\cup\Gamma_2$ is inconsistent. By compactness select finite subsets with conjunctions $\alpha$ from $\Gamma_1$ and $\beta$ from $\Gamma_2$ such that $\models\alpha\to\neg\beta$. Craig interpolation gives $\chi$ with $\models\alpha\to\chi$ and $\models\chi\to\neg\beta$. Condition (ii) ensures that every symbol of $\chi$ is in $\mathcal L_0$.

Thus $\Gamma_1\models\chi$ and $\Gamma_2\models\neg\chi$. By conservativity both $\chi$ and $\neg\chi$ follow from $\Gamma_0$, contradicting its consistency. Therefore the union is consistent. Any extra symbols of the ambient language can be interpreted arbitrarily in a model of the union.
