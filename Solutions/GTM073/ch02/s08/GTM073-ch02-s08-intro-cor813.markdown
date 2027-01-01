# Corollary 8.13.

**Label:** Corollary 8.13.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s07-ss08-cardinal-numbers.tex#L179-L181)

The proof at line 181 omits the empty finite subset, which has no enumeration of positive length. Include the unique empty tuple by setting $A^0=\{()\}$.

Well order $A$ using the well-ordering theorem. Send every finite subset to its increasing enumeration, with the empty subset sent to $()$. This is injective because a tuple determines its range. Theorem 8.12 and Theorem 8.11 give $|\bigcup_{n\ge1}A^n|=\aleph_0|A|=|A|$ for infinite $A$. Adjoining the empty tuple leaves this cardinal unchanged by Lemma 8.9. Hence $|F(A)|\le|A|$. The singleton map is an injection in the other direction, so Theorem 8.6 gives equality.
