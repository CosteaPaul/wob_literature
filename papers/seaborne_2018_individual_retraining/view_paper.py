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
    )

    return (
        alt,
        load_numbers,
        mo,
        np,
        pd,
        simulate_all_individuals,
    )


@app.cell(hide_code=True)
def _(load_numbers, pd, simulate_all_individuals):
    data = load_numbers()
    ind_runs = simulate_all_individuals(data, mc_samples=150, seed=42)

    timepoints_meta = [
        {"tp": "Baseline (Wk 0)", "week": 0.0, "phase_idx": None, "lbm_field": "lbm_base", "ivc_field": "ivc_base"},
        {"tp": "7-wk Loading", "week": 7.0, "phase_idx": 0, "lbm_field": "lbm_train", "ivc_field": "ivc_train"},
        {"tp": "7-wk Unloading", "week": 14.0, "phase_idx": 1, "lbm_field": "lbm_detrain", "ivc_field": "ivc_detrain"},
        {"tp": "7-wk Reloading", "week": 21.0, "phase_idx": 2, "lbm_field": "lbm_retrain", "ivc_field": "ivc_retrain"},
    ]

    metrics_meta = [
        {
            "key": "lbm",
            "title": "Lower-Limb Lean Mass (DXA)",
            "unit": "kg",
            "base_field": "lbm_base",
            "tp_fields": ["lbm_base", "lbm_train", "lbm_detrain", "lbm_retrain"],
            "model_key": "M_legs_A_CSA_total",
            "meas_cv": 0.018,  # Standard regional lower-limb DXA lean mass CV (~1.8%, 95% error = +/- 3.5%)
            "meas_label": "DXA 95% Meas. Error (±3.5%)",
        },
        {
            "key": "ivc",
            "title": "Quadriceps Isometric MVC Torque",
            "unit": "N·m",
            "base_field": "ivc_base",
            "tp_fields": ["ivc_base", "ivc_train", "ivc_detrain", "ivc_retrain"],
            "model_key": "legs_Strength_1RM",
            "meas_cv": 0.045,  # Standard Biodex isometric MVC test-retest CV (~4.5%, 95% error = +/- 8.8%)
            "meas_label": "Biodex 95% Meas. Error (±8.8%)",
        },
    ]

    _rows_points = []
    _rows_fold = []
    _rows_table = []

    for _item in ind_runs:
        _subj = _item["subj"]
        _sim = _item["sim"]
        _snaps = _sim["phase_snapshots"]
        _mc_phases = _sim["mc_phase_fold_ci"]
        _init_s = _sim["initial_state"]
        _sid = _subj["id"]

        _tbl_row = {
            "Participant": _sid,
            "Age": _subj["age"],
            "Mass (kg)": _subj["mass_kg"],
            "Base Torque/LBM (N·m/kg)": round(float(_subj["ivc_base"]) / float(_subj["lbm_base"]), 2),
        }

        for _m in metrics_meta:
            _base_val = float(_subj[_m["base_field"]])
            _mkey = _m["model_key"]
            _base_model = float(_init_s[_mkey])

            for _tp_idx, _tp_info in enumerate(timepoints_meta):
                _tp_label = _tp_info["tp"]
                _wk = _tp_info["week"]
                _p_idx = _tp_info["phase_idx"]
                _field = _m["tp_fields"][_tp_idx]
                _obs_raw = _subj.get(_field)

                if _p_idx is None:
                    _pred_fold = 1.0
                    _ci_lo_fold = 1.0
                    _ci_hi_fold = 1.0
                    _ci68_lo_fold = 1.0
                    _ci68_hi_fold = 1.0
                else:
                    _pred_fold = float(_snaps[_p_idx][_mkey]) / _base_model
                    _mc_p = _mc_phases[_p_idx][_mkey]
                    _ci_lo_fold = float(_mc_p["ci95_lo"])
                    _ci_hi_fold = float(_mc_p["ci95_hi"])
                    _ci68_lo_fold = float(_mc_p["ci68_lo"])
                    _ci68_hi_fold = float(_mc_p["ci68_hi"])

                _pred_val = _base_val * _pred_fold
                _pred_lo = _base_val * _ci_lo_fold
                _pred_hi = _base_val * _ci_hi_fold
                _pred_lo68 = _base_val * _ci68_lo_fold
                _pred_hi68 = _base_val * _ci68_hi_fold

                # If Participant 8 is missing week 21 (Retraining), skip plotting week 21 for them
                if _obs_raw is None:
                    continue

                _obs_val = float(_obs_raw)
                _obs_fold = _obs_val / _base_val
                _meas_95 = 1.96 * float(_m["meas_cv"]) * _obs_val
                _obs_lo = _obs_val - _meas_95
                _obs_hi = _obs_val + _meas_95
                # Check if Observed +/- 95% measurement error overlaps with Model 95% MC CI
                _in_ci = (
                    (_pred_lo <= _obs_hi and _obs_lo <= _pred_hi)
                    if _p_idx is not None
                    else True
                )
                _status_icon = "✅ PASS" if _in_ci else "❌ FAIL"

                if _p_idx is not None:
                    _short_tp = ["Train (Wk 7)", "Detrain (Wk 14)", "Retrain (Wk 21)"][_p_idx]
                    _tbl_row[f"{_m['key'].upper()} {_short_tp} Obs±Meas / Pred"] = (
                        f"{_obs_val:.1f}±{_meas_95:.1f} / {_pred_val:.1f} [{_pred_lo:.1f}, {_pred_hi:.1f}] {_status_icon}"
                    )

                _rows_points.append(
                    {
                        "id": _sid,
                        "age": _subj["age"],
                        "mass_kg": _subj["mass_kg"],
                        "metric_key": _m["key"],
                        "source": "Observed",
                        "timepoint": _tp_label,
                        "week": _wk,
                        "val": _obs_val,
                        "ci_lo": _obs_lo,
                        "ci_hi": _obs_hi,
                        "ci68_lo": _obs_val - float(_m["meas_cv"]) * _obs_val,
                        "ci68_hi": _obs_val + float(_m["meas_cv"]) * _obs_val,
                        "obs_val": _obs_val,
                        "obs_err95": _meas_95,
                        "pred_val": _pred_val,
                        "obs_pct": (_obs_fold - 1.0) * 100.0,
                        "pred_pct": (_pred_fold - 1.0) * 100.0,
                        "ci_status": _status_icon,
                    }
                )
                _rows_points.append(
                    {
                        "id": _sid,
                        "age": _subj["age"],
                        "mass_kg": _subj["mass_kg"],
                        "metric_key": _m["key"],
                        "source": "Model Prediction",
                        "timepoint": _tp_label,
                        "week": _wk,
                        "val": _pred_val,
                        "ci_lo": _pred_lo,
                        "ci_hi": _pred_hi,
                        "ci68_lo": _pred_lo68,
                        "ci68_hi": _pred_hi68,
                        "obs_val": _obs_val,
                        "obs_err95": _meas_95,
                        "pred_val": _pred_val,
                        "obs_pct": (_obs_fold - 1.0) * 100.0,
                        "pred_pct": (_pred_fold - 1.0) * 100.0,
                        "ci_status": _status_icon,
                    }
                )

                _rows_fold.append(
                    {
                        "id": _sid,
                        "metric_key": _m["key"],
                        "source": "Observed",
                        "timepoint": _tp_label,
                        "week": _wk,
                        "pct_change": (_obs_fold - 1.0) * 100.0,
                    }
                )
                _rows_fold.append(
                    {
                        "id": _sid,
                        "metric_key": _m["key"],
                        "source": "Model Prediction",
                        "timepoint": _tp_label,
                        "week": _wk,
                        "pct_change": (_pred_fold - 1.0) * 100.0,
                    }
                )

        _rows_table.append(_tbl_row)

    df_points = pd.DataFrame(_rows_points)
    df_fold = pd.DataFrame(_rows_fold)
    df_table = pd.DataFrame(_rows_table)
    return df_fold, df_points, df_table, metrics_meta


