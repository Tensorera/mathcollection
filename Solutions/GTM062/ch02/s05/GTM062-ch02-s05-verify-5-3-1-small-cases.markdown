# 5.3.1. Theorem (Hölder). Equation (12) for k = 2, 3

**Label:** 5.3.1. Theorem (Hölder). Equation (12) for k = 2, 3

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s05-ss03-complete-groups.tex#L46) · [Class count](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s05-ss03-complete-groups.tex#L23)

**Status:** Solved

**Source defects.** The admissible range of $k$ on line 16 must be $1\le k\le\lfloor n/2\rfloor$, since single transpositions and fixed-point-free involutions are included. In the first expression on line 23 the multiplier should be $1/k!$ rather than $1/k$. Each product of $k$ disjoint transpositions has exactly $k!$ orderings, by uniqueness of disjoint cycle decomposition. The second expression on that line already has the correct denominator.

Thus $|B_k|=n!/(2^k k!(n-2k)!)$, and equality with $|B_1|$ gives (12). For $k=2$ it becomes $(n-2)(n-3)=4$. For admissible $n\ge4$ the left side is two at $n=4$ and at least six for $n\ge5$, so equality is impossible.

For $k=3$ the required product is $(n-2)(n-3)(n-4)(n-5)=24$. At $n=6$ it is $4!=24$, and for $n\ge7$ it is at least $5\cdot4\cdot3\cdot2=120$. Thus the unique admissible coincidence with $k=3$ occurs at $n=6$. Together with the factorial inequality for larger $k$, this establishes the class-size distinction required in the proof for $n\ne6$.
