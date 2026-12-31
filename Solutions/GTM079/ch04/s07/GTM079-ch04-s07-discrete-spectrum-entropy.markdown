# Corollary 4.25.1

**Label:** Corollary 4.25.1

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s07-examples.tex#L66-L68) · [Representation theorem](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s03-group-rotations.tex#L34-L42)

Theorem 3.6 represents the ergodic discrete-spectrum system by a rotation on a compact abelian group $G$. Entropy is a conjugacy invariant. If $G$ is metrizable, Theorem 4.25 immediately gives zero entropy.

For a possibly nonmetrizable $G$, fix any finite measurable partition $\xi$. Each of its finitely many indicators has a Fourier expansion involving at most countably many characters, by Bessel's inequality. Collect these characters and let $L$ be the countable subgroup they generate. Put $H=\bigcap_{\gamma\in L}\ker\gamma$. The quotient $G/H$ embeds continuously and injectively in the countable product of circles indexed by $L$, hence is compact metrizable. All characters in the collected expansions factor through this quotient.

The $L^2$ range of quotient pullback is closed, being the image of an isometry for Haar probability. It contains every Fourier approximation and therefore each indicator of $\xi$. Thus $\xi$ agrees modulo zero with the pullback of a finite measurable quotient partition. Its rate is bounded by the entropy of the quotient rotation, which vanishes by Theorem 4.25. The choice of finite partition was arbitrary. Taking suprema proves zero entropy for $G$ even without a countable basis, filling the qualification at line 68.
