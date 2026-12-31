# GTM036 · 20E

- **Statement:** [ch05-ex05-problems.tex · 20E](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex05-problems.tex)
- **Status:** Solved

No. Construct a real dual pair $(E,F)$ in which every countable independent sequence on either side admits arbitrary prescribed scalar evaluations by an element of the other side, yet $F$ is smaller than the full algebraic dual of $E$.

Start with spaces of dimension continuum $\mathfrak c$ paired by matching basis coordinates. At each successor stage, for every countably infinite independent sequence in the current first space and every real sequence of prescribed values, adjoin a distinct basis vector to the second space. Pair it with the old first space by extending the prescriptions linearly using basis extension. Do the symmetric construction simultaneously on the other side and assign zero between new vectors. This extends the previous bilinear pairing consistently. At limit stages take unions. Continue up to the first uncountable ordinal, taking the union there. Each stage adds at most $\mathfrak c^{\aleph_0}=\mathfrak c$ vectors and there are at most $\mathfrak c$ stages, so both dimensions and set cardinalities remain $\mathfrak c$. Each countable sequence in the final union appeared together at a stage since countably many countable ordinals have countable supremum. Thus the prescription property holds, in particular separating points by extending singletons to independent sequences.

Give $E$ the weak topology for $F$. Its dual is $F$ by finite coordinate factorization. Every weakly bounded set on either side lies in a finite dimensional subspace, since otherwise an independent sequence therein could be tested with prescribed values $1,2,\ldots$. Thus uniform convergence on bounded subsets gives just the opposite weak topology on either side, by bounding finitely many coordinates on each finite dimensional bounded set. The strong bidual is therefore exactly $E$ with its original topology, proving reflexivity.

Yet $E$ embeds densely in the algebraic dual $F'$ with pointwise topology. Every finite independent tuple in $F$ admits arbitrary values by the prescription property, giving density. The embedding is proper since $F'$ has cardinal $2^{\mathfrak c}$ by assigning values on a basis. A complete subspace of this Hausdorff product of scalar lines would be closed. Thus $E$ is incomplete.
