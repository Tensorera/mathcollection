# Lemma 22.6. — Independent axioms in a countable language

**Label:** Lemma 22.6.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch22-the-interpolation-theorem.tex#L251)

**Status:** Solved

Enumerate the sentences of the theory as $\varphi_0,\varphi_1,\ldots$, allowing repetitions when needed. Put $\psi_i=(\bigwedge_{j<i}\varphi_j)\to\varphi_i$, with the empty antecedent interpreted as truth. Retain precisely the nonvalid $\psi_i$.

Every model of the theory satisfies all retained implications. Conversely, induction on $i$ shows that every model of the retained set satisfies $\varphi_i$. All earlier conjuncts hold by induction, and the implication is either retained or logically valid. Thus the two sets are equivalent.

For a retained $\psi_i$, choose a countermodel to that implication. It satisfies all $\varphi_j$ for $j<i$ and falsifies $\varphi_i$. Therefore it satisfies each earlier implication through its consequent and each later implication through failure of an antecedent conjunct. It refutes precisely the selected implication among the retained ones. This proves independence. The theory consisting entirely of validities has the empty independent axiomatization.
