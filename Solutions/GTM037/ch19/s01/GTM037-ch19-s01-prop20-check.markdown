# Proposition 19.20. — Substructures closed under Skolem functions

**Label:** Proposition 19.20.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch19-elementary-equivalence.tex#L309)

**Status:** Solved

Elementarity implies the substructure relation by 19.15. Conversely assume $\mathfrak A\subseteq\mathfrak B$. Suppose $\mathfrak B\models\exists v_i\varphi[\vec a]$ for parameters in $A$. The formula uses finitely many symbols, so it occurs at some finite stage of the iterated Skolem expansion. At the next stage a Skolem function for this existential formula is introduced. Its axiom in $\mathfrak B$ makes its value on the free parameters a witness. Since $\mathfrak A$ is closed under every expanded operation, this value belongs to $A$. Apply 19.16 to obtain elementarity in the expanded language.

For the alternative proof of 19.17, expand the original structure to satisfy the Skolem axioms and generate a substructure from a set of size $\mathfrak m$ containing $C$. At each finite expansion stage there are at most $|\mathrm{Fmla}_{\mathcal L}|$ new symbols, so 19.12 gives size exactly $\mathfrak m$. The proposition gives elementarity, which persists on taking reducts. The direct proof of 19.17 chooses witnesses successively. This proof performs those choices through fixed witness functions and obtains the same closure through term generation.
