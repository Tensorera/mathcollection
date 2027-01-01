# §6.5 — Minimal uniquely ergodic models with prescribed entropy

**Label:** §6.5 — Minimal uniquely ergodic models with prescribed entropy

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch06-s05-unique-ergodicity.tex#L130)

Use the Jewett–Krieger model theorem cited in the source as an external structural theorem. It supplies a zero-dimensional compact metrizable strictly ergodic model for an aperiodic ergodic automorphism of a Lebesgue probability space. An ergodic periodic system is already modeled by a finite cyclic permutation with its uniform measure. Strict ergodicity means minimality and unique ergodicity together.

Given $h>0$, choose $k$ with $\log k\ge h$. On $1/k\le t\le1$ consider the probability vector $(t,(1-t)/(k-1),\ldots,(1-t)/(k-1))$. Its Shannon entropy is continuous, equals $\log k$ at the first endpoint and zero at the second. Some $t<1$ gives entropy $h$. The bilateral Bernoulli shift with this law is invertible, mixing and aperiodic on a standard probability space. Its coordinate partition is an independent generator, so its measure entropy is exactly $h$. Apply the model theorem and use invariance of entropy under measure isomorphism to obtain the required minimal uniquely ergodic homeomorphism with that entropy. For $h=0$ the singleton system suffices. The construction proves the claimed consequence of the cited theorem without requiring a new proof of that theorem.
