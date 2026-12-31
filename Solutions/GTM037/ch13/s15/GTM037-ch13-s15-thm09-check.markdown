# Theorems 13.9 and 13.10 — Integer addition decision procedures

**Label:** Theorem 13.9. and Theorem 13.10.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch13-s15-the-theory-of-z-z.tex#L164) · [Reduct theorem](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch13-s15-the-theory-of-z-z.tex#L178)

**Status:** Solved

For a sentence of the expanded integer language apply Lemma 13.8. The free-variable inclusion guarantees that its output is a Boolean combination of closed basic formulas. Evaluate every closed term recursively using integer addition and subtraction. Equality and order are decidable on the resulting integers, and $a\equiv b\pmod m$ is decided by checking whether the remainder of $a-b$ modulo $m$ is zero. Evaluating the Boolean expression now decides the sentence in the expanded structure.

The language of $(\mathbb Z,+)$ is an effective sublanguage. Check membership in that sentence set and run the expanded decision algorithm on the same formula. Adding the interpretations of the unused symbols does not change its truth. This supplies the proof omitted after Theorem 13.10.
