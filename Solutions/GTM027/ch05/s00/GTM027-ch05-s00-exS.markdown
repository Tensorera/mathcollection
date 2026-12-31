# GTM027 · Chapter 5 · S

- **Statement:** [ch05-ex01-problems.tex, S](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch05-ex01-problems.tex)
- **Status:** Solved

(a) All ring equations are closed finite-coordinate conditions, so $S'$ is compact Hausdorff. Clopen cylinders avoiding zero form a compact open base on $S$. With a unit, every nonzero homomorphism takes one to one, so $S$ itself is clopen in $S'$.

(b) The singleton case requires a nonvanishing member since the zero subring satisfies the pair condition vacuously. Otherwise for each $x$ some member takes value one there. For compact open $K$ and $x\in K$, start with such a member. Its compact support outside $K$ is compact since $K$ is open. At each point of this remainder choose a member zero there and one at $x$. Their open zero sets cover the remainder. Multiply the starting member by finitely many corresponding factors to remove the remainder while retaining $x$. These resulting supports cover $K$, so finitely many suffice and their Boolean join ($u+v+uv$ for two) gives its characteristic function. Empty support gives zero. Thus all characteristic functions required belong. In the unital compact case constants and complementing a distinguishing function realize all pairs.

(c) Evaluation preserves operations pointwise, with compact support by the clopen condition $s(r)=1$ in $S'$. It is injective by 2.K(h). Two distinct nonzero homomorphisms give a distinguishing pattern, say $(1,0)$ after swapping. An element with second value one then gives $(0,1)$ after adding the first element if needed. Addition gives the remaining patterns. Nonvanishing holds even at a sole point, so (b) proves surjectivity.

(d) If there were no common zero, ideal supports would cover each compact support by finitely many members. Their join belongs to the ideal and multiplication by it fixes the given function. This contradicts properness. Thus the ideal is contained in an evaluation kernel, hence equals it by maximality and nonzero evaluation.

(e) By (d) and 2.K(f) every nonzero homomorphism equals an evaluation, since the kernel determines it. Compact open sets separate points and give a base, so evaluation is injective and inverse continuous by testing their indicators. Continuity follows coordinatewise. In the subsequent variation with unrestricted supports, evaluation can only mean a homeomorphism onto its image in general, since a noncompact space cannot be homeomorphic onto a compact one.
