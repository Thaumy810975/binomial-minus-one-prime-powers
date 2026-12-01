# Prime-power cases of OEIS A383505

[中文证明](中文证明.md) · [English proof (PDF)](proof.pdf) · [LaTeX source](proof.tex) · [Python verifier](verify.py)

## Problem statement

For a positive integer $n$, let $a(n)$ be the least nonnegative integer $k$ with $\binom{nk}{k+1}\equiv-1\pmod n$. Set $a(n)=-1$ if no such $k$ exists, and use $\binom{x}{y}=0$ for $y>x\ge0$. Jason Bard's sequence entry records $a(p)=p-1$ for primes and a conjecture about prime squares. A public Lean proof already covers prime squares. [OEIS A383505](https://oeis.org/A383505) · [Prior Lean proof](https://github.com/lefttosolve2/open-math-agents/pull/37474)

## Main result

For $p=2,3$ and $e\ge1$, the equality $a(p^e)=p^e-1$ holds exactly when $e\le2$. For primes $p\ge5$, it holds exactly when

$$\binom{2p^h-1}{p^h-1}\equiv 1\pmod{p^e},\qquad h=\left\lfloor\frac{e-1}{3}\right\rfloor.$$

In particular, $a(p^3)=p^3-1$ for every $p\ge5$, and $a(p^4)=p^4-1$ precisely for Wolstenholme primes. For every odd prime $p$, the congruence has a solution at $k=p^{e+\max(0,e-d)}-1$, where $d=2$ for $p=3$ and $d=3$ for $p\ge5$.

For every even power $n=2^{2r}$ with $r\ge1$, the congruence has a solution at $k=n(2^r-1)-1$. For example, $n=64$ gives $k=447$, the minimum recorded in the OEIS entry. [OEIS A383505](https://oeis.org/A383505)

## Proof overview

The factorial identity $(k+1)\binom{nk}{k+1}=nk\binom{nk-1}{k}$ forces $k\equiv-1\pmod n$ for $n>1$. At the first candidate $k=p^e-1$, another factorial product reduces the test to a central binomial coefficient modulo $p^e$. Pairing the factors indexed by units $u$ and $p^j-u$ gives the reduction from $e$ to $h$ and handles the small primes separately. Jacobsthal's congruence gives the witness for odd prime powers. For even powers of $2$, reciprocal sums from two factorial products cancel modulo $2^{2r}$. [Reference for Jacobsthal's congruence](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/granville.pdf)

## How to verify

Run `python3 verify.py` with Python 3.8 or later. The standard-library script checks its modular binomial routine against 120,032 exact coefficients, tests the first-candidate criterion on 86 prime powers, and verifies 71 odd prime-power witnesses and 10 even powers of $2$. It also checks two Wolstenholme prime examples, $16843$ and $2124679$, at exponents $4$ and $5$. The last line is `All checks passed.` The general assertions are proved in the note.

Build the English PDF with `tectonic proof.tex`.

## AI assistance disclosure

Zhang Weizhi (Capital Medical University) initiated the investigation. OpenAI Codex developed the arguments, wrote and ran the Python verifier, and drafted the notes. Independent readers can check the derivations and run the verifier. Independent human review and priority for these deductions about A383505 have not been established.

## License

The verifier is released under the [MIT License](LICENSE). The original notes and README are released under [CC BY 4.0](LICENSE-CC-BY-4.0.txt).
