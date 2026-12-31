# Proposition 18.17. — Characterizations of ultrafilters

**Label:** Proposition 18.17.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch18-construction-of-models.tex#L288)

**Status:** Solved

Read the alternative in 18.15(iii) as $J\in F$ or $I\setminus J\in F$. If $F$ is an ultrafilter, $a\cup b\in F$ and $a\notin F$, then intersecting with $I\setminus a$ gives a member of $F$ contained in $b$. This proves (ii).

Assume (ii) and let a strictly larger filter $G$ contain $a\notin F$. Since $a\cup(I\setminus a)=I\in F$, the complement belongs to $F$. Hence $G$ contains the empty intersection of these two sets, proving (iii).

Assume (iii) and take $a\notin F$. The family $G=\{b:\exists x\in F\ (x\cap a\subseteq b)\}$ is upward closed, contains $F$ and $a$, and is intersection-closed because two witnesses can be intersected. It strictly extends $F$, so some $x\in F$ satisfies $x\cap a=\varnothing$. Therefore $I\setminus a\in F$. Properness completes (i).
