# GTM036 · 17G

- **Statement:** [ch05-ex02-problems.tex · 17G](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex02-problems.tex)
- **Status:** Solved

The preliminary bases and mapping test follow from 16C(c,d) since the nested union spans.

(a) Closed subspaces of complete spaces are complete. Conversely test 17.7 with $\phi$ continuous on equicontinuous parts of the dual for weak-star convergence. If it does not kill any stage annihilator, choose $f_n$ annihilating $E_n$ with $\phi(f_n)=1$. This sequence tends pointwise to zero and is equicontinuous since $\sup_n\vert f_n\vert$ restricts to a finite maximum on each stage, hence is a continuous seminorm by 16C. Include zero to contradict the assumed continuity.

Thus $\phi$ factors through restriction onto the dual of $H=\overline{E_n}$ for some $n$, by continuous Hahn–Banach. Every equicontinuous family there is dominated by the restriction of a continuous seminorm on $E$ by the relative neighborhood criterion. Hahn–Banach lifts it into the weak-star compact polar of that seminorm ball. Restriction on this compact set is a quotient onto its Hausdorff image, hence the factored functional is continuous there. By 17.7 and completeness of $H$ it is evaluation, proving completeness of $E$.

(b) Extend each continuous seminorm on a stage successively by 13E(d) and take the consistent union, continuous by 16C. This proves equality of induced topologies. For a point outside a stage, take its first later stage and separate from the earlier closed subspace by a continuous seminorm vanishing on that subspace and positive there by quotient separation. Extend as above, proving closedness. Hausdorff stages thus separate all nonzero points. Finally if a bounded set escapes every stage choose points from it with strictly increasing first stage indices above one. Extend a starting zero seminorm successively, at each selected stage adding a multiple of a seminorm vanishing on the preceding closed stage and positive at the selected point so that values exceed the selection number. The union seminorm contradicts boundedness. This treats both identical printings of (iii).