@app.cell(hide_code=True)
def _(alt, df_fold, df_points, metrics_meta, np, pd):
    # 1. Top Summary Row: Cohort Mean +/- 95% CI + Individual % Change Sawtooth across Weeks 0 -> 7 -> 14 -> 21
    #    for Lower-Limb Lean Mass (%) and Isometric MVC Torque (%)
    _cohort_charts = []
    for _m in metrics_meta:
        _m_key = _m["key"]
        _df_f = df_fold[df_fold["metric_key"] == _m_key].copy()

        _sum_rows = []
        for (_wk, _tp, _src), _grp in _df_f.groupby(["week", "timepoint", "source"]):
            _vals = _grp["pct_change"].to_numpy(dtype=float)
            _n = len(_vals)
            _mean = float(np.mean(_vals))
            _se = float(np.std(_vals, ddof=1) / np.sqrt(_n)) if _n > 1 else 0.0
            _ci95 = 2.365 * _se if _n <= 8 else 1.96 * _se
            _sum_rows.append(
                {
                    "week": _wk,
                    "timepoint": _tp,
                    "source": _src,
                    "mean_pct": _mean,
                    "ci_lo": _mean - _ci95,
                    "ci_hi": _mean + _ci95,
                    "n": _n,
                }
            )
        _df_sum = pd.DataFrame(_sum_rows)

        _zero_line = (
            alt.Chart(pd.DataFrame({"y": [0.0]}))
            .mark_rule(strokeDash=[4, 4], color="#888888")
            .encode(y="y:Q")
        )

        # Shaded 95% measurement-error band (+/- 1.96 * CV) around the 0% baseline
        _meas_pct = 1.96 * float(_m["meas_cv"]) * 100.0
        _meas_zero_band = (
            alt.Chart(pd.DataFrame({"week": [0.0, 21.0], "lo": [-_meas_pct, -_meas_pct], "hi": [_meas_pct, _meas_pct]}))
            .mark_area(opacity=0.14, color="#1f77b4")
            .encode(
                x=alt.X("week:Q", axis=alt.Axis(values=[0, 7, 14, 21])),
                y="lo:Q",
                y2="hi:Q",
            )
        )

        _indiv_pts = (
            alt.Chart(_df_f[_df_f["source"] == "Observed"])
            .mark_line(point=alt.OverlayMarkDef(size=45, opacity=0.45), strokeWidth=1.2, opacity=0.32, color="#1f77b4")
            .encode(
                x=alt.X("week:Q", title="Time (Weeks: 0 → 7 Train → 14 Detrain → 21 Retrain)", scale=alt.Scale(domain=[0, 21]), axis=alt.Axis(values=[0, 7, 14, 21])),
                y=alt.Y("pct_change:Q", title=f"% Change in {_m['title']} from Baseline"),
                detail="id:N",
                tooltip=[
                    alt.Tooltip("id:N", title="Participant"),
                    alt.Tooltip("timepoint:N", title="Phase"),
                    alt.Tooltip("pct_change:Q", title="Observed % Change", format="+.2f"),
                ],
            )
        )

        _err_band = (
            alt.Chart(_df_sum)
            .mark_errorbar(ticks=True, thickness=2.2)
            .encode(
                x=alt.X("week:Q", axis=alt.Axis(values=[0, 7, 14, 21])),
                y=alt.Y("ci_lo:Q"),
                y2="ci_hi:Q",
                color=alt.Color(
                    "source:N",
                    scale=alt.Scale(
                        domain=["Observed", "Model Prediction"],
                        range=["#1f77b4", "#ff7f0e"],
                    ),
                    title="Trajectory",
                ),
            )
        )

        _mean_line = (
            alt.Chart(_df_sum)
            .mark_line(point=alt.OverlayMarkDef(size=90, filled=True), strokeWidth=3.0)
            .encode(
                x=alt.X("week:Q", axis=alt.Axis(values=[0, 7, 14, 21])),
                y=alt.Y("mean_pct:Q"),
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
                        range=[[1, 0], [6, 3]],
                    ),
                    title="Trajectory",
                ),
                tooltip=[
                    alt.Tooltip("source:N", title="Source"),
                    alt.Tooltip("timepoint:N", title="Phase"),
                    alt.Tooltip("mean_pct:Q", title="Cohort Mean % Change", format="+.2f"),
                    alt.Tooltip("ci_lo:Q", title="95% CI Low (%)", format="+.2f"),
                    alt.Tooltip("ci_hi:Q", title="95% CI High (%)", format="+.2f"),
                    alt.Tooltip("n:Q", title="N Participants"),
                ],
            )
        )

        _cohort_charts.append(
            alt.layer(_meas_zero_band, _zero_line, _indiv_pts, _err_band, _mean_line).properties(
                width=410,
                height=265,
                title=f"Cohort Sawtooth: {_m['title']} (% Change vs. Base, Blue Band = {_m['meas_label']})",
            )
        )

    cohort_sawtooth_row = alt.hconcat(_cohort_charts[0], _cohort_charts[1], spacing=45)

    # 2. Per-Individual 2-Panel Rows (1 row per participant, showing all 4 timepoints Wk 0 -> 7 -> 14 -> 21):
    #    Left panel: Lower-Limb Lean Mass (kg)
    #    Right panel: Quadriceps Isometric MVC Torque (N*m) (showing Observed, Model CSA scale, and Model 1RM scale)
    _all_ids = list(df_points["id"].unique())
    individual_rows = []

    for _sid in _all_ids:
        _df_s = df_points[df_points["id"] == _sid].copy()
        _age = int(_df_s["age"].iloc[0])
        _mass = float(_df_s["mass_kg"].iloc[0])

        _s_post = _df_s[
            (_df_s["source"] == "Model Prediction") & (_df_s["week"] > 0)
        ]
        _n_tot = len(_s_post)
        _n_pass = int((_s_post["ci_status"] == "✅ PASS").sum())

        _panels = []
        for _m in metrics_meta:
            _m_key = _m["key"]
            _df_sm = _df_s[_df_s["metric_key"] == _m_key].copy()
            _df_sm_obs = _df_sm[_df_sm["source"] == "Observed"].copy()
            _df_sm_csa = _df_sm[_df_sm["source"] == "Model Prediction"].copy()
            _df_sm_csa_post = _df_sm_csa[_df_sm_csa["week"] > 0].copy()
            _m_pass = int((_df_sm_csa_post["ci_status"] == "✅ PASS").sum())
            _m_tot = len(_df_sm_csa_post)

            _y_min = float(min(_df_sm["ci_lo"].min(), _df_sm_csa["ci_lo"].min()))
            _y_max = float(max(_df_sm["ci_hi"].max(), _df_sm_csa["ci_hi"].max()))
            _y_pad = max((_y_max - _y_min) * 0.14, _y_min * 0.015)
            _y_dom = [_y_min - _y_pad, _y_max + _y_pad]

            _obs_band = (
                alt.Chart(_df_sm_obs)
                .mark_area(opacity=0.16, color="#1f77b4")
                .encode(
                    x=alt.X("week:Q", axis=alt.Axis(values=[0, 7, 14, 21])),
                    y=alt.Y("ci_lo:Q", scale=alt.Scale(domain=_y_dom)),
                    y2="ci_hi:Q",
                )
            )

            _obs_err = (
                alt.Chart(_df_sm_obs)
                .mark_errorbar(ticks=True, thickness=1.8, color="#1f77b4", opacity=0.8)
                .encode(
                    x=alt.X("week:Q", axis=alt.Axis(values=[0, 7, 14, 21])),
                    y=alt.Y("ci_lo:Q", scale=alt.Scale(domain=_y_dom)),
                    y2="ci_hi:Q",
                    tooltip=[
                        alt.Tooltip("id:N", title="Participant"),
                        alt.Tooltip("timepoint:N", title="Phase"),
                        alt.Tooltip("obs_val:Q", title=f"Observed ({_m['unit']})", format=".2f"),
                        alt.Tooltip("obs_err95:Q", title=f"95% Meas. Error (±{_m['unit']})", format=".2f"),
                        alt.Tooltip("ci_lo:Q", title="Obs - 95% Meas. Error", format=".2f"),
                        alt.Tooltip("ci_hi:Q", title="Obs + 95% Meas. Error", format=".2f"),
                    ],
                )
            )

            _band = (
                alt.Chart(_df_sm_csa)
                .mark_area(opacity=0.20, color="#ff7f0e")
                .encode(
                    x=alt.X(
                        "week:Q",
                        title=f"Weeks (0→7 Train, 7→14 Detrain, 14→21 Retrain) — Overlap Pass: {_m_pass}/{_m_tot}",
                        scale=alt.Scale(domain=[0, 21]),
                        axis=alt.Axis(values=[0, 7, 14, 21]),
                    ),
                    y=alt.Y("ci_lo:Q", title=f"{_m['title']} ({_m['unit']})", scale=alt.Scale(domain=_y_dom)),
                    y2="ci_hi:Q",
                )
            )

            _err = (
                alt.Chart(_df_sm_csa_post)
                .mark_errorbar(ticks=True, thickness=2.0, color="#ff7f0e")
                .encode(
                    x=alt.X("week:Q", axis=alt.Axis(values=[0, 7, 14, 21])),
                    y=alt.Y("ci_lo:Q", scale=alt.Scale(domain=_y_dom)),
                    y2="ci_hi:Q",
                    tooltip=[
                        alt.Tooltip("id:N", title="Participant"),
                        alt.Tooltip("timepoint:N", title="Phase"),
                        alt.Tooltip("obs_val:Q", title=f"Observed ({_m['unit']})", format=".2f"),
                        alt.Tooltip("pred_val:Q", title=f"Model Pred ({_m['unit']})", format=".2f"),
                        alt.Tooltip("ci_lo:Q", title="MC 95% CI Low", format=".2f"),
                        alt.Tooltip("ci_hi:Q", title="MC 95% CI High", format=".2f"),
                        alt.Tooltip("ci_status:N", title="95% CI Overlap"),
                    ],
                )
            )

            _src_dom = ["Observed", "Model Prediction"]
            _src_rng = ["#1f77b4", "#ff7f0e"]
            _dash_rng = [[1, 0], [5, 3]]

            _lines = (
                alt.Chart(_df_sm)
                .mark_line(point=alt.OverlayMarkDef(size=70, filled=True), strokeWidth=2.5)
                .encode(
                    x=alt.X("week:Q", axis=alt.Axis(values=[0, 7, 14, 21])),
                    y=alt.Y("val:Q", scale=alt.Scale(domain=_y_dom)),
                    color=alt.Color(
                        "source:N",
                        scale=alt.Scale(domain=_src_dom, range=_src_rng),
                        title="Trajectory",
                    ),
                    strokeDash=alt.StrokeDash(
                        "source:N",
                        scale=alt.Scale(domain=_src_dom, range=_dash_rng),
                        title="Trajectory",
                    ),
                    tooltip=[
                        alt.Tooltip("id:N", title="Participant"),
                        alt.Tooltip("source:N", title="Trajectory"),
                        alt.Tooltip("timepoint:N", title="Phase"),
                        alt.Tooltip("val:Q", title=f"Value ({_m['unit']})", format=".2f"),
                        alt.Tooltip("obs_pct:Q", title="Obs % vs Base", format="+.1f"),
                        alt.Tooltip("pred_pct:Q", title="Pred % vs Base", format="+.1f"),
                        alt.Tooltip("ci_status:N", title="95% CI Overlap"),
                    ],
                )
            )

            _panels.append(
                alt.layer(_obs_band, _obs_err, _band, _err, _lines).properties(
                    width=360,
                    height=210,
                    title=f"{_m['title']} ({_m['unit']}) — Blue Band: {_m['meas_label']}",
                )
            )

        _row_chart = (
            alt.hconcat(_panels[0], _panels[1], spacing=35)
            .resolve_scale(y="independent", color="independent", strokeDash="independent")
            .properties(
                title=f"{_sid} (Age {_age} yr, Mass {_mass:.1f} kg) — 95% MC CI Pass Across Phases: {_n_pass}/{_n_tot}"
            )
        )
        individual_rows.append(_row_chart)

    return cohort_sawtooth_row, individual_rows


