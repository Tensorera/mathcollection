# GTM036 · 20F

- **Statement:** [ch05-ex05-problems.tex · 20F](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex05-problems.tex)
- **Status:** Solved

(a) Weakly closed bounded sets are closed and bounded, hence compact and weakly compact. Apply 20.1 and barrelled evaluability to get reflexivity. The strong dual is reflexive by 20.7, hence barrelled. Any strongly bounded set there lies in a weak-star compact polar by barrelledness of the original space. On this polar uniform convergence on bounded sets follows from pointwise convergence by finite nets on compact bounded closures as in 18E. Thus strongly closed bounded sets are compact.

(b) Compactness of the norm unit ball forces finite dimension by Riesz's lemma.

(c) The identity from a compact bounded closure to its weak version is a continuous bijection onto a Hausdorff space, hence a homeomorphism.

(d) Products and sums are barrelled by 18.11. In products use the compact product of bounded projection closures. In sums each bounded set has support in finitely many stages. Otherwise select vectors with successive fresh coordinates and choose a continuous seminorm on each selected coordinate exceeding the selection index at that entry by separation and scaling. The sum of these seminorms is continuous on the sum by 16C, contradicting boundedness. Thus finite products suffice.

For failure use the Montel space of 22I surjecting openly onto $\ell^1$, which fails (b). In the Montel strong dual the kernel annihilator is closed and identifies algebraically with $\ell^\infty$. Its induced topology is uniform convergence on images of bounded sets, all relatively norm compact. The norm unit ball is a barrel there by point evaluations and surjectivity, but cannot be a neighborhood. The coordinate evaluations on $\ell^1$ tend uniformly to zero on compact sets by finite nets, yet have norm one. Thus the subspace is not barrelled.

(e) Apply 19A for barrelledness and 17G for Hausdorffness and containment of each bounded set in a stage with its own relative topology. Closed bounded sets are therefore compact in that stage and in the limit.
