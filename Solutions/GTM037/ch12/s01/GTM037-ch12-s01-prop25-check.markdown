# Proposition 12.25. — Ideals and additional sentence axioms

**Label:** Proposition 12.25.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch12-chapter-12-cylindric-algebras.tex#L379)

**Status:** Solved

The final subscript $\Lambda$ in the source should be $\Delta$, the sentence set just defined. For $\gamma\in\Gamma$ its class is $1$, hence $-[\gamma]=0\in I$ and $\Gamma\subseteq\Delta$.

The natural map $q([\varphi]_\Gamma)=[\varphi]_\Delta$ is well-defined because every model of $\Delta$ is a model of $\Gamma$. It is an onto homomorphism by the formula definitions. We show that its zero fiber is $I$.

If $[\varphi]_\Gamma\in I$, existentially close all its free variables, producing a sentence $E$. Closure of $I$ under the corresponding cylindrifications gives $[E]_\Gamma\in I$. Hence $\neg E\in\Delta$, and $\varphi$ is false under every assignment in every model of $\Delta$. Therefore $q([\varphi]_\Gamma)=0$.

Conversely if this image is zero, $\Delta\models\neg E$. Compactness gives finitely many $\delta_1,\ldots,\delta_n\in\Delta$ whose conjunction implies $\neg E$. Thus in the original algebra $[\varphi]\le[E]\le\sum_{j=1}^n-[\delta_j]$. Every summand belongs to $I$, hence so does $[\varphi]$. The empty list gives the same conclusion with upper bound zero. Proposition 12.18 now supplies the isomorphism $\mathfrak M_\Gamma^{\mathcal L}/I\cong\mathfrak M_\Delta^{\mathcal L}$.
