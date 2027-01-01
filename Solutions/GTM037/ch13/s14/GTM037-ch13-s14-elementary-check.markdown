# Elementary decision methods following Corollary 13.6

**Label:** Elementary decision methods following Corollary 13.6.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch13-s14-the-theory-of-omega-s.tex#L118)

**Status:** Solved

For successor, an elementary bound can be obtained without expanding repeated normal forms. Let $N$ be the input word length, let $q$ be the quantifier depth and let $M\ge1$ bound the successor exponents in its terms. Include zero among the distinguished values even in the reduct. Put $B_r=2^r(M+1)$.

For assignments to a finite list of variables, record the order and coincidences of their values and zero, and each consecutive positive gap exactly when below $B_r$, recording all larger gaps by a single large symbol. Assignments with the same record agree on every formula of depth at most $r$ with the stated term bound. At depth zero all tests of differences by at most $M$ are determined. For the induction, inserting a new point in a short gap can be copied exactly. In a gap at least $2B_{r-1}$, copy its distance from an endpoint if that distance is below $B_{r-1}$, and otherwise choose a point at least $B_{r-1}$ from both ends. These cases give matching records at depth $r-1$ in both directions. The unbounded final interval is treated by the same one-sided rule. This proves the quantifier step.

Represent each large finite gap by its threshold. At any recursive evaluation step one need test only equality with existing points, each position in the represented finite gaps, and the first $B_{r-1}$ positions after the last point. The bounded representative uses at most $(N+2)B_q$ as a coordinate. The evaluation tree has depth at most $N$ and branching bounded by a fixed polynomial in $N$ times $2^N$. Its complete labeled computation can be encoded with a fixed-height exponential bound in $N$ and checked by bounded quantification. Hence the procedure is elementary for elementary symbol coding. The reduct uses the same bound.

For integer addition the elementary bound also follows from the classical elementary decision bounds for Presburger arithmetic, after the effective linear translation of terms and inequalities. For pure equality a direct evaluation using at most the number of quantified variables as representatives suffices. These latter facts explain the corresponding complexity remark for the chapter's other examples.
