import marimo

__generated_with = "0.23.11"
app = marimo.App(width="full")


@app.cell(hide_code=True)
def _():
    import sys
    from pathlib import Path

    import altair as alt
    import marimo as mo
    import numpy as np
    import pandas as pd

    notebook_dir = mo.notebook_dir()
    if notebook_dir is not None:
        paper_dir = Path(notebook_dir).resolve()
    else:
        paper_dir = Path(__file__).resolve().parent
    project_root = paper_dir.parent.parent

    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    if str(paper_dir) not in sys.path:
        sys.path.insert(0, str(paper_dir))

    from test_paper import (
        load_numbers,
        simulate_all_individuals,
        simulate_group_baselines,
    )

    return (
        alt,
        load_numbers,
        mo,
        np,
        pd,
        simulate_all_individuals,
        simulate_group_baselines,
    )


@app.cell(hide_code=True)
def _(load_numbers, pd, simulate_all_individuals, simulate_group_baselines):
    data = load_numbers()
    ind_runs = simulate_all_individuals(data, mc_samples=150, seed=42)
    grp_runs = simulate_group_baselines(data, mc_samples=150, seed=100)

    _rows_paired = []
    _rows_mitovd_delta = []
    _rows_table = []

    for _grp in ["MICT", "SIT"]:
        for _item in ind_runs[_grp]:
            _subj = _item["subj"]
            _sim = _item["sim"]
            _sid = _subj["id"]

            _pre_f = float(_subj["mitovd_pre"])
            _post_f = float(_subj["mitovd_post"])
            _pred_fold = float(_sim["fold_changes"]["legs_Vv_mito"])
            _mc_stats = _sim["mc_fold_ci"]["legs_Vv_mito"]

            _pred_post_f = _pre_f * _pred_fold
            _pred_lo = _pre_f * float(_mc_stats["ci95_lo"])
            _pred_hi = _pre_f * float(_mc_stats["ci95_hi"])
            _pred_lo68 = _pre_f * float(_mc_stats["ci68_lo"])
            _pred_hi68 = _pre_f * float(_mc_stats["ci68_hi"])

            _in_ci = _pred_lo <= _post_f <= _pred_hi
            _status_icon = "✅ PASS" if _in_ci else "❌ FAIL"

            _obs_pct = (_post_f / _pre_f - 1.0) * 100.0
            _pred_pct = (_pred_fold - 1.0) * 100.0

            _rows_table.append(
                {
                    "ID": _sid,
                    "Group": _grp,
                    "TEM MitoVD Pre (%)": round(_pre_f, 2),
                    "TEM MitoVD Obs Post (%)": round(_post_f, 2),
                    "Obs Δ (%)": f"{_obs_pct:+.1f}%",
                    "Model Pred Post [95% MC CI] (%)": (
                        f"{_pred_post_f:.2f}% [{_pred_lo:.2f}%, {_pred_hi:.2f}%] ({_pred_pct:+.1f}%)"
                    ),
                    "95% CI Check": _status_icon,
                }
            )

            for _tp, _val, _lo, _hi in [
                ("Pre", _pre_f, _pre_f, _pre_f),
                ("Post", _post_f, _post_f, _post_f),
            ]:
                _rows_paired.append(
                    {
                        "id": _sid,
                        "group": _grp,
                        "source": "Observed",
                        "timepoint": _tp,
                        "val": _val,
                        "ci_lo": _lo,
                        "ci_hi": _hi,
                        "ci68_lo": _lo,
                        "ci68_hi": _hi,
                        "obs_pre": _pre_f,
                        "obs_post": _post_f,
                        "pred_post": _pred_post_f,
                        "obs_pct": _obs_pct,
                        "pred_pct": _pred_pct,
                        "ci_status": _status_icon,
                    }
                )

            for _tp, _val, _lo, _hi, _lo68, _hi68 in [
                ("Pre", _pre_f, _pre_f, _pre_f, _pre_f, _pre_f),
                ("Post", _pred_post_f, _pred_lo, _pred_hi, _pred_lo68, _pred_hi68),
            ]:
                _rows_paired.append(
                    {
                        "id": _sid,
                        "group": _grp,
                        "source": "Model Prediction",
                        "timepoint": _tp,
                        "val": _val,
                        "ci_lo": _lo,
                        "ci_hi": _hi,
                        "ci68_lo": _lo68,
                        "ci68_hi": _hi68,
                        "obs_pre": _pre_f,
                        "obs_post": _post_f,
                        "pred_post": _pred_post_f,
                        "obs_pct": _obs_pct,
                        "pred_pct": _pred_pct,
                        "ci_status": _status_icon,
                    }
                )

            _rows_mitovd_delta.append(
                {
                    "id": _sid,
                    "group": _grp,
                    "source": "Observed (Paper)",
                    "pct_change": _obs_pct,
                    "abs_pre": _pre_f,
                    "abs_post": _post_f,
                }
            )
            _rows_mitovd_delta.append(
                {
                    "id": _sid,
                    "group": _grp,
                    "source": "Model Prediction",
                    "pct_change": _pred_pct,
                    "abs_pre": _pre_f,
                    "abs_post": _pred_post_f,
                }
            )

    # Group-level performance summary rows (Mean +/- SD) from SupFig5 vs Group-Mean Model Prediction
    _perf_rows = []
    _perf_specs = [
        ("20-km Time Trial Power", "tt20k_pct_mean", "tt20k_pct_sd", "Maintained_Power_scale"),
        ("VO₂max", "vo2max_pct_mean", "vo2max_pct_sd", "VO2_max_scale"),
    ]
    for _ptitle, _mean_k, _sd_k, _mkey in _perf_specs:
        for _grp in ["MICT", "SIT"]:
            _g_info = data["group_performance_summaries"][_grp]
            _obs_m = float(_g_info[_mean_k])
            _obs_sd = float(_g_info[_sd_k])
            _perf_rows.append(
                {
                    "metric": _ptitle,
                    "group": _grp,
                    "source": "Observed (Mean ± SD)",
                    "mean_pct": _obs_m,
                    "sd_lo": _obs_m - _obs_sd,
                    "sd_hi": _obs_m + _obs_sd,
                }
            )
            _gsim = grp_runs[_grp]
            _pred_m = (float(_gsim["fold_changes"][_mkey]) - 1.0) * 100.0
            _pred_sd = float(_gsim["mc_fold_ci"][_mkey]["std"]) * 100.0
            _perf_rows.append(
                {
                    "metric": _ptitle,
                    "group": _grp,
                    "source": "Model (Mean ± SD)",
                    "mean_pct": _pred_m,
                    "sd_lo": _pred_m - _pred_sd,
                    "sd_hi": _pred_m + _pred_sd,
                }
            )

    df_paired = pd.DataFrame(_rows_paired)
    df_mitovd_delta = pd.DataFrame(_rows_mitovd_delta)
    df_perf_group = pd.DataFrame(_perf_rows)
    df_table = pd.DataFrame(_rows_table)
    return df_mitovd_delta, df_paired, df_perf_group, df_table


