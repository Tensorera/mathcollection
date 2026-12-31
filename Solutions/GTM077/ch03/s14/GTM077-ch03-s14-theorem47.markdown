# §14 Power Residues

**Label:** Theorem 47

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch03-s14-power-residues.tex#L134-L136) · [Theorem 45](../../../../ConvertedLatex%28EN%29/GTM077/chapters/ch03-s13-structure-of-the-group-re-n-of-the-residue-classes-mod-n-relatively-prime-to-n.tex#L129)

Let $a$ be odd and $\alpha\ge1$. Every solution is a unit. The unit group modulo $2^\alpha$ has order $h=2^{\alpha-1}$. For odd $q$, choose $u$ with $qu\equiv1\pmod h$. The map $x\mapsto x^u$ inverts $x\mapsto x^q$ because every unit satisfies $x^h=1$. Hence the unique solution is $a^u$. For $h=1$ the group is trivial and the conclusion is immediate.

For squares with $\alpha\ge3$, Theorem 45 identifies the unit group with $C_2\times C_{2^{\alpha-2}}$. Each cyclic factor has exactly two elements killed by squaring, so the kernel has order four. The image therefore has $2^{\alpha-3}$ elements and each element of the image has exactly four preimages. Every odd square is $1$ modulo $8$, since $(2j+1)^2=1+4j(j+1)$. There are exactly $2^{\alpha-3}$ classes congruent to $1$ modulo $8$, so all of them occur.

Modulo $4$ the odd classes $1,3$ both square to $1$. Modulo $2$ the only odd class squares to itself. This proves every case.
