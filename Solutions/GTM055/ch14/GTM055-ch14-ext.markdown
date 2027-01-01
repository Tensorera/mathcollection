# Chapter 14 · T.

**Label:** T.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex04-problems.tex#L236-L242)

**Status:** Solved

Under the Hausdorff hypothesis implicit in the separation hint, the proof is as follows.

(i) Fix a closed nonempty extreme subset $D$ of $C$. Order the closed nonempty extreme subsets contained in $D$ by reverse inclusion. A chain has the finite intersection property, so compactness of $C$ makes its intersection nonempty. That intersection is closed and extreme by S(iii), and is an upper bound in this ordering. Zorn's lemma gives a minimal member under ordinary inclusion.

(ii) Suppose a minimal member $H$ contains distinct $x,y$. The real version of Proposition 14.13 gives a continuous linear functional distinguishing them. Its maximizers on $H$ form a nonempty closed proper extreme subset of $H$ by compactness and S(i). This subset is extreme in $C$ by S(ii), contradicting minimality. Thus $H$ is a singleton. Taking $D=C$ proves existence of an extreme point.

(iii) Let $C'$ be the closed convex hull of the extreme points of $C$. Compactness and Hausdorffness make $C$ closed, so $C'\subset C$. If $x_0\in C\setminus C'$, Proposition 14.15 supplies a continuous real functional $f$ and $c$ with $f\leq c$ on $C'$ and $f(x_0)>c$. The maximizer set of $f$ on $C$ is nonempty, closed and extreme. Parts (i) and (ii) give an extreme point of $C$ in this set, whose value exceeds $c$. This contradicts its membership in $C'$.

The source's reference to Proposition 4.13 should be 14.13. If local convexity is allowed without separation, (ii) and (iii) need an additional hypothesis. For example, the real line with the indiscrete topology is locally convex and compact, yet the whole line is convex and has no extreme points. Its only nonempty closed subset is the whole line.
