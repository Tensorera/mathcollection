# Lemma 22.7. — Combining axioms with independent members

**Label:** Lemma 22.7.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch22-the-interpolation-theorem.tex#L268)

**Status:** Solved

Choose an injection $h:\Gamma\to\Delta$, possible by the cardinal inequality. The injectivity is essential for this construction. Set $\Theta=\{\gamma\land h(\gamma):\gamma\in\Gamma\}\cup(\Delta\setminus h[\Gamma])$. Each original sentence follows from $\Theta$ by conjunction elimination or direct membership, and every member of $\Theta$ follows from $\Gamma\cup\Delta$.

For each $\delta\in\Delta$, hypothesis (ii) supplies a model satisfying $\Gamma$ and every other member of $\Delta$ but falsifying $\delta$. If $\delta$ is unpaired, this model falsifies that singleton axiom and satisfies all remaining members of $\Theta$. If $\delta=h(\gamma)$, it falsifies the corresponding conjunction and satisfies every other conjunction because the injection uses each $\delta$ at most once. It also satisfies all unpaired axioms. Thus every member of $\Theta$ is indispensable, proving independence.
