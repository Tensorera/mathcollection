# Infinitary satisfaction and the natural numbers

**Label:** The Languages L_{ω₁ω} — satisfaction rules and characterization of natural numbers

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch31-infinitary-extensions.tex#L7)

**Status:** Solved

Keep the ordinary atomic, negation and individual quantifier clauses. For a countable family of formulas put

$$A\models\bigwedge_{i<\omega}\theta_i[x]\iff(\forall i<\omega)\ A\models\theta_i[x],$$

$$A\models\bigvee_{i<\omega}\theta_i[x]\iff(\exists i<\omega)\ A\models\theta_i[x].$$

These clauses define satisfaction by recursion on the well-founded formation tree.

In a model of Robinson arithmetic and $\forall x\bigvee_{n<\omega}x=\bar n$, the map $g(n)=s^n0$ is onto by the added sentence. It is injective because cancelling equal successors in $s^m0=s^n0$ with $m<n$ would put zero in the range of successor. The addition and multiplication recursions give $g(m+n)=g(m)+g(n)$ and $g(mn)=g(m)g(n)$ by induction on $n$. The map also preserves zero and successor, hence is an isomorphism. Standard arithmetic satisfies every axiom, proving categoricity.
