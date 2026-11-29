Return one JSON object with `source` (complete Python module), `evidence`,
`expected_effect`, `uncertainty`, and `source_kind` (normally `previous_strategy.py`). If the packet includes a
previous rejected proposal, you may choose `previous_proposal.py` with an
explicit `source_kind_reason`.
Base the change on the provided historical packet and previously deployed
strategy. The two branches have identical strategy permissions and submission
budgets; only the attribution branch receives the attribution report.

Keep the existing function signature, physical constraints, independent cash
settlement, initial conditions and permitted parameter interface. Modify only
forecast calibration, internal scenarios/weights, or allowed planning terms.
Use the same numerical helper imports as the provided strategy. For Shanxi
retailer strategies, `full_replay_support` provides `inputs`, `expected_cap`,
`expected_two_price`, `fixed` and `safe_ratio`. For ANEM, `build_distribution`
returns scenarios (one to seven by 48 half-hours), nonnegative normalized
weights and optional `risk_weight`, `tail_mass`, `startup_premium`, and
`throughput_premium`, within the bounds in the prepared packet/controller.
For PJM, preserve the distribution keys and shapes of the previous strategy.

Read no files, network resources, environment variables or future observations
from generated strategy code. Do not inspect validation or deployment outcomes,
infer latent scenario labels, compare the opposite branch, or propose multiple
candidates. State uncertainty when the historical evidence is weak. Do not
claim that validation has passed: the experiment controller performs the
chronological gate only after proposals have been frozen. A failed gate retains
the original fallback defined by that experiment.
