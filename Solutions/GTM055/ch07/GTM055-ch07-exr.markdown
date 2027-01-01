# Chapter 7 · R.

**Label:** R.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex07-problems.tex#L142-L152) · [Essential supremum and range](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex06-problems.tex#L476-L488)

**Status:** Solved

**(i)** Interpreting the closed disk of radius zero as $\{0\}$, the condition is exactly $|f|\le R$ almost everywhere. Thus existence of such a radius is essential boundedness. If $r$ is the infimum of admissible nonnegative radii, select admissible $R_n<r+1/n$. Outside the union of their exceptional null sets one has $|f|\le r$, so $r$ is itself admissible. It is the essential supremum of $|f|$ for positive total measure, and is zero on a null space under the nonnegative-radius convention. Literally the closure of the open disk $D_0(0)$ would be empty, so the radius-zero notation needs this customary closed-ball interpretation.

Let $K$ be the essential range. Its complement is the union of the open balls whose inverse images are null. Indeed failure of the defining condition provides such a ball about the given point, and every point of such a ball has a smaller ball with the same null-preimage property. Hence $K$ is closed. A countable base of the plane expresses this union as a countable union of basic open sets with null inverse images. Thus $\mu(f^{-1}(\mathbb C\setminus K))=0$. For any other closed $F$ with this property, every point outside $F$ admits a ball disjoint from $F$ with null inverse image, so it lies outside $K$. Therefore $K\subseteq F$, proving minimality.

**(ii)** If $|f|\le M$ almost everywhere, $|fg|\le M|g|$ almost everywhere for integrable $g$, so $fg$ is integrable. Equal representatives almost everywhere give equal products almost everywhere. Hence $M_f$ is well defined and linear. The identities $M_f+M_h=M_{f+h}$, $aM_f=M_{af}$, $M_fM_h=M_{fh}=M_hM_f$ and $M_1=I$ prove the algebra assertion.

If zero is outside the essential range, some $c>0$ satisfies $|f|\ge c$ almost everywhere. Defining $h=1/f$ where $|f|\ge c$ and zero elsewhere gives an essentially bounded measurable function with $M_hM_f=I=M_fM_h$.

The converse at line 152 is false on arbitrary measure spaces. Take $X=\{a,b\}$ with all subsets measurable, $\mu(\{a\})=1$ and $\mu(\{b\})=\infty$. Let $f(a)=1$ and $f(b)=0$. Every integrable function vanishes at $b$, so $M_f$ is the identity on the nonzero space of integrable classes, hence invertible. Yet zero belongs to the essential range of $f$ because its inverse image has infinite measure.

The converse holds if every positive-measure measurable set contains a subset of positive finite measure, in particular for sigma-finite measures. Indeed if $M_hM_f=I$ with $h$ essentially bounded, applying to $[\chi_E]$ for every finite-measure $E$ gives $hf=1$ almost everywhere on each such $E$. A positive-measure failure set would contain a positive finite-measure subset, a contradiction. Thus $hf=1$ almost everywhere and $|f|\ge1/\max(1,\|h\|_\infty)$ almost everywhere. This excludes zero from the essential range and proves the corrected equivalence.
