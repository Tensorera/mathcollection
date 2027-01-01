# Theorem 5.5. (proof verification)

**Label:** Theorem 5.5. (proof verification)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch05-recursion-theory.tex#L105) · [Definitions 5.1 and 5.3](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch05-recursion-theory.tex#L12) · [Lemmas 3.10–3.16](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch03-recursive-functions-turing-computability.tex#L206) · [Lemma 3.38](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch03-recursive-functions-turing-computability.tex#L477)

**Status:** Solved

Definition 5.1(i) prints the domain of the tape description $F$ where the domain of the partial function $f$ is required. In Definition 5.3(ii) the second left-hand argument is printed $y$ instead of $y+1$, and (iii) has a corrupted successor symbol. The verification uses the recursive step at $y+1$, as in Definition 2.28 and the intended partial recursion scheme.

**Partial recursive implies partial Turing computable.** Successor and projections already have total machines. The connecting instructions between submachines preserve the current tape and pass control onwards only when the preceding submachine would have halted. Thus a subcomputation that diverges cannot accidentally transfer control.

For composition compute the inner values on copies of the input, retaining earlier outputs, then call the outer machine on the resulting blocks. If an inner call diverges, the whole run diverges. Otherwise the outer call terminates exactly on its domain. The cleaning routine is reached precisely after successful completion and restores the specified input and output format. This implements strict partial composition, even for unused outer arguments.

For recursion first compute the base value, then perform the successive step computations up to the counter given in the input. Induction on the counter shows that stage $j$ is completed precisely when the base and all preceding required step values exist, and its stored result is then the recursive value at $j$. A missing stage prevents later stages from being attempted. The constant-base version has the same argument with the initial numeral written directly.

For minimalization try $0,1,\ldots$ in order. A defined positive result advances the trial. A zero terminates with the trial numeral. An undefined result makes the machine run forever, and infinitely many positive results do so as well. This is exactly the domain condition of Definition 5.3(iv). The terminating branches use the same finite copying and cleanup routines as the total constructions.

**Partial Turing computable implies partial recursive.** Fix a computing machine of code $e$. The syntactic predicates for configurations, valid steps, initial data, final stopping and output from Chapter 3 examine finite codes, so their elementary definitions do not require universal termination. For canonical input $\mathbf x$, the predicate $T_m(e,\mathbf x,u)$ therefore still describes a completed computation with the required output. There exists such a code exactly when $\mathbf x$ is in the domain. The function $V(\mu u[\overline{\operatorname{sg}}\chi_{T_m}(e,\mathbf x,u)=0])$ is partial recursive. Where a computation exists determinism gives its prescribed value through $V$, and where no computation exists the search diverges. This proves equality of the two classes.