@app.cell(hide_code=True)
def _(alt, df_mitovd_delta, df_paired, df_perf_group, np, pd):
    # 1. Top Row Left: Paired Individual Overview for TEM MitoVD (%) with lines connecting each individual
    _sum_rows = []
    for (_g, _src), _gdf in df_mitovd_delta.groupby(["group", "source"]):
        _vals = _gdf["pct_change"].to_numpy(dtype=float)
        _n = len(_vals)
        _mean = float(np.mean(_vals))
        _sd = float(np.std(_vals, ddof=1)) if _n > 1 else 0.0
        _sum_rows.append(
            {
                "group": _g,
                "source": _src,
                "mean_pct": _mean,
                "sd_lo": _mean - _sd,
                "sd_hi": _mean + _sd,
                "n": _n,
            }
        )
    _df_vd_sum = pd.DataFrame(_sum_rows)

    _vd_sub = []
    for _g in ["MICT", "SIT"]:
        _df_dg = df_mitovd_delta[df_mitovd_delta["group"] == _g].copy()
        _df_sg = _df_vd_sum[_df_vd_sum["group"] == _g].copy()
        _src_dom = ["Observed (Paper)", "Model Prediction"]

        _zero = (
            alt.Chart(pd.DataFrame({"y": [0.0]}))
            .mark_rule(strokeDash=[4, 4], color="#888888")
            .encode(y="y:Q")
        )
        _pair_lines = (
            alt.Chart(_df_dg)
            .mark_line(strokeWidth=1.4, opacity=0.42, color="#666666")
            .encode(
                x=alt.X("source:N", sort=_src_dom, title=_g, axis=alt.Axis(labelAngle=-18, titleFontWeight="bold")),
                y=alt.Y("pct_change:Q", title="Δ TEM MitoVD (%)" if _g == "MICT" else None),
                detail="id:N",
            )
        )
        _pts = (
            alt.Chart(_df_dg)
            .mark_circle(size=65, opacity=0.85)
            .encode(
                x=alt.X("source:N", sort=_src_dom, title=_g, axis=alt.Axis(labelAngle=-18, titleFontWeight="bold")),
                y=alt.Y("pct_change:Q", title="Δ TEM MitoVD (%)" if _g == "MICT" else None),
                color=alt.Color(
                    "source:N",
                    sort=_src_dom,
                    scale=alt.Scale(domain=_src_dom, range=["#1f77b4", "#ff7f0e"]),
                    title="Dataset / Model",
                ),
                tooltip=[
                    alt.Tooltip("id:N", title="Participant"),
                    alt.Tooltip("group:N", title="Group"),
                    alt.Tooltip("source:N", title="Source"),
                    alt.Tooltip("abs_pre:Q", title="Pre MitoVD (%)", format=".2f"),
                    alt.Tooltip("abs_post:Q", title="Post MitoVD (%)", format=".2f"),
                    alt.Tooltip("pct_change:Q", title="% Change", format="+.1f"),
                ],
            )
        )
        _err = (
            alt.Chart(_df_sg)
            .mark_errorbar(ticks=True, thickness=2.2, color="#111111")
            .encode(
                x=alt.X("source:N", sort=_src_dom),
                y="sd_lo:Q",
                y2="sd_hi:Q",
            )
        )
        _mean_pt = (
            alt.Chart(_df_sg)
            .mark_point(shape="diamond", size=110, filled=True, color="#111111")
            .encode(
                x=alt.X("source:N", sort=_src_dom),
                y="mean_pct:Q",
                tooltip=[
                    alt.Tooltip("group:N", title="Group"),
                    alt.Tooltip("source:N", title="Source"),
                    alt.Tooltip("mean_pct:Q", title="Mean % Change", format="+.1f"),
                    alt.Tooltip("sd_lo:Q", title="Mean - 1 SD (%)", format="+.1f"),
                    alt.Tooltip("sd_hi:Q", title="Mean + 1 SD (%)", format="+.1f"),
                ],
            )
        )
        _vd_sub.append(alt.layer(_zero, _pair_lines, _pts, _err, _mean_pt).properties(width=140, height=235))

    mitovd_overview_chart = (
        alt.hconcat(*_vd_sub, spacing=14)
        .resolve_scale(y="shared")
        .properties(title="Fig 5B: Paired Individual TEM MitoVD (% Change, Mean ± SD)")
    )

    # 2. Top Row Right: Group-Level Mean +/- SD Only for Unlinked Performance Outcomes (20-km TT Power & VO2max)
    _perf_charts = []
    for _pm in ["20-km Time Trial Power", "VO₂max"]:
        _df_p = df_perf_group[df_perf_group["metric"] == _pm].copy()
        _p_sub = []
        for _g in ["MICT", "SIT"]:
            _df_pg = _df_p[_df_p["group"] == _g].copy()
            _p_dom = ["Observed (Mean ± SD)", "Model (Mean ± SD)"]
            _zero = (
                alt.Chart(pd.DataFrame({"y": [0.0]}))
                .mark_rule(strokeDash=[4, 4], color="#888888")
                .encode(y="y:Q")
            )
            _bars = (
                alt.Chart(_df_pg)
                .mark_bar(width=28, opacity=0.75)
                .encode(
                    x=alt.X("source:N", sort=_p_dom, title=_g, axis=alt.Axis(labelAngle=-18, titleFontWeight="bold")),
                    y=alt.Y("mean_pct:Q", title="Group % Change (Mean ± SD)" if _g == "MICT" else None),
                    color=alt.Color(
                        "source:N",
                        sort=_p_dom,
                        scale=alt.Scale(domain=_p_dom, range=["#1f77b4", "#ff7f0e"]),
                        title="Group Summary",
                    ),
                    tooltip=[
                        alt.Tooltip("group:N", title="Group"),
                        alt.Tooltip("source:N", title="Source"),
                        alt.Tooltip("mean_pct:Q", title="Mean % Change", format="+.1f"),
                        alt.Tooltip("sd_lo:Q", title="Mean - 1 SD (%)", format="+.1f"),
                        alt.Tooltip("sd_hi:Q", title="Mean + 1 SD (%)", format="+.1f"),
                    ],
                )
            )
            _err = (
                alt.Chart(_df_pg)
                .mark_errorbar(ticks=True, thickness=2.2, color="#111111")
                .encode(
                    x=alt.X("source:N", sort=_p_dom),
                    y="sd_lo:Q",
                    y2="sd_hi:Q",
                )
            )
            _p_sub.append(alt.layer(_zero, _bars, _err).properties(width=125, height=235))

        _perf_charts.append(
            alt.hconcat(*_p_sub, spacing=12)
            .resolve_scale(y="shared")
            .properties(title=f"Supp Fig 5 (Group Mean ± SD Only): {_pm}")
        )

    top_overview_row = alt.hconcat(mitovd_overview_chart, _perf_charts[0], _perf_charts[1], spacing=35).resolve_scale(
        color="independent"
    )

    # 3. Per-Individual TEM Mitochondrial Volume Density (%) Cards (Arranged in a clean 4-column grid)
    _all_ids = list(df_paired["id"].unique())
    individual_cards = []

    for _sid in _all_ids:
        _df_s = df_paired[df_paired["id"] == _sid].copy()
        _grp = str(_df_s["group"].iloc[0])
        _df_s_band = _df_s[_df_s["source"] == "Model Prediction"].copy()
        _df_s_post = _df_s[
            (_df_s["source"] == "Model Prediction") & (_df_s["timepoint"] == "Post")
        ].copy()

        _obs_pre = float(_df_s_post["obs_pre"].iloc[0])
        _obs_post = float(_df_s_post["obs_post"].iloc[0])
        _pred_post = float(_df_s_post["pred_post"].iloc[0])
        _ci_lo = float(_df_s_post["ci_lo"].iloc[0])
        _ci_hi = float(_df_s_post["ci_hi"].iloc[0])
        _status = str(_df_s_post["ci_status"].iloc[0])
        _obs_pct = float(_df_s_post["obs_pct"].iloc[0])
        _pred_pct = float(_df_s_post["pred_pct"].iloc[0])

        _y_min = min(_obs_pre, _obs_post, _ci_lo)
        _y_max = max(_obs_pre, _obs_post, _ci_hi)
        _y_pad = max((_y_max - _y_min) * 0.18, _obs_pre * 0.03)
        _y_dom = [_y_min - _y_pad, _y_max + _y_pad]

        _band = (
            alt.Chart(_df_s_band)
            .mark_area(opacity=0.22, color="#ff7f0e")
            .encode(
                x=alt.X(
                    "timepoint:N",
                    sort=["Pre", "Post"],
                    title=f"Obs {_obs_pct:+.1f}% | Pred {_pred_pct:+.1f}% ({_status})",
                    axis=alt.Axis(labelAngle=0, titleFontSize=10, titleFontWeight="normal"),
                ),
                y=alt.Y("ci_lo:Q", title="TEM MitoVD (%)", scale=alt.Scale(domain=_y_dom)),
                y2="ci_hi:Q",
            )
        )

        _err = (
            alt.Chart(_df_s_post)
            .mark_errorbar(ticks=True, thickness=2.2, color="#ff7f0e")
            .encode(
                x=alt.X("timepoint:N", sort=["Pre", "Post"]),
                y=alt.Y("ci_lo:Q", scale=alt.Scale(domain=_y_dom)),
                y2="ci_hi:Q",
                tooltip=[
                    alt.Tooltip("id:N", title="Participant"),
                    alt.Tooltip("obs_pre:Q", title="Pre MitoVD (%)", format=".2f"),
                    alt.Tooltip("obs_post:Q", title="Observed Post (%)", format=".2f"),
                    alt.Tooltip("pred_post:Q", title="Model Post (%)", format=".2f"),
                    alt.Tooltip("ci_lo:Q", title="MC 95% CI Low (%)", format=".2f"),
                    alt.Tooltip("ci_hi:Q", title="MC 95% CI High (%)", format=".2f"),
                    alt.Tooltip("ci_status:N", title="95% CI Check"),
                ],
            )
        )

        _lines = (
            alt.Chart(_df_s)
            .mark_line(point=alt.OverlayMarkDef(size=70, filled=True), strokeWidth=2.5)
            .encode(
                x=alt.X("timepoint:N", sort=["Pre", "Post"]),
                y=alt.Y("val:Q", scale=alt.Scale(domain=_y_dom)),
                color=alt.Color(
                    "source:N",
                    scale=alt.Scale(
                        domain=["Observed", "Model Prediction"],
                        range=["#1f77b4", "#ff7f0e"],
                    ),
                    title="Trajectory",
                ),
                strokeDash=alt.StrokeDash(
                    "source:N",
                    scale=alt.Scale(
                        domain=["Observed", "Model Prediction"],
                        range=[[1, 0], [5, 3]],
                    ),
                    title="Trajectory",
                ),
                tooltip=[
                    alt.Tooltip("id:N", title="Participant"),
                    alt.Tooltip("source:N", title="Trajectory"),
                    alt.Tooltip("timepoint:N", title="Timepoint"),
                    alt.Tooltip("val:Q", title="TEM MitoVD (%)", format=".2f"),
                    alt.Tooltip("obs_pct:Q", title="Obs % Change", format="+.1f"),
                    alt.Tooltip("pred_pct:Q", title="Pred % Change", format="+.1f"),
                    alt.Tooltip("ci_status:N", title="95% CI Check"),
                ],
            )
        )

        _card = alt.layer(_band, _err, _lines).properties(
            width=205,
            height=185,
            title=f"{_sid} ({_obs_pre:.2f}% → {_obs_post:.2f}%)",
        )
        individual_cards.append({"id": _sid, "group": _grp, "chart": _card})

    def _grid_rows(cards, ncols=4):
        rows = []
        for i in range(0, len(cards), ncols):
            chunk = [c["chart"] for c in cards[i : i + ncols]]
            rows.append(alt.hconcat(*chunk, spacing=25).resolve_scale(y="independent"))
        return rows

    mict_grid = _grid_rows([c for c in individual_cards if c["group"] == "MICT"], ncols=4)
    sit_grid = _grid_rows([c for c in individual_cards if c["group"] == "SIT"], ncols=4)
    all_grid = mict_grid + sit_grid

    return all_grid, mict_grid, sit_grid, top_overview_row


