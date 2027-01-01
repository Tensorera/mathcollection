# Theorem 15.5. — Effective completion

**Label:** Theorem 15.5.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-general-theory-of-undecidability.tex#L61) · [Consistency check](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-general-theory-of-undecidability.tex#L75)

**Status:** Solved

Enumerate all sentences effectively as $\sigma_0,\sigma_1,\ldots$. Starting with an empty finite list $F_0$, suppose $\Gamma\cup F_n$ is consistent. Let $C_n$ be the conjunction of all sentences in $F_n$, with the empty conjunction interpreted as truth. Test whether $C_n\to\neg\sigma_n$ belongs to $\Gamma$. This is decidable by hypothesis.

If the answer is no, append $\sigma_n$. Otherwise append $\neg\sigma_n$. In the first case inconsistency of the extension would imply the tested sentence by the deduction theorem. In the second case the appended negation is already a consequence of the current consistent set. Thus induction proves consistency at every stage.

Let $\Delta=\operatorname{Cn}(\Gamma\cup\bigcup_n F_n)$ on sentences. Every finite subset of the union lies in some consistent stage, so $\Delta$ is consistent. For every sentence precisely one sign was chosen at its stage, and the opposite sign cannot subsequently be derived. Hence $\Delta$ is complete. To decide a sentence, simulate the construction through its first occurrence and read the sign chosen there. The procedure always halts and gives the correct result. Clearly $\Gamma\subseteq\Delta$.

The printed recursion for $f(m+1)$ tests only the entries with $i<m$, omitting the previously chosen entry $f(m)$. The test must include every previously chosen entry, equivalently $i\le m$ with that indexing. The finite-list construction above corrects this issue.
