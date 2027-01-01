# Theorem 5.15 (verification following the proof)

**Label:** Theorem 5.15 (verification following the proof)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch05-recursion-theory.tex#L359) · [Auxiliary definition](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch05-recursion-theory.tex#L311) · [Original definition in Lemma 3.5](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch03-recursive-functions-turing-computability.tex#L50)

**Status:** Solved

In Case 3 at line 321 the factor $5^n$ must be read as $5^m$ to agree with the original composition code and determine the number of inner functions. Without this correction the case description can have different values of $m$ for the same code. In Case 5 take the exceptional argument zero by the base convention for zero prime exponents, so the positive-argument step decomposition is used only for positive arguments. The proof below uses these conventions.

Put $H(x,y)=\varphi_e^2(x,y)$ for the fixed point supplied by Theorem 5.15. Its defining property is $H(x,y)\simeq h'(x,y,e)$. Prove simultaneously for every $y$ that $H(x,y)$ is defined and equals $h(x,y)$, by strong induction on $x$.

In Cases 1, 2 and 6 the right side returns the stipulated elementary value without a recursive call. In Case 3 the codes $q,r_0,\ldots,r_{m-1}$ are all smaller than $x$, since they occur as prime exponents in a positive code with the displayed additional factors. The induction hypothesis evaluates each $H(r_i,y)$ correctly and then evaluates $H(q,\prod_{i<m}p_i^{H(r_i,y)})$ correctly. This is exactly the composition clause of $h$.

In Case 4 nonpowers of two return zero and $H(x,1)=a$. Induct on $t$ for the arguments $2^t$. The step first uses the preceding value $H(x,2^t)$, then calls $H(q,2^t3^{H(x,2^t)})$ with $q<x$. The inner induction and the outer induction establish the desired value.

In Case 5 write a positive argument uniquely as $up_m^t$ with $p_m\nmid u$. At $t=0$ the call is $H(q,u)$ with $q<x$. For the step the preceding value $v=H(x,up_m^t)$ is available by induction on $t$, and $H(r,up_m^tp_{m+1}^{v})$ is correct by $r<x$. The exceptional zero argument uses $H(q,0)$ directly. This completes the strong induction.

Thus $H$ is total and agrees with $h$ everywhere, so Corollary 5.6 makes $h$ recursive. The analogous fixed point for Exercise 3.52 is justified by induction on its first argument and then on its second. The zero row is successor, the next row at zero calls the preceding row at one, and the successor step first calls the same row at the preceding argument and then the preceding row at that value.
