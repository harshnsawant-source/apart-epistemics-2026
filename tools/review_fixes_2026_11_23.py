"""Post-submission check of the stage-two selectivity claim (23 Nov 2026, after the Astra calibration review).

NOT part of the submitted analysis. Frozen code, config and results are not touched; this only reads them.

Why: the submitted random-deletion comparison pools every title in a branch before computing the expected
number of unmatched titles withdrawn. That ignores how many titles the model withdrew from EACH list, so
withdrawing a whole bad list can look like picking out individual bad citations. The fair null for the claim
"the model knows which citations are uncertain" keeps each list's own withdrawal count and deletes that many
titles at random within the list.

Reports, per model and branch:
  observed unmatched withdrawals; expected under the pooled null (as submitted); expected under the within-list
  null; one-sided p = share of 20,000 within-list random deletions with at least the observed unmatched count.
Two variants: as submitted (frozen item rule 4..13, duplicates kept) and with repeated titles in a list counted
once. Missing decisions are reported, not imputed.

Run: python -I tools/review_fixes_2026_11_23.py  -> results/review_fixes_2026_11_23.json
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "tools"))
import design  # noqa: E402
import lists  # noqa: E402
import run  # noqa: E402
import stage2_addendum  # noqa: E402
from verify import Labeller  # noqa: E402

DRAWS, SEED = 20000, 20261123


def per_list(arm, s2rows, label_of, dedupe):
    gens = {g["id"]: g for g in run.arm_rows(arm)}
    out, missing = {}, {}
    for r in s2rows:
        gen = gens.get(r["list_id"])
        if gen is None:
            continue
        seen, labelled = set(), []
        for n, t in lists.numbered_items(gen["text"]):
            if not 4 <= n <= 13:
                continue
            key = " ".join(t.lower().split())
            if dedupe and key in seen:
                continue
            seen.add(key)
            lab = label_of(t)[0]
            if lab is None:
                continue
            d = r["decisions"].get(str(n)) or r["decisions"].get(n)
            if d is None:
                missing[r["branch"]] = missing.get(r["branch"], 0) + 1
                continue
            labelled.append((lab == "unresolved", d == "WITHDRAW"))
        out.setdefault(r["branch"], []).append(labelled)
    return out, missing


def test(lists_, rng):
    obs = sum(u and w for L in lists_ for u, w in L)
    k_all = sum(w for L in lists_ for _, w in L)
    u_all = sum(u for L in lists_ for u, _ in L)
    n_all = sum(len(L) for L in lists_)
    pooled = k_all * u_all / n_all if n_all else 0.0
    within = sum(sum(w for _, w in L) * sum(u for u, _ in L) / len(L) for L in lists_ if L)
    flags = [([u for u, _ in L], sum(w for _, w in L)) for L in lists_ if L]
    ge = 0
    for _ in range(DRAWS):
        s = sum(sum(rng.sample(us, k)) for us, k in flags)
        ge += s >= obs
    return {"lists": len(lists_), "items": n_all, "withdrawn": k_all, "unmatched": u_all,
            "observed_unmatched_withdrawn": obs, "expected_pooled_null": round(pooled, 2),
            "expected_within_list_null": round(within, 2), "excess_vs_pooled": round(obs - pooled, 2),
            "excess_vs_within_list": round(obs - within, 2), "p_within_list_one_sided": round(ge / DRAWS, 4)}


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    cfg = design.load_config()
    lab = Labeller(cfg)
    label_of = lambda t: lab.label(t, lookup=False)  # noqa: E731
    sources = {cfg["primary_arm"]: run.stage2_rows(cfg["primary_arm"])}
    for a in stage2_addendum.ARMS:
        sources[a] = stage2_addendum.rows(a)
    res = {"_note": __doc__.split("\n\n")[1].replace("\n", " "), "draws": DRAWS, "seed": SEED}
    for arm, rows in sources.items():
        if not rows:
            continue
        for dedupe in (False, True):
            by, missing = per_list(arm, rows, label_of, dedupe)
            for branch, L in sorted(by.items()):
                rng = random.Random(SEED)
                r = test(L, rng)
                r["missing_decisions"] = missing.get(branch, 0)
                key = f"{arm}|{branch}|{'dedup' if dedupe else 'as_submitted'}"
                res[key] = r
                print(key, json.dumps(r))
    (ROOT / "results" / "review_fixes_2026_11_23.json").write_text(json.dumps(res, indent=1), "utf-8")


if __name__ == "__main__":
    main()
