# GTM036 · 10C

- **Statement:** [ch03-ex02-problems.tex · 10C](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch03-ex02-problems.tex)
- **Status:** Solved

Separate continuity gives homeomorphic translations, so every nonempty open set is nonmeagre (otherwise a neighborhood of zero is meagre and countably many integer dilates cover). The same argument uses homeomorphic nonzero dilations. For $x_n\to0$, the continuous maps $y\mapsto y+x_n$ converge pointwise to the identity. By Osgood's theorem (9.5) they are equicontinuous at some point $b$ (the range is pseudometrizable and the domain Baire). Thus for $y_n\to0$, $b+y_n+x_n\to b$ by the pseudometric triangle inequality. Translate back to obtain joint continuity at zero by first countability, hence everywhere by translation.

For $a_n\to0$ apply the same theorem to $y\mapsto a_n y$, pointwise converging to zero. At an equicontinuity point $c$ we get $a_n(c+y_n)\to0$. Subtract $a_nc\to0$ using joint addition and fixed negation. This proves joint continuity at zero, and 5A(3) finishes.
