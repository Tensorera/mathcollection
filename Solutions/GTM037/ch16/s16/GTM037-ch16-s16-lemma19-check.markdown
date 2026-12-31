# Lemma 16.19. — Adjoining a greatest element preserves W

**Label:** Lemma 16.19.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L322)

**Status:** Solved

Assume $Jx$ and $Wx$. Recall $Ux=x\cup\{x\}$. The old members of $Ux$ satisfy the prohibition of two-cycles by $Wx$. A two-cycle $x\in z\in x$ would violate the same prohibition for the member $z$ of $x$. Thus the new member satisfies it as well.

Let $a$ be a nonempty subset of $Ux$. If $x\notin a$, then $a\subseteq x$ and $Wx$ supplies both required extrema. If $x\in a$, then $x$ itself is greatest because every member of $a$ belongs to $x$ or equals $x$. If $a=\{x\}$ it is also least. Otherwise $b=x\cap_x a$ is a genuine nonempty subset of $x$, using $Jx$. Choose a least member $u$ of $b$ by $Wx$. Every member of $a$ is either in $b$ or equals $x$. The former are above or equal to $u$ by choice, and $u\in x$ handles the latter. Hence $u$ is least in $a$. All clauses of $WUx$ hold.
