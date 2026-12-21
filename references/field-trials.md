# Field trials for BIM workflows

Use only the section relevant to the decision. Examples are synthetic. Replace their identifiers and acceptance conditions with the case at hand.

## Drawing review

1. Locate the governing design criteria, current revision, scope limits and applicable notes before counting objects. Use an index to find evidence. Inspect the actual graphics for symbols, leaders, boundaries and column alignment. If a referenced sheet is absent, name its effect only.
2. For each consequential interface compare the two ends independently. Read the plan from the object to its destination, then trace the schedule, section or other discipline back to the same object. Check identifiers, levels, units, capacity and phase where material. Split assemblies into installed, reused, removed, reserved and future components only when supported. A provision can be built now even when the equipment is future.
3. Reserve time to follow one high-impact path end to end. Keep the exact intermediate tags, geometry or control points needed to act. Test a second instance for exceptions before extrapolating. Do not trade that trace for more page coverage.
4. Before release, try to disprove the most consequential conclusion using a different view. For a discrepancy, cite both locations and state the conflicting observations, affected work, and what resolves it. Different views may depict different phases or scopes. Do not invent a conflict or a numeric tolerance. Separate work that can proceed from the smallest affected hold.

For a short handoff, lead with the decision, retain one trace and only the differences that could change the decision. Omit process narration. If a trial would resolve uncertainty, specify A and B on the same isolated snapshot, freeze other settings, change one factor and compare the output to both a local relationship and an independent reference where relevant.

## Changed sources and disputed links

First separate physical identities from representations across sheets and revisions. Two disciplines may agree on identity while disagreeing on a property. Preserve the supported count, isolate the disputed property and check its downstream use. A proposed future connection does not establish the current operating path.

For each consequential assertion, check the actual relationship at the cited location. Match project, revision, sheet and detail or view, element identity, and the exact property or connection asserted. A label match across two floors or a citation to a nearby object is insufficient. Distinguish an originally wrong association from a previously valid observation that became stale.

1. Inspect the smallest discriminating evidence. For connectivity, trace the endpoints and continuation marks in plan before reasoning from elevations. For geometry, reconcile units, coordinate frames, levels and actual envelopes. A projected crossing leaves connectivity open. Sampled clearance alone cannot establish a clear continuous route.
2. When evidence changes, follow dependencies down to affected fields and derived results. Suspend their reuse, including decisions based on them. Preserve independently supported fields. If dependency coverage is uncertain, identify the uncertain scope. Missing evidence leaves a question open. Claim absence only with adequate coverage.
3. If a replacement supports a different value, record the new value with its source and recompute dependents using verified inputs. Do not revive an old approval or silently rewrite history. If no replacement exists, pursue another independent source or specify a precise request for information. Leave unrelated work usable.
4. For a handoff give the recipient the locator, observation, interpretation and affected decision. Have the claim checked from the source without relying on the prior answer when stakes justify it. A second reading of the same summary adds no independent evidence.

Example — A schedule proves a fan's rating. It cannot prove which panel feeds it. If the feeder sheet changes, retain the rating, recheck the circuit and hold the panel total until the assignment is resolved.

## Does evidence steer action?

Record what was visible at decision time, the selected target and why, the actual query and result, then what changed. Use existing traces where possible. If no trace exists, say which ordering cannot be reconstructed.

Test a pair of otherwise identical inputs. Change or withdraw one decisive observation before selection. Predict which query should change and which unrelated result should stay fixed. Check the first substantive action after common indexing, then the response to its result. Inspect targets and timestamps, including cache hits. A changed final narrative with identical unconditional work fails this test. A tie or an irrelevant change can correctly leave the action unchanged.

Ground both expected actions in the supplied facts or label them as designed fixtures. Removing one risk cue alone does not make a specific alternative the priority. Provide a justified competing target in the control, or accept a set of defensible actions and score their reasons.

Example — With conflicting level datums, inspect the transform first. With datums independently aligned and an unresolved shaft crossing, inspect the relevant section. If that section is absent, isolate the crossing and continue elsewhere.

## Compare models, agents or tools

Define the claim first. For attribution, vary one factor at a time. If only complete bundles can run, compare those bundles explicitly. Record available model IDs and settings, prompt and Skill revision, tools and permissions, host build, input snapshot, context, time or call budget, retries and human hints. Flag unknowns. Keep answers and scoring keys outside the agent context.

- Freeze acceptance before execution. Use independently checkable expected objects, relationships, stop decisions and forbidden side effects. Include an ambiguous case where abstention is correct. Count unsupported approvals as failures even if the prose is good.
- Use matched cases and fresh sessions. Keep development examples separate from first exposure to unseen cases. Reset state and caches between trials. Alternate run order. Spend a small budget on a paired comparison before adding factors.
- Example budget of twelve runs — two systems × three held-out inputs × two independent attempts. Use an edited input pair to test action selection and a separate ordinary control. Related variants count as one case family for generalization. Record failed and interrupted attempts, including human rescue. Never quietly replace a first attempt with a rerun.
- Report first attempts, cases with any success and cases with every attempt successful as separate counts with denominators. Show critical errors and unresolved cases separately. Compare time and cost only for equivalent outcomes. Deterministic replay checks reproducibility of stored inputs. A fresh agent trial checks behavior. A live readback checks the specific model state. State which actually happened.
- When results diverge, inspect the first differing observation or action before adding instructions. A repeated deterministic error may warrant a tool check. A missing fact warrants better evidence. Test the correction against the original failure and an unchanged control.

Stop when the decision is supported at the requested scope or when the remaining check needs unavailable evidence or authority. A few paired runs can reveal a failure mechanism but cannot establish a general reliability rate.

## Score recorded decisions

An evaluator keeps a flat JSON answer key of decision IDs and expected string labels outside the test context. Give the agent only the task, options and permitted evidence. Freeze one JSON object per attempt in a JSONL file, in planned order. Use {} for a failed or interrupted attempt. Keep one file per configuration and case set. Preserve raw explanations and traces separately.

Run `python -B scripts/score.py key.json runs.jsonl --attempts 2` from the skill directory with the planned count. Missing answers fail. Unknown IDs, duplicate keys and a wrong number of runs invalidate the file. Inspect reasons and actual actions separately. A matching label cannot prove sound reasoning or execution. Group related decisions by their shared case when reporting coverage.
