# Theorem 8.45.

**Label:** Theorem 8.45.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L872) · [Lemma 8.42](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch08-chapter-8-sentential-logic.tex#L811)

**Status:** Solved

**As written, the hypotheses are inconsistent.** By the definition of general sentential logic, $fs=1$ requires $g_s$ to have domain ${}^{1}2$. Every displayed argument has domain $2$, so none belongs to ${}^{1}2$. In particular the required graph entry $(\langle1,1\rangle,0)$ is impossible. Thus no such logic exists. As a universal implication the theorem is vacuously true, and the printed proof uses expressions that are not sentences of the stipulated unary language.

Keeping only the unary arity and allowing any unary table would give a false completeness claim. Take $P$ with two distinct atoms and $s$ outside $P$. Every sentence depends on at most one atom by induction, whereas conjunction depends on both.

**Binary reading.** If $fs=2$, write $p\mid q$ for the displayed connective. Its value is $\neg(p\wedge q)$. Thus $p\mid p$ expresses $\neg p$, and $p\mid(q\mid q)$ expresses $\neg(p\wedge\neg q)$, equivalently $p\to q$. When $s\notin 2$ these formulas on atoms 0 and 1 supply the hypotheses of Lemma 8.42 (the text cites “Lemma 8.43”). In general $s$ need only be outside $P$. Apply Theorem 8.41 on the same finite nonempty $P$ with fresh negation and implication symbols. Translate each atom to itself and each compound recursively by the two formulas above applied to the translated operands. Induction gives equal values under every assignment, so every truth function on $P$ is represented even if $s$ is 0 or 1.