@app.cell(hide_code=True)
def _(cohort_sawtooth_row, df_points, df_table, individual_rows, mo):
    _csa_post = df_points[
        (df_points["source"] == "Model Prediction") & (df_points["week"] > 0)
    ]
    _lbm_post = _csa_post[_csa_post["metric_key"] == "lbm"]
    _ivc_post = _csa_post[_csa_post["metric_key"] == "ivc"]

    _lbm_pass = int((_lbm_post["ci_status"] == "✅ PASS").sum())
    _lbm_tot = len(_lbm_post)
    _ivc_pass = int((_ivc_post["ci_status"] == "✅ PASS").sum())
    _ivc_tot = len(_ivc_post)

    mo.vstack(
        [
            mo.md(
                f"""
                # Seaborne et al. (2018) — 21-Week Loading (7 wk) → Unloading (7 wk) → Reloading (7 wk) (`n = 8`)
                - **Data Source:** Table 2 of Seaborne et al. (2018) (*Scientific Data*, `10.1038/sdata.2018.213`), reporting 4 serial measurements per participant (`Baseline Wk 0` $\\to$ `Loading Wk 7` $\\to$ `Unloading Wk 14` $\\to$ `Reloading Wk 21`):
                  1. **Lower-Limb Lean Mass (`kg`, DXA)** — compared against `M_legs_A_CSA_total`
                  2. **Quadriceps Isometric MVC Torque (`N·m`, Biodex Dynamometer)** — compared against `legs_Strength_1RM` (`M_legs_A_CSA_total × Neural_drive`)
                - **Solid Blue (`──` + shaded blue measurement-error band & error bars):** `Observed` values from Table 2 with **95% measurement error** (`±3.5%` / `±0.6–0.9 kg` for regional lower-limb DXA lean mass at `CV = 1.8%`, and `±8.8%` for Biodex isometric MVC at `CV = 4.5%`).
                - **Dashed Orange (`--` + shaded orange 95% MC CI):** `Model Prediction`.
                - **Individual Phase-Point 95% CI Overlap Coverage (`Wk 7, 14, 21`):**
                  - **Lower-Limb Lean Mass (with ±3.5% DXA measurement error):** **`{_lbm_pass} / {_lbm_tot}` (`{_lbm_pass / _lbm_tot * 100:.0f}%` PASS)**
                  - **Quadriceps Isometric MVC Torque (with ±8.8% Biodex measurement error):** **`{_ivc_pass} / {_ivc_tot}` (`{_ivc_pass / _ivc_tot * 100:.0f}%` PASS)**
                """
            ),
            cohort_sawtooth_row,
            mo.md("## Per-Individual 21-Week Trajectories (`Participant 1` – `Participant 8`)"),
            mo.ui.tabs(
                {
                    "Individual Panels (n=8)": mo.vstack(individual_rows),
                    "Summary Table": mo.ui.table(df_table, selection=None),
                }
            ),
        ]
    )
    return


if __name__ == "__main__":
    app.run()
