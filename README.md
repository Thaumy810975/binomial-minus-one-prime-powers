# Prime-power cases of OEIS A383505

[中文证明](中文证明.md) · [English proof (PDF)](proof.pdf) · [LaTeX source](proof.tex) · [Python verifier](verify.py)

## Problem statement

For a positive integer $n$, let $a(n)$ be the least nonnegative integer $k$ with $\binom{nk}{k+1}\equiv-1\pmod n$. Set $a(n)=-1$ if no such $k$ exists, and use $\binom{x}{y}=0$ for $y>x\ge0$. Jason Bard's sequence entry records $a(p)=p-1$ for primes and a conjecture about prime squares. A public Lean proof already covers prime squares. [OEIS A383505](https://oeis.org/A383505) · [Prior Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/37474)

## Main result

For $p=2,3$ and $e\ge1$, the equality $a(p^e)=p^e-1$ holds exactly when $e\le2$. For primes $p\ge5$, it holds exactly when

$$\binom{2p^h-1}{p^h-1}\equiv 1\pmod{p^e},\qquad h=\left\lfloor\frac{e-1}{3}\right\rfloor.$$

In particular, $a(p^3)=p^3-1$ for every $p\ge5$, and $a(p^4)=p^4-1$ precisely for Wolstenholme primes. For every odd prime $p$, the congruence has a solution at $k=p^{e+\max(0,e-d)}-1$, where $d=2$ for $p=3$ and $d=3$ for $p\ge5$.

For every integer $r\ge1$, the exact minimum for $n=2^{2r}$ is $a(n)=n(2^r-1)-1$. For odd exponents $n=2^{2r+1}$ with $r\ge2$, every solution has $k\ge n(5\cdot2^{r-1}-1)-1$. For example, $n=64$ gives $a(64)=447$, as recorded in the OEIS entry. [OEIS A383505](https://oeis.org/A383505)

For $p\ge5$, the exact value $a(p^4)$ is $p^4-1$ at Wolstenholme primes and $p^5-1$ at the other primes. The fifth-power minimum is determined by $\Delta=\binom{2p-1}{p-1}-1$. When $p^5\mid\Delta$ it is $p^5-1$, and when $v_p(\Delta)=4$ it is $p^6-1$. When $v_p(\Delta)=3$, put $\gamma=\Delta/p^3\bmod p$. Search the even $2\le\ell\le p-1$ for

$$2\sum_{u=1}^{\ell-1}u^{-1}\equiv\ell\gamma\pmod p.$$

The least passing $\ell$ gives $a(p^5)=p^5(p\ell-1)-1$. If there is none, $a(p^5)=p^7-1$. The same method gives $a(27)=80$.

For the sixth powers, Theorem 4 of the note determines $c_\star$ in $a(p^6)=p^6c_\star-1$ for every $p\ge5$. The rule uses $v_p(\Delta)$ and partial harmonic sums. In the case $v_p(\Delta)=3$, at most $p$ candidates need testing once the sums are tabulated. For example, the first values of $c_\star$ are $125,343,483,909$ at $p=5,7,11,13$, respectively.

For the seventh powers, Theorem 5 gives the exact minimum for every prime $p\ge5$. It uses partial reciprocal and reciprocal-square sums. For example, $a(7^7)=160{,}590{,}884$. At $p=16843$, the valuation-four rule gives $a(p^7)=p^{10}-1$.

## Proof overview

The factorial identity $(k+1)\binom{nk}{k+1}=nk\binom{nk-1}{k}$ forces $k\equiv-1\pmod n$ for $n>1$. At the first candidate $k=p^e-1$, another factorial product reduces the test to a central binomial coefficient modulo $p^e$. Pairing the factors indexed by units $u$ and $p^j-u$ gives the reduction from $e$ to $h$ and handles the small primes separately. Jacobsthal's congruence gives the witness for odd prime powers. A more precise expansion of the scaling ratio gives the exact minima at the fourth through seventh powers. For even powers of $2$, reciprocal sums from two factorial products cancel modulo $2^{2r}$. Comparing the valuations of the two first corrections excludes all earlier candidates. [Reference for Jacobsthal's congruence](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/granville.pdf)

## How to verify

Run `python3 verify.py` with Python 3.8 or later. The standard-library script checks its modular binomial routine against 120,032 exact coefficients, tests the first-candidate criterion on 86 prime powers, and verifies 71 odd prime-power witnesses. It exhaustively checks the earlier admissible candidates for 10 even and six odd powers of $2$. It also checks 6,300 scaling ratios with exact fractions and exhausts the earlier admissible candidates for 13 minima. For the Wolstenholme prime examples $16843$ and $2124679$, a direct modular product determines the valuation needed for their minima. It also checks 5,040 exact sixth-power scaling ratios, all 3,996 candidates in the stated ranges for four small primes, and the sixth-power harmonic criteria for the two Wolstenholme prime examples. The seventh-power checks include 2,983 exact ratios, 17,667 candidates at three small primes, and the digit criterion at the two Wolstenholme primes. The last line is `All checks passed.` The general assertions are proved in the note.

Build the English PDF with `tectonic proof.tex`.

## AI assistance disclosure

Zhang Weizhi (Capital Medical University) initiated the investigation. OpenAI Codex developed the arguments, wrote and ran the Python verifier, and drafted the notes. Independent readers can check the derivations and run the verifier. Independent human review and priority for these deductions about A383505 have not been established.

## License

The verifier is released under the [MIT License](LICENSE). The original notes and README are released under [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
