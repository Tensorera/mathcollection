# Chapter 16 · Example G.

**Label:** Example G.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex05-problems.tex#L495)

**Status:** Solved

Put $A=\lambda I-T$. Linearity and preservation of identities give $A^*=\lambda I-T^*$. If $A$ is invertible, Corollary 16.10 gives invertibility of $A^*$.

For the converse suppose $A^*$ is invertible and let $C=\|(A^*)^{-1}\|$. Every $f\in E^*$ can be written $f=A^*g$ with $\|g\|\leq C\|f\|$. Consequently $|f(x)|=|g(Ax)|\leq C\|f\|\|Ax\|$. Taking the supremum over the dual unit ball yields $\|x\|\leq C\|Ax\|$. Thus $A$ is injective and has closed range, since a convergent sequence $Ax_n$ makes $x_n$ Cauchy and $E$ is complete. If the range were proper, Hahn–Banach would supply a nonzero functional annihilating it, contradicting injectivity of $A^*$. Therefore $A$ is onto with bounded inverse. The two spectra coincide.

The cited adjoint identities directly establish the forward implication. The reverse implication requires the additional range and boundedness argument above.
