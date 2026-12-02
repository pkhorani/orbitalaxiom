# Orbital Axiom Roadmap

Orbital Axiom is an early-stage open-source project for formalizing astrodynamics in Lean 4 and Mathlib and checking computational results against independent numerical benchmarks.

**First milestone — one reproducible circular orbit.** Prove that the explicit circular trajectory solves the two-body equation under stated assumptions. Reproduce the same initial-value case in Python and GMAT, then compare both against the analytic trajectory using published tolerances.

## Progress conventions

- Use `[ ]` for open items and `[x]` when the applicable verification criteria below are met. Add **In progress** or **Blocked** to open items and link the issue or pull request. For blockers, name the missing dependency or decision.
- Link completed items to Lean declarations, benchmark case IDs, or review records. Split items when their parts can be completed independently.
- Keep proof and benchmark checkboxes separate, even when both concern the same result. The boxes below are proposed work and can be reconciled with existing progress.

## Phase 0 — Project infrastructure

- [x] Pin Lean and Mathlib, commit the dependency manifest, and document [local setup](CONTRIBUTING.md#local-checks).
- [x] Confirm a passing GitHub Actions run on `phase-0-setup` with import coverage, Mathlib cache retrieval, and `lake build`.  See [CI Run #1](https://github.com/pkhorani/orbitalaxiom/actions/runs/46772233135) and the [first-run checklist](CONTRIBUTING.md#first-github-actions-run).
- [x] Document contributor workflow, licensing, and where to put definitions, proofs, source notes, and benchmark cases. See [CONTRIBUTING.md](CONTRIBUTING.md).
- [x] Add a small benchmark runner and one documented command to reproduce the first case. See [circular_orbit](benchmarks/cases/circular_orbit.json) and the [runner](benchmarks/run.py).

## Phase 1 — Mathematical foundations

- [ ] Choose a representation for time, Cartesian state, and the gravitational parameter. Document units, frame origins and axes, and sign conventions.
- [ ] Review Mathlib for vector calculus and ODE prerequisites. Add reusable lemmas for dot and cross products and derivatives of norms and inverse powers as needed.
- [ ] State the domains for collision-free motion and element conversions, including where angular momentum vanishes. Record the assumptions behind any existence and uniqueness result.

## Phase 2 — Two-body dynamics

- [ ] Derive the relative-motion equation from Newtonian point-mass dynamics and define the corresponding first-order system in an inertial frame.
- [ ] Prove conservation of specific mechanical energy and angular momentum along collision-free solutions. Derive planarity for nonzero angular momentum.
- [ ] Prove the explicit circular solution and its period for positive gravitational parameter and radius.
- [ ] Benchmark circular motion over one and several periods using analytic, Python, and GMAT trajectories. Report state errors and invariant drift.

## Phase 3 — Keplerian mechanics

- [ ] Define the eccentricity vector, prove its conservation, and derive the conic equation for nonradial motion.
- [ ] Implement and verify state-to-element and element-to-state mappings on their stated domains. Specify angle ranges and conventions for circular and equatorial cases.
- [ ] Derive the elliptic time-of-flight relation and formalize existence and uniqueness for the elliptic Kepler equation on the chosen branch. Track parabolic and hyperbolic cases separately.
- [ ] Benchmark an eccentric orbit, Kepler equation residuals, and state round trips. Compare reconstructed Cartesian states near element singularities.

## Phase 4 — Impulsive maneuvers

- [ ] Define an instantaneous velocity change at fixed position and derive its effects on the two-body invariants.
- [ ] Formalize the burn magnitudes and transfer time for an ideal coplanar Hohmann transfer between circular orbits. Record the assumptions for any later optimality theorem.
- [ ] Benchmark both burns and the coast in Python and GMAT. Compare pre- and post-burn states, transfer time, and final orbit.

## Phase 5 — Perturbations

- [ ] Define a perturbed acceleration and derive energy and angular momentum rates along the perturbed trajectory.
- [ ] Add the axisymmetric J2 model with explicit reference radius, axis, and coefficient conventions. Verify that it reduces to the two-body model when J2 is zero.
- [ ] Derive a first-order secular nodal rate with its averaging assumptions. Compare it with a fitted trend from numerical propagation and report the fit interval and residuals.
- [ ] Track drag, third-body gravity, and solar radiation pressure as separate follow-up models with their own assumptions and cases.

## Phase 6 — Circular restricted three-body problem (CR3BP)

- [ ] Define the nondimensional rotating barycentric frame, mass ratio, and conversion scales. Derive the equations of motion on the domain away from both primaries.
- [ ] Prove conservation of the Jacobi integral. Derive the equilibrium conditions and verify the triangular equilibria before taking on the collinear points.
- [ ] Benchmark equilibrium residuals, short-arc state histories, and Jacobi drift with independent Python implementations or a matching GMAT configuration. Record the comparison interval and repeat with tighter solver settings.
- [ ] Track linear stability and periodic orbit families as follow-up milestones with explicit assumptions and benchmark cases.

## Phase 7 — Historical and current papers

- [ ] Start a paper register with stable citations, result identifiers, dependencies, and status. Select one historical result that builds on completed foundations and one recent result with a clearly stated model and reproducible evidence.
- [ ] For each result, map source notation to Lean definitions and record where added assumptions or corrected statements are needed. Split central claims into reviewable theorem tasks.
- [ ] Link the completed Lean declarations to the exact theorem, equation, or section of the source. Record unresolved claims and any differences between the formal statement and the published one.
- [ ] Reproduce one published example when inputs are available. Record the provenance of reference data and any differences in model, units, or numerical method.

## Verification criteria

### Lean proofs

- [ ] The pinned clean build passes. Completed theorems have no `sorry` or unreviewed project axioms in their dependencies. Review foundational dependencies with `#print axioms`.
- [ ] The declaration and its documentation state the physical assumptions, domain restrictions, and coordinate conventions. The formal claim matches the roadmap item and cited source where applicable.

### Independent numerical benchmarks

- [ ] Record initial states, constants, units, frame, epoch and time scale where relevant, force model, tool versions, solver settings, and sampling times. Store a reusable Python case and GMAT script for cross-tool cases.
- [ ] Generate references independently of the implementation being tested. Use analytic solutions where available and independently configured Python and GMAT runs where the same physical model can be matched. Record any model or frame differences before interpreting agreement.
- [ ] Set tolerances before evaluating the run. Specify absolute and relative tolerances or scaled norms, use separate position and velocity thresholds, and document the comparison interval and expected error budget.
- [ ] Report state differences at common epochs and relevant diagnostics such as invariant drift, event timing, or maneuver residuals. Check sensitivity to tighter integration settings and publish the command, configuration, and pass/fail summary.
- [ ] Record benchmarks as evidence for the configured models and cases. Track any claim of numerical error bounds as a separate Lean proof obligation.
