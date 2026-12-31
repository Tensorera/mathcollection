# Definition 21.33 — Atomic Boolean algebras and the atom predicate

**Label:** Definition 21.33

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch21-complete-theories.tex#L424)

**Status:** Solved

In a Boolean algebra $y\wedge x=y$ means $y\le x$. Thus $\varphi_{\mathrm{At}}(x)$ asserts that $x$ is nonzero and its only lower bounds among elements below it are $0$ and itself. This says exactly that $x$ is an atom. The extra axiom in (iv) consequently says that every nonzero element has an atom below it, which is atomicity. The sentences in (v) require arbitrarily large finite subsets and hence infinitude.

Every model of either original theory admits exactly one expansion satisfying (vii), obtained by interpreting $P$ as its set of atoms. Replacing each atom $P(t)$ in any expanded formula by $\varphi_{\mathrm{At}}(t)$, with bound variables renamed when necessary, eliminates the new symbol. Induction on formulas gives equivalence in every expanded model. This verifies the definitional-expansion claim at line 464. Completeness of the expanded theory implies completeness of the reduct, since original-language sentences keep their truth under the unique expansion.
