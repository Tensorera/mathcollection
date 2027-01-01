# Definition 16.36. — Total addition

**Label:** Definition 16.36.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L488)

**Status:** Solved

The constant $1=U0$ is uniquely defined. For fixed $x,y$, if $\sigma(x,y,z)$ holds for some $z$, that $z$ is unique by 16.33. In this case both default clauses are false. If no such $z$ exists, exactly one of $\Omega x$ and $\neg\Omega x$ holds. The first gives the unique default $\{1\}$ and the second gives the unique default $x$. This verifies existence and uniqueness of the output for every input pair, so the formula defines a total binary operation.

For clarity the bound variable in each test $\neg\exists v_2\,\sigma(v_0,v_1,v_2)$ may be renamed to $v_3$. This keeps its scope separate from the free output variable in the surrounding clause. The displayed letter ‘v’ between the clauses denotes disjunction.
