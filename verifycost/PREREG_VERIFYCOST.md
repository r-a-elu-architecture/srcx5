# Pre-registration — verify-cost head-to-head (semiprime factoring)

**Fixed before the run. Sealed by sha256; OpenTimestamps may be added.**

## Claim under test
To establish trust in a hard computational result, two paths exist:
- **Field's way (recompute):** redo the computation; cost ≈ the original find cost.
- **RSOS way (check):** verify the result's certificate; cost = the check cost.

Hypothesis: for semiprime factoring, **checking is at least 50× cheaper than recomputing**, measured in the
same deterministic unit (modular multiplications, counted by runner.W).

This is a confirmation run with a prior estimate (~160× seen on an earlier incidental batch); the prediction
of ">= 50x" is set conservatively and is falsifiable.

## Protocol (deterministic, reproducible on any machine, no model, no core)
1. Instances: N = 50 fresh semiprimes, each the product of two 32-bit primes, seeded `verifycost:{i}`, published in full.
2. FIND cost per instance = runner.W modular multiplications used by `runner.factor(n, seed, deadline)` to produce the factors.
3. CHECK cost per instance = runner.W modular multiplications used to verify the certificate: product of factors == n,
   and each factor passes deterministic Miller-Rabin (runner.is_prime).
4. Report per-instance ratio FIND/CHECK, and the median and min across the N instances.
5. Package: the n values, the factors (certificate), the find and check costs, all hashed. Anyone re-runs the CHECK
   (cheap) to confirm every certificate, and may re-run FIND to confirm the cost order. The core/engine internals are
   not required and not included.

## Pass criteria (decided now)
- PASS if median(FIND/CHECK) >= 50 and every certificate verifies (product and primality).
- Reported honestly whatever the number is; a miss is published as a miss.

## What this does and does not establish
- Establishes: verifying an RSOS result is dramatically cheaper than recomputing it, in one clean domain, reproducibly.
- Does NOT establish: that the agent out-solves the field (an incomplete local-search solver cannot, by construction),
  nor autonomous discovery. Those are separate and not claimed here.
