# Lemma 17.10. — Provable evaluation of coded terms

**Label:** Lemma 17.10.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch17-unprovability-of-consistency.tex#L439)

**Status:** Solved

Work in $\mathcal P$ with the proof predicate for $\Gamma$. Write $[a]$ for the term coded by $Nm(a)$ in descriptions of coded proofs. Equation (11) proves by induction that these are term codes and $[a+1]$ is syntactically $s[a]$. Fixed proofs of universal defining equations can be instantiated at these terms. Concatenating proofs and appending instances of logical axioms implements equality substitution, transitivity and modus ponens. Each such fixed proof pattern is verified by the block argument of 17.9, uniformly for term codes. Thus the following inductions assert existence of proofs, including at variable inputs, rather than merely checking standard numeral instances.

For zero and successor the coded equations reduce to reflexivity. For addition induct on $b$. Instantiate $x+0=x$ at $[a]$. At the step instantiate $x+sy=s(x+y)$, apply successor congruence to the proof of $[a]+[b]=[a+b]$, and compose. Equation (11) and $a+sb=s(a+b)$ identify the final code. This is the missing inference at line 542. Multiplication uses the same induction with $x\cdot sy=x\cdot y+x$ and the established addition result. Projections follow by instantiation.

For absolute difference choose the smaller input internally and use the addition proof for the difference witness. This supplies a coded proof of the comparison by existential introduction and of the defining addition equation. Cancellation gives the desired equality. For division by zero instantiate its axiom. For $b>0$ put $q=[a/b]$ in the arithmetic of the evaluating theory. The inequalities $qb\le a<(q+1)b$ have gap witnesses. The multiplication and addition results give coded proofs of these inequalities on the corresponding numerals by introducing the gaps, and positivity of $b$ follows from its predecessor witness. Instantiate the fixed uniqueness theorem for quotient to conclude.

For composition instantiate its equation, replace the inner terms by their proved numeral values and use the outer evaluation proof. For a bounded sum induct on the bound, beginning with zero. At the step combine the recursion equation, the preceding sum evaluation, the inner function evaluation and addition. For products use one and multiplication instead. Every invocation uses either a simpler symbol or an earlier value in an internal induction. This yields precisely the coded equality in the lemma.
