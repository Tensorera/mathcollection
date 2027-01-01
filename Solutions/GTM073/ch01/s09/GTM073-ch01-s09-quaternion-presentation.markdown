# Quaternion group presentation

**Label:** Quaternion group presentation

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ss09-free-groups-free-products-and-generators-and-relations.tex#L86) · [Quaternion matrices](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch01-s01-ex02-exercises.tex#L17)

In the presented group the relations give $a^4=e$, $b^2=a^2$ and $bab^{-1}=a^{-1}$. The second implies $b^4=e$, so negative powers may be replaced by nonnegative powers. The third gives $ba^k=a^{-k}b$ for every integer $k$. Move all occurrences of $b$ to the right, replace pairs $b^2$ by $a^2$ and reduce the remaining exponent of $a$ modulo four. Thus every element has the form $a^ib^j$ with $0\le i<4$ and $j\in\{0,1\}$. There are at most eight elements.

The quaternion matrices $A,B$ in Exercise 2.3 satisfy $A^4=I$, $A^2=B^2=-I$ and $BAB^{-1}=A^{-1}$. They generate the eight distinct matrices $\pm I,\pm A,\pm B,\pm AB$. By the presentation property there is a surjective homomorphism sending $a,b$ to $A,B$. The upper bound of eight elements on the domain forces this map to be bijective. Hence the presentation defines $Q_8$.
