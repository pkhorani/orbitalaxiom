# Contributing to Orbital Axiom

Hi! Welcome to Orbital Axiom. If you're looking to contribute to my project, you're reading the correct file.


To begin: choose a small item from the [roadmap](ROADMAP.md). For a new result, 
agree on the statement and assumptions before developing the proof. Open a pull
request with a summary of the change and the commands you ran to check it.

## Local checks

If you haven't already, install [Elan](https://lean-lang.org/install/manual/) and 
run these commands from the repository root. The toolchain and dependency manifest 
select the project's Lean and Mathlib versions.

```sh
git ls-files --error-unmatch lean-toolchain lake-manifest.json
lake exe cache get
lake build
lake exe mk_all --check --lib OrbitalAxiom
git diff --exit-code -- lean-toolchain lake-manifest.json
```

Keep `lean-toolchain` and `lake-manifest.json` committed. Verify using the
checked-in manifest. Run `lake update` for intentional dependency changes
and review the resulting manifest diff.

## Verification policy

- **Mathematical verification.** Review each result's statement, physical
  assumptions, and proof. In a local scratch file that imports `OrbitalAxiom`,
  run `#print axioms YourNamespace.yourTheorem` for new or materially changed
  theorems. Include the direct and transitive axiom dependencies it reports
  in the pull request. Reject `sorryAx`. Lean's standard axioms include
  `propext`, `Classical.choice`, and `Quot.sound`. Identify the origin and
  justification of any unexpected dependency. Project-specific axioms
  require explicit review before treating dependent results as verified.
- **Software verification.** CI checks import coverage and runs `lake build`.
  Run `lake exe mk_all --lib OrbitalAxiom` after adding a library module to
  regenerate the public imports in `OrbitalAxiom.lean`, then rerun the check.
  The Lake configuration treats compiler warnings as errors for the `OrbitalAxiom`
  library, including those raised by `sorry` and `admit`. Other library
  warnings also fail the build. Fix the reported file and line and keep
  dependency compiler settings independent.
- **Computational validation.** Compare numerical trajectories against
  analytic solutions and independent tools under stated models, inputs, and
  tolerances. The build checks proofs within the formal model. Numerical
  accuracy and model fidelity require separate evidence. Add Python tests,
  benchmark regressions, and GMAT comparisons as separate jobs when ready.

## First GitHub Actions run

After the workflow is committed and pushed to `phase-0-setup`, open
**Actions → Orbital Axiom CI** and filter by that branch. Open the run for
the pushed commit and check the Mathlib cache, `lake build`, and import
coverage logs. The first run may miss the GitHub build cache and fetch
precompiled files using the pinned Mathlib release's default cache routing.
The branch's pull request also triggers
the workflow. Manual dispatch is available once the workflow exists on the
default branch. The README badge tracks `main`.

## Starter benchmark

With Python 3 installed, run the starter benchmark from the repository root:

```sh
python benchmarks/run.py
```

The runner uses the standard library. It propagates the case
`circular_orbit` for one period using RK4 and compares every step, 
including the initial state, with the analytic circular orbit at the 
same time. It prints maximum position and velocity errors and exits 
with a nonzero status if either exceeds the case threshold. See
[`circular_orbit.json`](benchmarks/cases/circular_orbit.json) for the
nondimensional inputs and absolute tolerances. The Lean proof and independent
GMAT comparisons will be tracked in Phase 2.

## Where changes belong

Here's how you can help organize and keep the repository clean: 

- Put shared definitions in `OrbitalAxiom/Basic.lean` and topic-specific
  definitions and proofs in modules under `OrbitalAxiom/`. Add imports to
  `OrbitalAxiom.lean` for modules that belong in the public library.
- Put source notes in `docs/sources/` as results are added. Record the source
  and exact result identifier, formal assumptions, and the Lean declaration.
- Put benchmark inputs in `benchmarks/cases/` and keep the case ID stable.
  Include units, frame, initial conditions or the rule that generates them,
  sampling settings, and acceptance tolerances. Commit the inputs with the
  runner when opening the pull request.

## License stuff

Orbital Axiom uses the [Apache License 2.0](LICENSE). Credit sources and check
the license of any third-party code or data before adding it.
