# Chapter 17 · Local densities on finite-measure sets

**Label:** The above proof shows that if $(X, \mathbf{S}, \mu)$ is an arbitrary measure space

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L610)

**Status:** Solved

For each finite-measure $E$, extension by zero embeds $L_1(E)$ isometrically into $L_1(X)$. Restricting $\varphi$ through this embedding gives a density $g_E$ of norm at most $\|\varphi\|$ by finite-measure duality. For two such sets $E,F$, both densities integrate against every $L_1$ function on $E\cap F$ to give the same value. Uniqueness on this finite-measure intersection gives $g_E=g_F$ almost everywhere there. This proves uniform essential boundedness and the stated almost coherence.

If a measurable bounded $g$ agrees with every $g_E$ almost everywhere on $E$, take $E_n=\{|f|>1/n\}$ for $f\in L_1$. These sets have measure at most $n\|f\|_1$, and $f\chi_{E_n}\to f$ in $L_1$. The local identities then imply $\varphi(f)=\int fg\,d\mu$. For a countable finite-measure cover one can paste along its disjoint refinement, since only countably many exceptional sets occur on each comparison. An arbitrary uncountable cover does not justify the same null-union argument.
