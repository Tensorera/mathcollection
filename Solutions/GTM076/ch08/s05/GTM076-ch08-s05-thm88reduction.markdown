# Theorem 8.8, reduction to a normal variety

[Source](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch08-s05-nakai-s-criterion-on-ample-sheaves.tex#L48) · [Exercises 7.1 and 7.2](../../../../ConvertedLatex%28EN%29/GTM076/chapters/ch07-s10-ex01-exercises.tex#L5)

**Label:** Theorem 8.8, reduction to a normal variety

**Status:** Solved

The positivity hypothesis restricts to every closed subscheme. In the induction step, if the reduced scheme has several components, their restricted line bundles are ample by induction. For a coherent sheaf, successively multiplying by the component ideals gives a filtration whose quotients are annihilated by individual component ideals. Repeating the list sufficiently often annihilates the sheaf because the product of these ideals is contained in the nilradical. Each quotient has Serre vanishing for sufficiently high twists, and the long exact sequences give vanishing for the original sheaf. The cohomological criterion now proves ampleness. The same argument for the filtration by powers of the nilradical gives ampleness from ampleness on the reduction. The converse is restriction of a projective embedding of a positive power.

For an integral variety take the finite surjective normalization $u:\widetilde V\to V$. For an integral closed subvariety $Z\subseteq\widetilde V$ of dimension $s$, its image $Z'$ has dimension $s$ and the projection formula gives $((u^*L)|_Z)^s=[k(Z):k(Z')](L|_{Z'})^s>0$. For general closed subschemes of that dimension the top intersection is the sum of the corresponding integral-component terms with positive generic lengths. This follows from additivity in coherent sheaves, since lower-dimensional contributions vanish in the top difference of the Snapper polynomial. Thus the normalization satisfies the same hypothesis. Once the normal case gives ampleness upstairs, finite-surjective descent of ampleness gives it downstairs.
