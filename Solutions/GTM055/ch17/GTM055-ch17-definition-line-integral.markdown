# Chapter 17 · Definition.

**Label:** Definition.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex06-problems.tex#L991-L1003)

**Status:** Solved

A rectifiable arc $\alpha:[a,b]\to\mathbb C$ is continuous and has bounded variation equal to its length. Hence $\Phi\circ\alpha$ is continuous and Proposition 17.18 gives the defining integral. On a continuously differentiable segment, $\alpha(t_i)-\alpha(t_{i-1})=\int_{t_{i-1}}^{t_i}\alpha'(t)\,dt$. The difference between the tagged sum and $\int_a^b\Phi(\alpha(t))\alpha'(t)\,dt$ has norm at most the modulus of continuity of $\Phi\circ\alpha$ at the mesh times $\int_a^b|\alpha'|\,dt$. It tends to zero. Additivity covers piecewise continuously differentiable arcs, recovering the ordinary line integral.

An increasing homeomorphic reparametrization transports partitions and tags and preserves all increments. Uniform continuity of the parameter change and its inverse transfers the mesh limit. Reversing the parameter negates the sum, and subdivision preserves the integral by Proposition 17.17. Thus summation respects the usual orientation, cancellation and subdivision relations for formal arcs. For the specified finite sum $\alpha_1+\cdots+\alpha_n$ the upper limit at line 1000 should be $n$ in place of $\infty$. Finite summation is unambiguous and requires no series convergence hypothesis.
