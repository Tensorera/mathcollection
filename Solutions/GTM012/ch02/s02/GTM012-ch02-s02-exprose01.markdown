# GTM012 · §2.2 · Remaining improper integrals after (2.8) and (2.9)

- **Statement:** [ch02-s02-integration-of-complex-valued-functions.tex](../../../../ConvertedLatex%28EN%29/GTM012/chapters/ch02-s02-integration-of-complex-valued-functions.tex)
- **Status:** Solved

For $f$ Riemann integrable on every compact interior subinterval, at a missing right endpoint $b$ take $\lim_{y\uparrow b}\int_c^y f$ and at a missing left endpoint $a$ take $\lim_{x\downarrow a}\int_x^c f$. Allow $b=+\infty$ or $a=-\infty$ by the corresponding divergent endpoint limits. Require each limit separately to exist finitely. This also handles unbounded functions near a finite endpoint. A regular endpoint can simply be included.

With two improper ends add the two limits at any interior $c$. Changing $c$ to $d$ adds $\int_c^d f$ to the first segment in spatial order and subtracts it from the other, proving independence. At finitely many interior singularities split there and sum only if all one-sided integrals converge. Symmetric cancellation alone is insufficient, as $1/x$ on $[-1,1]$ illustrates by logarithmic divergence on each side of zero.
