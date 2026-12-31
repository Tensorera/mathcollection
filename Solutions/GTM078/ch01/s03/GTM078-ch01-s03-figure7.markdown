# I§3 Theorem 3.6, Figure 7 remaining verifications

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch01-s03-distributive-and-modular-lattices.tex#L108-L138)

**Label:** I§3 Theorem 3.6, Figure 7 remaining verifications

**Status:** Solved

For any permutation $x,y,z$ of $a,b,c$, write $x_1=d\vee(x\wedge e)$. Every pairwise meet lies below every pairwise join because the pairs share an index. Hence $d\le e$ and modularity gives $x_1=(x\vee d)\wedge e$. In particular $d\le x_1\le e$. Also $a\wedge e=a\wedge(b\vee c)$, whereas modularity with $(a\wedge b)\vee(a\wedge c)\le a$ gives $a\wedge d=(a\wedge b)\vee(a\wedge c)$. The strict inequality in the hypothesis gives $d<e$.

Since $d\le y_1$, modularity yields $x_1\wedge y_1=d\vee(x\wedge e\wedge y_1)$. Now $y_1\le y\vee d=y\vee(x\wedge z)$. Thus $x\wedge e\wedge y_1\le x\wedge[y\vee(x\wedge z)]=(x\wedge y)\vee(x\wedge z)\le d$, using modularity with $x\wedge z\le x$. This proves all three meets equal $d$.

The meet calculation used only modularity and the symmetric definitions, without the strict inequality. In the dual lattice modularity holds by reversing the comparable pair in the modular identity. The dual definitions exchange $d,e$ and replace $x_1$ by $e\wedge(x\vee d)=x_1$. Applying the calculation there gives all three joins equal to $e$ here. No two middle elements coincide since their meet and join differ. None equals $d$ or $e$, since that would force both others to equal the opposite endpoint. The five elements therefore form the required diamond sublattice.
