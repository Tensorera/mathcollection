# Lemma 21.24. — Extracting a finite existential condition

**Label:** Lemma 21.24.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L250)

**Status:** Solved

By compactness there is a finite $D\subseteq\Delta$ such that $\Gamma\cup D\models\varphi$. Let $\chi$ be the conjunction of its diagram literals. Replace the distinct new constants occurring in $\chi$ by distinct fresh variables $\vec y$, obtaining $\chi'(\vec y)$, and put $\psi=\exists\vec y\,\chi'(\vec y)$. The elements originally named witness $\mathfrak A\models\psi$.

If a model of $\Gamma$ satisfies $\psi$, interpret the finitely many names by its witnesses and all other names arbitrarily. The expansion satisfies $D$ and hence $\varphi$. Since $\varphi$ is in the original language, the reduct also satisfies it. Thus $\Gamma\models\psi\to\varphi$. If $D$ is empty, take the valid existential sentence $\exists y(y=y)$. The diagram literals also show that $\psi$ can be chosen primitive in the sense of 21.26.
