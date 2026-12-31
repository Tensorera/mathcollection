# Theorem 6.9. — supply the details

[Embedded request, lines 64–66](../../../../ConvertedLatex%28EN%29/GTM022/chapters/ch09-s06-ex01-exercises.tex#L64-L66) · [Computation formulas](../../../../ConvertedLatex%28EN%29/GTM022/chapters/ch09-s06-ex01-exercises.tex#L16-L59) · [Strong definability, Definition 6.3](../../../../ConvertedLatex%28EN%29/GTM022/chapters/ch09-s06-insoluble-problems-in-arithmetic.tex#L40) · [Theorem 1.16 of Chapter X](../../../../ConvertedLatex%28EN%29/GTM022/chapters/ch10-s01-ex02-exercises.tex#L124)

**Status:** Solved

Let $f=\Psi_M^{(k,\ell)}$. We describe the computation certificate explicitly and then justify the strong ground-provability requirement of Definition 6.3. This last requirement is stronger than merely describing a computation correctly in the standard model.

**Initial and terminal rows.** For the input $\bar n$ the initial state is $q_0$. All the leftward coordinates are blank. Number the rightward positions from zero. Put $b_j=\sum_{i<j}(n_i+1)$ for $1\le j\le k$. Position $t$ contains $s_1$ precisely when $b_j\le t<b_j+n_j$ for some $j$, and contains $s_0$ otherwise. The predicates here are finite combinations of arithmetic comparisons and sums since $k$ is fixed. In the state-function numbering the corresponding coordinate is $2t+1$. This also covers zero-length blocks. For a normalized machine from Chapter IX, Exercise 3.2, the terminal row has the same tape description with the output tuple in place of the input, and some terminal internal state. Alternatively inspect the first $\ell$ blank separators to recover the output by the original convention.

**Finite computation check.** A certificate specifies a number of steps $t$ and the finite rows of a run, including state, head location and tape contents on a common finite window. One can take a window extending $t+1$ squares on either side of the initial interval of length $\sum_i n_i+\max(k-1,0)$, enlarged if needed to contain position zero. At most one square of motion occurs per step, so no relevant square lies outside this window. Use the sequence-number lemma to code each row and then the list of row codes. All required finite lists have codes. Conversely decode such lists using the remainder function, reject incorrectly typed entries, check the initial row as above, and check each successive pair by the unique instruction and the three coordinate rules verified after 6.7. In particular the leftward shift uses the corrected index $y+2$. Require that the last scanned state-symbol pair has no matching instruction. This is a finite check against the fixed instruction table. Finally verify the indicated output tuple. A zero-step computation is allowed when the initial pair is terminal.

The test $C(\bar n,\bar r,w)$ saying that $w$ codes such a certificate is total recursive. All loops are bounded by decoded finite data and the supplied input lengths, and division with positive divisor terminates. Malformed codes are rejected. Every genuine halting computation supplies a certificate. Conversely induction through the checked rows proves that every accepted certificate describes the actual deterministic run. Hence

```math
f(\bar n)=\bar r\quad\Longleftrightarrow\quad
\exists w\ C(\bar n,\bar r,w).
```

One may use the shrinking windows of line 47 instead. The bound at row $j$ is $r+2(t-j)$ because the next coordinate needs at most two further old coordinates. Induction on $j$ proves agreement on each such window. A positive terminal-state check avoids relying on the universal denial of all longer computations on line 59.

**Ground provability.** The printed proof does not justify that an arbitrary bounded universal assertion with a numerical bound can be verified in $\mathcal N_0$ by checking just the standard values below it. Here is a way to complete the proof that avoids that assumption, using the stronger arithmetic representation result established later in the volume. By Chapter X, Theorem 1.16, the total recursive characteristic function of $C$ has a Diophantine graph. Set its output to $1$ and include $w$ among the existential witnesses. We obtain an integral polynomial $P$ with

```math
f(\bar n)=\bar r\quad\Longleftrightarrow\quad
\exists\bar u\in\mathbf N^d\ P(\bar n,\bar r,\bar u)=0.
```

This application concerns a total recursive checker, so it does not presuppose representability in $\mathcal N_0$. Split $P=P_+-P_-$ into polynomials with nonnegative coefficients. Express $P_+=P_-$ in the graph language of addition and multiplication by existentially naming every intermediate value in their finite expression trees and equating the final values. Call the resulting existential formula $D(\bar x,\bar y)$, including quantifiers for $\bar u$.

If the computation has the given output, use the actual witnesses and intermediate natural values. Exercise 6.6 proves all the true ground graph equations in $\mathcal N_0$. Equality, conjunction and existential introduction prove $D(\bar n,\bar r)$ there and hence in $\mathcal T$. Conversely a proof in $\mathcal T$ implies truth in its standard model. The polynomial characterization then gives the actual halting computation with that output. If the machine diverges on the input, no output instance is provable. This proves exactly the equivalence in Definition 6.3 for all arities. The last step uses the later Diophantine theorem rather than assuming that the uncorrected formulas on lines 25, 47 and 59 already supply the missing syntactic proof.
