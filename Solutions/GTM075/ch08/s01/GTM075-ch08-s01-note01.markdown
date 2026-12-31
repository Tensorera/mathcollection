# VIII. Notes 1.

**Label:** VIII. Notes 1.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch08-s01-notes.tex#L3-L13)

Let $q:V^{\otimes p}\to\bigwedge^pV$ be the quotient. A complement would give an equivariant section $s$. For a basis $v_1,\ldots,v_p$ put $w=s(v_1\wedge\cdots\wedge v_p)$. Every basis permutation $\sigma$ then satisfies $\sigma w=\operatorname{sgn}(\sigma)w$. Expand $w$ in the tensor basis. The only terms surviving $q$ are permutations of $v_1\otimes\cdots\otimes v_p$. Their coefficients are $\operatorname{sgn}(\sigma)c$ for a common $c$, by the transformation law. Their total exterior image is consequently $p!c(v_1\wedge\cdots\wedge v_p)=0$ in characteristic $p$, contradicting $qs=I$. This also covers $p=2$.

The displayed vanishing in the source does not follow simply by decomposing the basic tensor into a complement part and a kernel part. The signed permutation sum annihilates the complement, but its value on the kernel part requires a separate argument. The coefficient calculation supplies the contradiction directly.
