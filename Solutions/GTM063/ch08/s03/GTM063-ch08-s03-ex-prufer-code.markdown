# GTM063 · 8.3 · Verification of the Prüfer code bijection

- **Label:** Verification of the Prüfer code bijection
- **Statement:** [Prüfer code check](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch08-s03-enumeration-and-polya-s-theorem.tex#L10)
- **Status:** Solved

Given a word $w_1\ldots w_{n-2}$ on $[n]$, keep a set of active labels, initially all of $[n]$. At step $i$ take the smallest active label $v$ absent from the suffix $w_i\ldots w_{n-2}$, join $v$ to $w_i$, delete $v$ and advance the word by one. When two labels remain, join them. The suffix always consists of active labels because a removed label was absent from the entire remaining word. With $m$ active labels the suffix has length $m-2$, so at least two labels are eligible and $v\ne w_i$.

The result is a tree. In reverse order start with the final edge and add each removed vertex by its single edge to a vertex already present. At any stage of decoding, the degree of each active label in the tree on the remaining active set equals one plus its multiplicity in the current suffix. Indeed each recorded occurrence supplies an edge from a removed leaf, and one more edge is used when the label itself is removed or in the last pair. Thus exactly the labels missing from the suffix are current leaves. The encoding rule chooses precisely the decoder's smallest eligible label and writes its prescribed neighbour.

Conversely, during encoding any vertex is recorded once for every incident edge lost before its own removal or the final pair, leaving exactly one unrecorded incident edge. Its multiplicity therefore equals degree minus one at each stage. The decoder is forced to reproduce every deletion and the final pair, proving uniqueness. For $n=2$ the empty word gives the single edge. Hence the $n^{n-2}$ words give exactly the labelled trees for $n\ge2$.
