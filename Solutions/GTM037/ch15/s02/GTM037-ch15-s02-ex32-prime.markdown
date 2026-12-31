# Exercise 15.32'.

**Label:** 15.32'.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch15-s02-ex01-exercises.tex#L109)

**Status:** Solved

Let $F$ be the set of codes of sentences true in every finite model of $\Gamma$. Its complement among sentence codes consists exactly of the sentences falsified in some finite model of $\Gamma$. This latter set is recursively enumerable because a finite axiom set permits an effective simultaneous search over finite domains and interpretations of the finite vocabulary used by the axioms and the queried sentence. Testing a finite candidate structure terminates.

Nonsentence codes are recursive, so $\omega\setminus F$ is recursively enumerable. If $F$ were recursively enumerable as well, simultaneous enumeration of $F$ and its complement would decide membership in $F$. But $F$ contains all logical validities and avoids every sentence falsified in a finite model of $\Gamma$. It would therefore be a recursive separator of the effectively inseparable pair in Definition 15.7, impossible. Thus $F$ is not recursively enumerable.
