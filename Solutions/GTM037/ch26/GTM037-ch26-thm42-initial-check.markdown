# Theorem 26.42 — Initial application of the witness lemma

**Label:** Theorem 26.42 — initial verification of 26.41

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L1281)

**Status:** Solved

After deciding the truth sets of all one-variable formulas at $a_0$, let $\Theta$ consist of those with truth sets in $D'$. The tautology belongs to $\Theta$, and each finite conjunction belongs since its truth set is the corresponding intersection. For $\theta\in\Theta$ the truth set is nonempty by properness, so $A\models\exists v_0\theta$. Elementary equivalence gives $B\models\exists v_0\theta$. There are no free parameters other than $v_0$, so arbitrary initial assignments in $B$ work, the existential truth sets are the entire index set, and the conjunction condition is automatic. The cardinal bounds follow from $N^\lambda=N$ for $\lambda=|A|+|B|+|\mathrm{Fmla}_L|$.

Lemma 26.41 supplies a function $b$ realizing the selected formulas modulo $D_1$. For a formula evaluated with every free position occupied by $a_0$, first rename bound variables and replace every free variable by $v_0$. Its truth set was decided in $D'$. If this set belongs to $D_1$, it already belongs to $D'$ because the opposite decision would contradict properness of $D_1$. Hence the resulting unary formula belongs to $\Theta$ and holds at $b$ modulo $D_1$. Apply the same argument to its negation for reverse agreement.
