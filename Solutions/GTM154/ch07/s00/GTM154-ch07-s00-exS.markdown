# GTM154 · Chapter 7 · S.

- **Statement:** [ch04-s07-ex01-problems.tex · S.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch04-s07-ex01-problems.tex)
- **Status:** Solved

(i) Inclusion orders filters as subsets of the power set. Every filter contains $X$ by upward closure, and $\{X\}$ is a filter for nonempty $X$. It is the only one for a singleton. With two distinct points no greatest filter exists since it would have to contain both singletons from the respective point filters, forcing empty intersection.

(ii) A nonempty intersection of filters contains $X$, omits the empty set and inherits finite intersections and upward closure. Intersect all filters containing the generators when any exist for the unique least one. The supersets of $\{x\}$ form exactly its generated filter, maximal since any added set misses $x$.

(iii) A base consists of nonempty sets, is nonempty and refines any two members by one inside their intersection. Thus its supersets exclude the empty set and are closed under intersections and enlargement, giving the least containing filter. Conversely if the supersets form a filter then the collection is nonempty without empty members and every intersection of two members contains a member. A filter itself satisfies these base conditions.

(iv) Nonempty finite intersections must be nonempty in a filter. Conversely under this condition such intersections form a base since intersecting two gives another. Every containing filter includes these intersections and their supersets, establishing generation.

(v) Images are nonempty and a common refinement maps inside the intersection of the two images, proving the base test, including for filters.
