# GTM027 · Chapter 2 · L

- **Statement:** [ch02-ex01-problems.tex, L](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch02-ex01-problems.tex)
- **Status:** Solved

Use nonempty filter families as required by (f)(ii). If the two closure axioms alone allow the empty family, it gives an empty index set there and on empty $X$ even the dichotomy in (e) fails.

(a,c) The neighborhood family is itself a filter by open witnesses and is contained in every convergent filter at that point. Hence it is their intersection. Membership in all such filters at each point of $U$ therefore means exactly that $U$ is a neighborhood of every member, equivalent to openness.

(b) A filter containing the punctured set and all neighborhoods forces their intersections nonempty. Conversely if they always meet, take all supersets of such intersections. These form a filter since two neighborhoods intersect in a neighborhood.

(d) Inclusion preserves all required neighborhoods.

(e) If $A$ meets every filter member then supersets of the intersections with $A$ form an extending filter containing $A$, so maximality gives membership. Otherwise the complement contains a filter member and belongs. If neither summand belongs, both complements belong and their intersection contradicts membership of the union.

(f)(i) The whole space is eventual and the empty set never is. Supersets preserve eventuality and a common later index handles intersections.

(ii) Choose a point in the intersection to give a common successor paired with that intersection. Every member is eventual by shrinking. Conversely eventual membership beyond $(x,F)$ forces every $y\in F$ to belong by testing $(y,F)$, so upward closure applies.
