# Theorem 10.71 — Well-formedness after replacement

**Label:** Theorem 10.71

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch10-syntactics-of-first-order-languages.tex#L1273)

**Status:** Solved

In the prefix grammar an occurrence of a formula inside a formula begins at a formula node. Indeed terms contain neither relation symbols nor logical formula constructors, and a quantifier declaration is a variable. At any formula-starting symbol the length of the constituent is unique by the no-proper-prefix property of 10.17. Thus the selected occurrence is precisely an entire subtree.

Replace that subtree by the tree of the replacement formula. More explicitly, if the selected occurrence is the root the result is the replacement formula itself. Otherwise it lies in one immediate formula child. Induction in that child gives a formula, and restoring the unchanged outer negation, binary connective with its other child, or quantifier with its declaration gives a formula again. This establishes the implicit assertion. Any simultaneous replacements of disjoint selected occurrences follow by the same induction.
