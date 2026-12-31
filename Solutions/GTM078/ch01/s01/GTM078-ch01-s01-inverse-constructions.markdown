# I§1 Constructions (A) and (B) are inverses

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s01-definitions-of-lattices.tex#L98-L108)

**Label:** I§1 Constructions (A) and (B) are inverses

**Status:** Solved

Starting from the order, $\inf\{x,y\}=x$ holds exactly when $x\le y$, so (B) followed by (A) recovers the order.

Starting from the operations, (A) gives a partial order by idempotence, commutativity and associativity of meet. Absorption gives $x\wedge y=x$ iff $x\vee y=y$ by substituting the left equality into $y\vee(y\wedge x)$ or the right into $x\wedge(x\vee y)$. Now $x\wedge y$ is below both arguments, and any common lower bound $t$ satisfies $t\wedge(x\wedge y)=(t\wedge x)\wedge y=t$. Using the equivalent join criterion, $x\vee y$ is above both arguments and any common upper bound $u$ satisfies $(x\vee y)\vee u=x\vee(y\vee u)=u$. Thus (B) returns exactly the original operations.
