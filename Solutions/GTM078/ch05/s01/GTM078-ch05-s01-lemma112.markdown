# V§1 Lemma 1.12 (Exercise)

[Source](../../../../ConvertedLatex%28EN%29/GTM078/chapters/ch05-s01-first-order-languages-first-order-structures-and-satisfaction.tex#L323-L349)

**Label:** V§1 Lemma 1.12 (Exercise)

**Status:** Solved

Fix a structure and an assignment of all free variables. Write $p,q,r\in\{0,1\}$ for the truth values of the formulas under consideration. Conjunction is minimum, disjunction maximum, and negation sends $p$ to $1-p$.

Both minimum and maximum of $p,p$ are $p$, giving the two idempotent laws. Their values do not depend on the ordering of the two arguments, giving commutativity. Either parenthesization on three arguments selects the least, respectively greatest, of the three, giving associativity.

For distributivity assume $q\le r$, interchanging them if needed. Then $\min(p,\max(q,r))=\min(p,r)=\max(\min(p,q),\min(p,r))$. Similarly $\max(p,\min(q,r))=\max(p,q)=\min(\max(p,q),\max(p,r))$. Since $p\mapsto1-p$ reverses order, it interchanges minimum and maximum, proving both De Morgan laws.

The two implications $p\to q$ and $q\to p$ are simultaneously true exactly when $p=q$, which is the biconditional. The implication $p\to q$ is false exactly for $p=1,q=0$, precisely the false case of $\neg p\vee q$. Finally $1-(1-p)=p$. Every listed pair thus agrees in truth value for every structure and assignment, proving logical equivalence.
