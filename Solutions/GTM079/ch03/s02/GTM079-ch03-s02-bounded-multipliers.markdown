# Lemma 3.2

**Label:** Lemma 3.2

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch03-s02-discrete-spectrum.tex#L12-L32)

If $h$ is essentially bounded, $\|hf\|_2\le\|h\|_\infty\|f\|_2$ for every $f\in L^2$.

Conversely suppose $hf\in L^2$ for every $f\in L^2$. The multiplication operator $M_h:f\mapsto hf$ is therefore a linear operator defined on all of the Banach space $L^2$. It has closed graph. Indeed if $f_n\to f$ and $hf_n\to g$ in $L^2$, pass to a subsequence along which both convergences hold pointwise almost everywhere. This is possible by successive almost-everywhere subsequence extraction. Since $h$ is finite almost everywhere, $g=hf$ almost everywhere.

The closed graph theorem gives $\|hf\|_2\le C\|f\|_2$ for some finite $C$. If $E=\{|h|>C+\varepsilon\}$ had positive measure, its indicator would satisfy $\|h\chi_E\|_2\ge(C+\varepsilon)\sqrt{m(E)}>C\|\chi_E\|_2$, a contradiction. Taking $\varepsilon=1/n$ for all positive integers shows $|h|\le C$ almost everywhere.
