# Chapter III, §3, embedded verification of the maximal unramified residue field

**Label:** Chapter III, §3, embedded verification of the maximal unramified residue field

[Source](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s03-the-algebraic-closure-of-q-p.tex#L76) · [Finite unramified extensions](../../../../ConvertedLatex%28EN%29/GTM058/chapters/ch03-s03-the-algebraic-closure-of-q-p.tex#L40)

**Status:** Solved

Put $L=\mathbb Q_p^{\mathrm{unram}}$ and $A=\mathbb Z_p^{\mathrm{unram}}$. The finite unramified fields of degrees $f,g$ lie in the unramified field of degree $\operatorname{lcm}(f,g)$, by their descriptions using roots of unity. Hence their union is directed. Every nonzero element of $L$ lies in one such field, so its valuation is integral. It follows that $\{x\in A:v_p(x)>0\}=pA$, and all elements outside $pA$ are units. This proves the maximal-ideal assertion.

Reduction of the integers of the unramified degree-$f$ field gives $\mathbb F_{p^f}$, embedded in $A/pA$ because the kernel there is exactly the elements of positive valuation. Every class comes from a finite stage. Thus $A/pA$ is the union of all these finite fields, namely $\overline{\mathbb F}_p$.

A residue in $\mathbb F_{p^f}$ lifts uniquely to a root of $X^{p^f}-X$ by the simple-root form of Hensel's lemma. These lifts agree in larger finite stages. For nonzero residues they are roots of unity of order prime to $p$, and uniqueness among such roots follows because a prime-to-$p$ root of unity congruent to one is one, by factoring $X^m-1$ at one.

**Source qualifications.** Zero lifts to zero and cannot lift to a root of unity. At $p=2$ the prime-to-$p$ condition is needed for uniqueness among roots of unity, since $1$ and $-1$ have equal residues. The full Witt ring $W(\overline{\mathbb F}_p)$ corresponds to the $p$-adic completion of $A$. The uncompleted union on line 76 omits digit sequences whose residues generate no single finite field.