@app.cell(hide_code=True)
def _(all_grid, df_paired, df_table, mict_grid, mo, sit_grid, top_overview_row):
    _post_pred = df_paired[
        (df_paired["source"] == "Model Prediction")
        & (df_paired["timepoint"] == "Post")
    ]
    _tot_all = len(_post_pred)
    _pass_all = int((_post_pred["ci_status"] == "✅ PASS").sum())
    _pct_all = (_pass_all / _tot_all * 100.0) if _tot_all > 0 else 0.0

    mo.vstack(
        [
            mo.md(
                f"""
                # Botella et al. (2025) — Individual TEM Mitochondrial Volume Density (`n=22`) & Group Performance Summary
                - **Citation:** Botella et al. (2025), *Nature Communications*, 16, 10841 ([`10.1038/s41467-025-66625-8`](https://doi.org/10.1038/s41467-025-66625-8)).
                - **⚠️ Data Hygiene Note:** In `41467_2025_66625_MOESM4_ESM.xlsx`, the authors exported separate GraphPad Prism tables of differing sample sizes (`n=10` MICT TEM MitoVD vs. `n=11` MICT `SupFig5` performance) with no participant ID column linking individuals across sheets, and `SupFig5` reports only relative `% change` without `Pre/Post` absolute values.
                - **Accordingly:**
                  1. **Individual-level `Pre → Post` trajectories (`%` absolute units)** are plotted **strictly for paired `TEM Mitochondrial Volume Density (%)` (`MICT 01–10`, `SIT 01–12`)**, with individual-connecting lines on the overview chart.
                  2. **Unlinked performance outcomes (`20-km Time Trial Power` and `$\\dot{{V}}\\text{{O}}_{{2\\max}}$`)** are shown strictly as **Group Mean $\\pm$ SD**.
                - **Individual TEM MitoVD (`%`) 95% MC CI Coverage:** **`{_pass_all} / {_tot_all}` (`{_pct_all:.0f}%` PASS)**
                """
            ),
            top_overview_row,
            mo.md("## Per-Individual `TEM Mitochondrial Volume Density (%)` (`Pre → Post` in Absolute Units)"),
            mo.ui.tabs(
                {
                    "All Participants (n=22)": mo.vstack(all_grid),
                    "MICT Group (n=10)": mo.vstack(mict_grid),
                    "SIT Group (n=12)": mo.vstack(sit_grid),
                    "Summary Table": mo.ui.table(df_table, selection=None),
                }
            ),
        ]
    )
    return


if __name__ == "__main__":
    app.run()
