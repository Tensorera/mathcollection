# Definition 23.1. — Direct products as generalized products

**Label:** Definition 23.1.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch23-chapter-23-generalized-products.tex#L7)

**Status:** Solved

For a factor formula $\psi$, write $K_\psi(f)$ for the set of indices where $\psi$ holds on the coordinate assignment. The Boolean index formula $v_0=1$ applied to this set says exactly that $\psi$ holds at every coordinate. Taking $\psi=R(v_0,\ldots,v_{n-1})$ therefore gives the direct-product relation. Taking $\psi=O(v_0,\ldots,v_{n-1})=v_n$ gives the graph of the coordinatewise operation, including the graph of a constant when $n=0$.

The arity convention in the definition needs an index correction for these examples. The number of argument places should be the least $r$ for which every free variable belongs to $\{v_i:i<r\}$, with $r=0$ for sentences. The printed bound through $v_n$ with arity $n$ leaves its last variable outside the displayed tuple. Under the corrected convention, any two assignments extending the specified tuple agree on every free variable of the factor formulas, so they give identical truth sets. This proves well-definedness and the direct-product identifications.

If the printed arity is retained literally, the extension clause existentially quantifies the missing coordinate vector. The intended direct-product relations can still be encoded by adjoining a harmless conjunct $v_n=v_n$ using one further variable to a relation formula with $n$ arguments, and similarly for operation graphs. The extra existentially chosen vector then has no effect.
