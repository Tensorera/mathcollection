# II§10 Example (2), universal mapping property of the free monoid

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s11-remarks.tex#L24) · [Universal mapping property](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch02-s10-terms-term-algebras-and-free-algebras.tex#L154-L170)

**Label:** II§10 Example (2), universal mapping property of the free monoid

**Status:** Solved

Identify $X$ with the one-letter words in $X^*$. Concatenation is associative and its identity is the empty word $\varepsilon$. The letters generate the monoid since every word is their finite concatenation.

For any monoid $M$ and map $u:X\to M$, define $\widehat u(\varepsilon)=1_M$ and $\widehat u(x_1\cdots x_n)=u(x_1)\cdots u(x_n)$. The unique list of letters in a word makes the definition unambiguous, and associativity gives $\widehat u(vw)=\widehat u(v)\widehat u(w)$. This is a monoid homomorphism extending $u$. Every such homomorphism must send the empty word to $1_M$ and each word to this product, so it is unique. This includes $X=\varnothing$, when $X^*$ is the singleton monoid. The required free-monoid characterization follows.
