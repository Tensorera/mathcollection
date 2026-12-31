# 32.

[Problem List, Section 18](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s18-problem-list-section-18.tex#L15) · [Theorem 10.4](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch10-forcing.tex#L81) · [Theorem 10.6](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch10-forcing.tex#L159)

**Status:** Solved

Fix a name $u$ for a subset of $\omega$. Below any starting condition construct in $M$ a descending sequence deciding successively $\check n\in u$. At stage $n$, if a stronger condition forces membership choose one, and otherwise the present condition forces negation by Theorem 10.4. A well-order of $P$ in $M$ makes the choices uniform. Record the positive decisions as a ground set $a\subseteq\omega$. A lower bound $q$ exists by Exercise 30's hypothesis, allowing repetitions by extracting strict drops or using an eventual constant. All decisions persist below $q$.

By Theorem 10.6 every generic extension through $q$ interprets the membership bits as those of $a$. The set of conditions deciding all bits in this way is definable in $M$ and dense by the construction. Thus $G$ meets it. If $u$ is a subset of $\omega$ in the extension, it equals that ground $a$.

More generally no new countable sequences of elements of a fixed ground set $X$ are added. Below a condition forcing $f:\check\omega\to\check X$, each coordinate has a dense set of extensions forcing a particular ground value. Otherwise a generic through a condition with no such extension would contradict the truth lemma and totality. Repeat the recursion with these decisions. The sequence of chosen values is in $M$, and a lower bound forces agreement on every coordinate. The conditions doing this are dense below the original condition. The same proof for a regular cardinal $\kappa$ and closure under descending sequences of length less than $\kappa$ decides sequences of each length $\lambda<\kappa$, taking bounds at limit steps and at the end.
