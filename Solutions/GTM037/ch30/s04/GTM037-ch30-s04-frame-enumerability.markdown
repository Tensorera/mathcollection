# Theorem 30.9 — Enumerating frame validities

**Label:** Theorem 30.9. — recursive enumerability

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L253)

**Status:** Solved

In an effective type language one can enumerate the finite type expressions, decide formation of terms and formulas, and choose fresh variables effectively. The typed translation $\varphi\mapsto\varphi^*$ is consequently recursive. The nonemptiness, typing, extensionality and typed constant-representation schemes are effectively enumerable by listing types and constants.

Enumerate finite first-order derivations from the enumerated axioms, dovetailing over all input type sentences and all finite stages of the axiom enumeration. Output $\varphi$ when a derivation of $\varphi^*$ appears. Soundness and the corrected reduction ensure that only frame validities are output. Conversely a frame validity has a translated first-order consequence, hence a finite proof by completeness. All axioms used eventually appear, so the enumeration outputs it.
