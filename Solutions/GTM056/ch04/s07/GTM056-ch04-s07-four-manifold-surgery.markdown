# Notes, Fundamental group after surgery on a circle

**Label:** Notes, Fundamental group after surgery on a circle

[Source](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch05-s12-sketch-of-the-proof-that-any-finitely-presented-group-can-be-the-fundamental.tex#L8) · [Exercise 4.1](../../../../ConvertedLatex%28EN%29/GTM056/chapters/ch05-s04-second-application-of-theorem-2-1.tex#L66)

**Status:** Solved

Let $N\cong S^1\times D^3$ be the tubular neighborhood, $M'=M\setminus\operatorname{int}N$, and $B=\partial N\cong S^1\times S^2$. Use collars of $B$ to replace each decomposition by an open cover whose pieces and overlap retract onto the indicated submanifolds. The complement $M'$ is path connected because paths through $N$ can be rerouted along its connected boundary, using the first entry and last exit.

The inclusion $B\to N$ induces an isomorphism on fundamental groups, since both project onto $S^1$ with simply connected second factor. Applying van Kampen to $M=M'\cup N$ therefore gives $\pi(M')\cong\pi(M)$. The image of a generator of $\pi(B)$ corresponds to the class of the core circle $C$, up to base-point conjugation and inversion.

In $M_1=M'\cup_B(D^2\times S^2)$ the new piece is simply connected. Van Kampen now gives $\pi(M_1)\cong\pi(M')/\langle\!\langle\operatorname{im}\pi(B)\rangle\!\rangle\cong\pi(M)/\langle\!\langle[C]\rangle\!\rangle$. The choice of base-point path does not change a normal closure. This explains precisely why the surgery adds the relation represented by $C$.
