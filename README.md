<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)"
            srcset="assets/logos/logo-dark.svg">
    <img src="assets/logos/logo-light.svg"
         alt="Orbital Axiom"
         width="180">
  </picture>
</p>

[![Orbital Axiom CI on main](https://github.com/pkhorani/orbitalaxiom/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/pkhorani/orbitalaxiom/actions/workflows/ci.yml)

**Orbital Axiom** is a free and open-source framework for the
formalization and computational validation of astrodynamics research.

My goal is to formalize, verify, and reproduce
mathematical results throughout the history of astrodynamics,
from its foundational principles to the forefront of present
scientific research.

Through formal theorem proving, numerical analysis, and reproducible
computational methods, Orbital Axiom aims to establish a cumulative
body of machine-verifiable scientific knowledge that bridges
theoretical research and practical aerospace engineering.

## Motivation

So... Astrodynamics has been built upon centuries of development in
methods derived from mathematicians and physicists. Its principles
underpin our contemporary works in spacecraft navigation, trajectory
opitimization, and the design of increasingly complex missions in
space.

However, the mathematical foundations of these developments remain
distributed across many textbooks, research papers, and 
independent software implementations.

Additionally, the current developments in artificial intelligence 
have notably accelerated mathematical and scientific
discovery, to the point where the ability to independently 
verify, interpret, and reproduce research is becoming
increasingly important. 

This is not to say that my project won't involve contributions 
from AI. Instead it will be complemented by AI in order 
to help address the issue of how exactly we can work with 
it to properly establish *readable* and *independently verifiable*
works.

My project seeks to address this challenge within astrodynamics
by establishing an interconnected library of formally specified
mathematical results, documented assumptions, and reproducible
computational implementations.

## Methodology

The framework is intended to develop around four areas:

- **Formalization:** Express mathematical definitions, assumptions,
  and theorems in Lean 4.

- **Mathematical Verification:** Establish machine-checkable proofs
  using Lean and Mathlib.

- **Computational Validation:** Reproduce analytical and numerical
  results through scientific computing and independent benchmarks.

- **Research Traceability:** Document the origins, assumptions,
  dependencies, and limitations of formalized research.

A formally verified mathematical result does not necessarily
guarantee the physical accuracy of its underlying model or the
correctness of its numerical implementation. Orbital Axiom
recognizes these as distinct verification challenges.

## What am I using?

- **Lean 4** — for formal mathematical specification and theorem proving
- **Mathlib** — mathematical foundations and proof infrastructure
- **Python** — computation and numerical validation
- **GMAT** — independent mission analysis and trajectory benchmarking

## Project Status

Lean CI checks that every Orbital Axiom library module is included and builds
with the pinned dependencies. The build rejects incomplete proofs. Reviewers
check theorem assumptions and axiom dependencies separately. See the
[verification policy](CONTRIBUTING.md#verification-policy) for how to
reproduce the checks.

Orbital Axiom is currently in its early stages of development,
but the current focus is on establishing the mathematical foundations
necessary for the formalization of classical astrodynamics.

## Do you want to contribute?

Contributions from individuals interested in mathematics, physics,
computer science, aerospace engineering, and formal verification
are very welcome as this framework develops. I'm learning as this 
goes and hopefully so will you!

See [CONTRIBUTING.md](CONTRIBUTING.md) for the local build, contribution
workflow, and the first runnable benchmark.

## License

Orbital Axiom is distributed under the Apache License 2.0.
See [LICENSE](LICENSE) for details.
