# Lemma 30.8 — The axioms of the associated structure

**Label:** Lemma 30.8.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L225)

**Status:** Solved

The displayed axioms require typing guards. In particular the unguarded extensionality formula at line 215 is false in a full frame. At a unary relation type the empty relation and any object outside that type both have empty membership sections, although they can be distinct. For instance take a base element outside its own power set.

Read the nonemptiness axiom as $\exists x T^\tau(x)$, use the typing implication $S^\tau(\bar x,y)\to T^\tau(y)\land\bigwedge_iT^{\sigma_i}(x_i)$, and restrict extensionality to $T^\tau(y)\land T^\tau(z)$. Require the witness representing each constant to satisfy $T^\tau$ as well. These corrected sentences hold as follows. Each $G^\tau$ is nonempty by the frame conditions. Membership in a relation of that type implies exactly the listed argument types. Two members of $G^\tau$ having identical membership sections are equal as sets of tuples. Finally $R_i^{\mathfrak A}\in G^\tau$ by (20), and that object witnesses the representation sentence. This proves the intended lemma and identifies why the literal unguarded scheme fails.
