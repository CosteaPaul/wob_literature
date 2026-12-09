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
    ind_runs = simulate_all_individuals(
        data, include_unbiopsied=True, mc_samples=150, seed=42
    )

    # Panels from Moesgaard et al. (2026):
    # - Figure 1B: Leg Lean Mass (kg) across all 24 participants (12 F, 12 M)
    # - Figure 1C: 1RM Leg Press (kg) across all 24 participants (12 F, 12 M)
    # - Supplementary Fig 1: Type I (MHC-I) and Type II (MHC-II) fiber CSA (um^2) across 23 biopsied participants
    metrics_meta = [
        {
            "key": "lbm_legs",
            "panel": "Figure 1B",
            "title": "Leg Lean Mass",
            "unit": "kg",
            "pre_field": "lbm_legs_pre",
            "post_field": "lbm_legs_post",
            "model_fold_key": "WholeBody_FFM_scale",
            "csa_fold_key": "M_legs_A_CSA_total",
        },
        {
            "key": "lp_1rm",
            "panel": "Figure 1C",
            "title": "1RM Leg Press",
            "unit": "kg",
            "pre_field": "lp_1rm_pre",
            "post_field": "lp_1rm_post",
            "model_fold_key": "legs_Strength_1RM",
            "csa_fold_key": None,
        },
        {
            "key": "csa_mhc1",
            "panel": "Supp Fig 1",
            "title": "Type I (MHC-I) Fiber CSA",
            "unit": "μm²",
            "pre_field": "csa_mhc1_pre",
            "post_field": "csa_mhc1_post",
            "model_fold_key": "M_legs_Slow_A_CSA",
            "csa_fold_key": None,
        },
        {
            "key": "csa_mhc2",
            "panel": "Supp Fig 1",
            "title": "Type II (MHC-II) Fiber CSA",
            "unit": "μm²",
            "pre_field": "csa_mhc2_pre",
            "post_field": "csa_mhc2_post",
            "model_fold_key": "M_legs_Fast_A_CSA",
            "csa_fold_key": None,
        },
    ]

    _rows_paired = []
    _rows_delta = []
    _rows_table = []

    for _item in ind_runs:
        _subj = _item["subj"]
        _sim = _item["sim"]
        _sid = f"S{_subj['id']:02d}"
        _sex_label = "Female" if _subj["sex"] == "F" else "Male"

        _tbl_row = {
            "ID": _sid,
            "Sex": _sex_label,
            "Type I %": round(float(_subj["alpha_slow_pre"]) * 100.0, 1),
            "Pre 1RM/LBM (kg/kg)": round(float(_subj["lp_1rm_pre"]) / float(_subj["lbm_legs_pre"]), 2),
            "VO₂max (mL/kg/min)": round(float(_subj["vo2max_kg"]), 1),
        }

        for _m in metrics_meta:
            _pre_val = _subj.get(_m["pre_field"])
            _post_val = _subj.get(_m["post_field"])
            _mkey = _m["model_fold_key"]
            _pred_fold = float(_sim["fold_changes"][_mkey])
            _mc_stats = _sim["mc_fold_ci"][_mkey]

            if _pre_val is not None and _post_val is not None:
                _pre_f = float(_pre_val)
                _post_f = float(_post_val)
                _pred_post_f = _pre_f * _pred_fold
                _pred_lo = _pre_f * float(_mc_stats["ci95_lo"])
                _pred_hi = _pre_f * float(_mc_stats["ci95_hi"])
                _pred_lo68 = _pre_f * float(_mc_stats["ci68_lo"])
                _pred_hi68 = _pre_f * float(_mc_stats["ci68_hi"])

                _in_ci = _pred_lo <= _post_f <= _pred_hi
                _status_icon = "✅ PASS" if _in_ci else "❌ FAIL"

                _obs_delta = _post_f - _pre_f
                _pred_delta = _pred_post_f - _pre_f
                _pred_delta_lo = _pred_lo - _pre_f
                _pred_delta_hi = _pred_hi - _pre_f

                _tbl_row[f"{_m['title']} Pre"] = round(_pre_f, 1)
                _tbl_row[f"{_m['title']} Obs Post"] = round(_post_f, 1)
                _tbl_row[f"{_m['title']} Pred [95% MC CI]"] = (
                    f"{_pred_post_f:.1f} [{_pred_lo:.1f}, {_pred_hi:.1f}] {_status_icon}"
                )

                # Observed Pre -> Post
                for _tp, _val, _lo, _hi in [
                    ("Pre", _pre_f, _pre_f, _pre_f),
                    ("Post", _post_f, _post_f, _post_f),
                ]:
                    _rows_paired.append(
                        {
                            "id": _sid,
                            "sex": _sex_label,
                            "alpha_slow": float(_subj["alpha_slow_pre"]),
                            "pre_1rm_lbm": float(_subj["lp_1rm_pre"]) / float(_subj["lbm_legs_pre"]),
                            "metric_key": _m["key"],
                            "source": "Observed",
                            "id_source": f"{_sid}_obs",
                            "timepoint": _tp,
                            "val": _val,
                            "ci_lo": _lo,
                            "ci_hi": _hi,
                            "ci68_lo": _lo,
                            "ci68_hi": _hi,
                            "obs_pre": _pre_f,
                            "obs_post": _post_f,
                            "pred_post": _pred_post_f,
                            "obs_delta": _obs_delta,
                            "pred_delta": _pred_delta,
                            "ci_status": _status_icon,
                        }
                    )

                # Model Predicted Pre -> Post
                for _tp, _val, _lo, _hi, _lo68, _hi68 in [
                    ("Pre", _pre_f, _pre_f, _pre_f, _pre_f, _pre_f),
                    ("Post", _pred_post_f, _pred_lo, _pred_hi, _pred_lo68, _pred_hi68),
                ]:
                    _rows_paired.append(
                        {
                            "id": _sid,
                            "sex": _sex_label,
                            "alpha_slow": float(_subj["alpha_slow_pre"]),
                            "pre_1rm_lbm": float(_subj["lp_1rm_pre"]) / float(_subj["lbm_legs_pre"]),
                            "metric_key": _m["key"],
                            "source": "Model Prediction",
                            "id_source": f"{_sid}_pred",
                            "timepoint": _tp,
                            "val": _val,
                            "ci_lo": _lo,
                            "ci_hi": _hi,
                            "ci68_lo": _lo68,
                            "ci68_hi": _hi68,
                            "obs_pre": _pre_f,
                            "obs_post": _post_f,
                            "pred_post": _pred_post_f,
                            "obs_delta": _obs_delta,
                            "pred_delta": _pred_delta,
                            "ci_status": _status_icon,
                        }
                    )

                # If this is Figure 1B (lbm_legs), also record what scaling by direct myofibrillar CSA (M_legs_A_CSA_total) predicts
                if _m.get("csa_fold_key"):
                    _csa_key = _m["csa_fold_key"]
                    _csa_fold = float(_sim["fold_changes"][_csa_key])
                    _csa_mc = _sim["mc_fold_ci"][_csa_key]
                    _csa_post = _pre_f * _csa_fold
                    _csa_lo = _pre_f * float(_csa_mc["ci95_lo"])
                    _csa_hi = _pre_f * float(_csa_mc["ci95_hi"])
                    _rows_delta.append(
                        {
                            "id": _sid,
                            "sex": _sex_label,
                            "metric_key": _m["key"],
                            "source": "Model (Raw Fiber CSA Scale)",
                            "delta": _csa_post - _pre_f,
                            "delta_lo": _csa_lo - _pre_f,
                            "delta_hi": _csa_hi - _pre_f,
                            "obs_pre": _pre_f,
                            "obs_post": _post_f,
                            "pred_post": _csa_post,
                        }
                    )

                _rows_delta.append(
                    {
                        "id": _sid,
                        "sex": _sex_label,
                        "metric_key": _m["key"],
                        "source": "Observed (Paper)",
                        "delta": _obs_delta,
                        "delta_lo": _obs_delta,
                        "delta_hi": _obs_delta,
                        "obs_pre": _pre_f,
                        "obs_post": _post_f,
                        "pred_post": _pred_post_f,
                    }
                )
                _rows_delta.append(
                    {
                        "id": _sid,
                        "sex": _sex_label,
                        "metric_key": _m["key"],
                        "source": "Model Prediction",
                        "delta": _pred_delta,
                        "delta_lo": _pred_delta_lo,
                        "delta_hi": _pred_delta_hi,
                        "obs_pre": _pre_f,
                        "obs_post": _post_f,
                        "pred_post": _pred_post_f,
                    }
                )

        _rows_table.append(_tbl_row)

    df_paired = pd.DataFrame(_rows_paired)
    df_delta = pd.DataFrame(_rows_delta)
    df_table = pd.DataFrame(_rows_table)
    return df_delta, df_paired, df_table, metrics_meta


@app.cell(hide_code=True)
def _(alt, df_delta, df_paired, metrics_meta, np, pd):
    # 1. Reproduce Moesgaard et al. (2026) Figure 1B & Figure 1C directly:
    #    Change (Delta Post - Pre) with Group Mean + 95% CI and individual points by Sex (Female vs Male),
    #    comparing Observed (Paper) vs Model Prediction (and Raw Fiber CSA Scale for Fig 1B).
    _delta_charts = []
    for _m in metrics_meta[:2]:
        _m_key = _m["key"]
        _df_d = df_delta[df_delta["metric_key"] == _m_key].copy()

        _summary_rows = []
        for (_sx, _src), _grp_df in _df_d.groupby(["sex", "source"]):
            _vals = _grp_df["delta"].to_numpy(dtype=float)
            _n = len(_vals)
            _mean = float(np.mean(_vals))
            _se = float(np.std(_vals, ddof=1) / np.sqrt(_n)) if _n > 1 else 0.0
            _ci95 = 2.201 * _se if _n == 12 else 1.96 * _se
            _summary_rows.append(
                {
                    "sex": _sx,
                    "source": _src,
                    "mean_delta": _mean,
                    "ci_lo": _mean - _ci95,
                    "ci_hi": _mean + _ci95,
                    "n": _n,
                }
            )
        _df_sum = pd.DataFrame(_summary_rows)

        _src_domain = (
            ["Observed (Paper)", "Model Prediction", "Model (Raw Fiber CSA Scale)"]
            if _m_key == "lbm_legs"
            else ["Observed (Paper)", "Model Prediction"]
        )
        _src_colors = (
            ["#1f77b4", "#ff7f0e", "#d62728"]
            if _m_key == "lbm_legs"
            else ["#1f77b4", "#ff7f0e"]
        )

        _sex_delta_subcharts = []
        for _sx in ["Female", "Male"]:
            _df_d_sx = _df_d[_df_d["sex"] == _sx].copy()
            _df_sum_sx = _df_sum[_df_sum["sex"] == _sx].copy()
            _n_sx = len(_df_d_sx[_df_d_sx["source"] == "Observed (Paper)"])

            _pair_lines = (
                alt.Chart(_df_d_sx)
                .mark_line(strokeWidth=1.2, opacity=0.35, color="#666666")
                .encode(
                    x=alt.X(
                        "source:N",
                        sort=_src_domain,
                        title=f"{_sx} (n={_n_sx})",
                        axis=alt.Axis(labelAngle=-18, labelLimit=180, titleFontWeight="bold"),
                    ),
                    y=alt.Y(
                        "delta:Q",
                        title=f"Δ {_m['title']} ({_m['unit']})" if _sx == "Female" else None,
                    ),
                    detail="id:N",
                )
            )

            _pts = (
                alt.Chart(_df_d_sx)
                .mark_circle(size=65, opacity=0.80)
                .encode(
                    x=alt.X(
                        "source:N",
                        sort=_src_domain,
                        title=f"{_sx} (n={_n_sx})",
                        axis=alt.Axis(labelAngle=-18, labelLimit=180, titleFontWeight="bold"),
                    ),
                    y=alt.Y(
                        "delta:Q",
                        title=f"Δ {_m['title']} ({_m['unit']})" if _sx == "Female" else None,
                    ),
                    color=alt.Color(
                        "source:N",
                        sort=_src_domain,
                        scale=alt.Scale(domain=_src_domain, range=_src_colors),
                        title="Dataset / Model",
                    ),
                    tooltip=[
                        alt.Tooltip("id:N", title="Participant"),
                        alt.Tooltip("sex:N", title="Sex"),
                        alt.Tooltip("source:N", title="Source"),
                        alt.Tooltip("obs_pre:Q", title=f"Pre ({_m['unit']})", format=".1f"),
                        alt.Tooltip("obs_post:Q", title=f"Obs Post ({_m['unit']})", format=".1f"),
                        alt.Tooltip("pred_post:Q", title=f"Pred Post ({_m['unit']})", format=".1f"),
                        alt.Tooltip("delta:Q", title=f"Δ Change ({_m['unit']})", format="+.2f"),
                    ],
                )
            )

            _err = (
                alt.Chart(_df_sum_sx)
                .mark_errorbar(ticks=True, thickness=2.2, color="#111111")
                .encode(
                    x=alt.X("source:N", sort=_src_domain),
                    y=alt.Y("ci_lo:Q"),
                    y2="ci_hi:Q",
                )
            )

            _mean_ticks = (
                alt.Chart(_df_sum_sx)
                .mark_point(shape="diamond", size=120, filled=True, color="#111111")
                .encode(
                    x=alt.X("source:N", sort=_src_domain),
                    y=alt.Y("mean_delta:Q"),
                    tooltip=[
                        alt.Tooltip("sex:N", title="Sex"),
                        alt.Tooltip("source:N", title="Source"),
                        alt.Tooltip("mean_delta:Q", title=f"Mean Δ ({_m['unit']})", format="+.2f"),
                        alt.Tooltip("ci_lo:Q", title="95% CI Low", format="+.2f"),
                        alt.Tooltip("ci_hi:Q", title="95% CI High", format="+.2f"),
                    ],
                )
            )

            _zero_rule = (
                alt.Chart(pd.DataFrame({"y": [0.0]}))
                .mark_rule(strokeDash=[4, 4], color="#888888")
                .encode(y="y:Q")
            )

            _sex_delta_subcharts.append(
                alt.layer(_zero_rule, _pair_lines, _pts, _err, _mean_ticks).properties(width=185, height=260)
            )

        _combined_delta = (
            alt.hconcat(*_sex_delta_subcharts, spacing=16)
            .resolve_scale(y="shared")
            .properties(
                title=f"{_m['panel']}: Δ {_m['title']} ({_m['unit']}) — Females (n=12) vs Males (n=12)"
            )
        )
        _delta_charts.append(_combined_delta)

    fig1bc_delta_row = alt.hconcat(_delta_charts[0], _delta_charts[1], spacing=45).resolve_scale(
        color="independent", y="independent"
    )

    # 2. Build one dedicated multi-measurement row per individual (24 individuals total):
    #    Each individual gets their own 4-panel row showing all 4 measurements side-by-side:
    #    [Leg Lean Mass (kg) | 1RM Leg Press (kg) | Type I (MHC-I) CSA (um^2) | Type II (MHC-II) CSA (um^2)]
    #    with Observed (solid blue) vs Model Prediction + 95% MC CI fan/errorbar (dashed orange).
    _all_ids = list(df_paired["id"].unique())
    individual_cards = []

    for _sid in _all_ids:
        _df_subj = df_paired[df_paired["id"] == _sid].copy()
        _sx = str(_df_subj["sex"].iloc[0])
        _alpha = float(_df_subj["alpha_slow"].iloc[0]) * 100.0
        _pre_spec_str = float(_df_subj["pre_1rm_lbm"].iloc[0])
        _subj_post = _df_subj[
            (_df_subj["source"] == "Model Prediction") & (_df_subj["timepoint"] == "Post")
        ]
        _n_m = len(_subj_post)
        _n_pass = int((_subj_post["ci_status"] == "✅ PASS").sum())

        _metric_subcharts = []
        for _m in metrics_meta:
            _m_key = _m["key"]
            _df_sm = _df_subj[_df_subj["metric_key"] == _m_key].copy()

            if _df_sm.empty:
                _empty_df = pd.DataFrame({"text": ["No Biopsy Data"]})
                _empty_chart = (
                    alt.Chart(_empty_df)
                    .mark_text(fontSize=12, color="#888888")
                    .encode(text="text:N")
                    .properties(
                        width=185,
                        height=175,
                        title=f"{_m['title']} ({_m['unit']}): N/A",
                    )
                )
                _metric_subcharts.append(_empty_chart)
                continue

            _df_sm_pred_band = _df_sm[_df_sm["source"] == "Model Prediction"].copy()
            _df_sm_pred_post = _df_sm[
                (_df_sm["source"] == "Model Prediction") & (_df_sm["timepoint"] == "Post")
            ].copy()

            _obs_pre = float(_df_sm_pred_post["obs_pre"].iloc[0])
            _obs_post = float(_df_sm_pred_post["obs_post"].iloc[0])
            _pred_post = float(_df_sm_pred_post["pred_post"].iloc[0])
            _ci_lo = float(_df_sm_pred_post["ci_lo"].iloc[0])
            _ci_hi = float(_df_sm_pred_post["ci_hi"].iloc[0])
            _status = str(_df_sm_pred_post["ci_status"].iloc[0])

            _obs_pct = (_obs_post / _obs_pre - 1.0) * 100.0
            _pred_pct = (_pred_post / _obs_pre - 1.0) * 100.0

            # Compute padded y-domain so Pre, Obs Post, and 95% CI band are clearly visible
            _y_min = min(_obs_pre, _obs_post, _ci_lo)
            _y_max = max(_obs_pre, _obs_post, _ci_hi)
            _y_pad = max((_y_max - _y_min) * 0.18, _obs_pre * 0.015)
            _y_domain = [_y_min - _y_pad, _y_max + _y_pad]

            _band = (
                alt.Chart(_df_sm_pred_band)
                .mark_area(opacity=0.22, color="#ff7f0e")
                .encode(
                    x=alt.X(
                        "timepoint:N",
                        sort=["Pre", "Post"],
                        title=f"Obs {_obs_pct:+.1f}% | Pred {_pred_pct:+.1f}% ({_status})",
                        axis=alt.Axis(labelAngle=0, titleFontSize=10, titleFontWeight="normal"),
                    ),
                    y=alt.Y(
                        "ci_lo:Q",
                        title=f"{_m['unit']}",
                        scale=alt.Scale(domain=_y_domain),
                    ),
                    y2="ci_hi:Q",
                )
            )

            _errbar = (
                alt.Chart(_df_sm_pred_post)
                .mark_errorbar(ticks=True, thickness=2.2, color="#ff7f0e")
                .encode(
                    x=alt.X("timepoint:N", sort=["Pre", "Post"]),
                    y=alt.Y("ci_lo:Q", scale=alt.Scale(domain=_y_domain)),
                    y2="ci_hi:Q",
                    tooltip=[
                        alt.Tooltip("id:N", title="Participant"),
                        alt.Tooltip("obs_pre:Q", title=f"Pre ({_m['unit']})", format=".1f"),
                        alt.Tooltip("obs_post:Q", title=f"Observed Post ({_m['unit']})", format=".1f"),
                        alt.Tooltip("pred_post:Q", title=f"Model Post ({_m['unit']})", format=".1f"),
                        alt.Tooltip("ci68_lo:Q", title="MC 68% CI Low", format=".1f"),
                        alt.Tooltip("ci68_hi:Q", title="MC 68% CI High", format=".1f"),
                        alt.Tooltip("ci_lo:Q", title="MC 95% CI Low", format=".1f"),
                        alt.Tooltip("ci_hi:Q", title="MC 95% CI High", format=".1f"),
                        alt.Tooltip("ci_status:N", title="95% CI Check"),
                    ],
                )
            )

            _lines = (
                alt.Chart(_df_sm)
                .mark_line(point=alt.OverlayMarkDef(size=70, filled=True), strokeWidth=2.5)
                .encode(
                    x=alt.X("timepoint:N", sort=["Pre", "Post"]),
                    y=alt.Y("val:Q", scale=alt.Scale(domain=_y_domain)),
                    color=alt.Color(
                        "source:N",
                        title="Trajectory",
                        scale=alt.Scale(
                            domain=["Observed", "Model Prediction"],
                            range=["#1f77b4", "#ff7f0e"],
                        ),
                    ),
                    strokeDash=alt.StrokeDash(
                        "source:N",
                        title="Trajectory",
                        scale=alt.Scale(
                            domain=["Observed", "Model Prediction"],
                            range=[[1, 0], [5, 3]],
                        ),
                    ),
                    tooltip=[
                        alt.Tooltip("id:N", title="Participant"),
                        alt.Tooltip("source:N", title="Trajectory"),
                        alt.Tooltip("timepoint:N", title="Timepoint"),
                        alt.Tooltip("val:Q", title=f"Value ({_m['unit']})", format=".1f"),
                        alt.Tooltip("obs_pre:Q", title="Pre", format=".1f"),
                        alt.Tooltip("obs_post:Q", title="Observed Post", format=".1f"),
                        alt.Tooltip("pred_post:Q", title="Model Post", format=".1f"),
                        alt.Tooltip("ci_lo:Q", title="MC 95% CI Low", format=".1f"),
                        alt.Tooltip("ci_hi:Q", title="MC 95% CI High", format=".1f"),
                        alt.Tooltip("ci_status:N", title="95% CI Check"),
                    ],
                )
            )

            _sub = alt.layer(_band, _errbar, _lines).properties(
                width=185,
                height=175,
                title=f"{_m['title']} ({_m['unit']})",
            )
            _metric_subcharts.append(_sub)

        _subj_row_chart = (
            alt.hconcat(*_metric_subcharts, spacing=22)
            .resolve_scale(y="independent")
            .properties(
                title=(
                    f"Participant {_sid} ({_sx}, Type I = {_alpha:.1f}%, "
                    f"Pre 1RM/LBM = {_pre_spec_str:.2f} kg/kg) — 95% MC CI Pass: {_n_pass}/{_n_m}"
                )
            )
        )
        individual_cards.append(
            {
                "id": _sid,
                "sex": _sx,
                "n_pass": _n_pass,
                "n_m": _n_m,
                "chart": _subj_row_chart,
            }
        )

    return fig1bc_delta_row, individual_cards


@app.cell(hide_code=True)
def _(df_paired, df_table, fig1bc_delta_row, individual_cards, mo):
    _post_pred_1bc = df_paired[
        (df_paired["source"] == "Model Prediction")
        & (df_paired["timepoint"] == "Post")
        & (df_paired["metric_key"].isin(["lbm_legs", "lp_1rm"]))
    ]
    _tot_1bc = len(_post_pred_1bc)
    _pass_1bc = int((_post_pred_1bc["ci_status"] == "✅ PASS").sum())
    _pct_1bc = (_pass_1bc / _tot_1bc * 100.0) if _tot_1bc > 0 else 0.0

    _post_pred_all = df_paired[
        (df_paired["source"] == "Model Prediction")
        & (df_paired["timepoint"] == "Post")
    ]
    _tot_all = len(_post_pred_all)
    _pass_all = int((_post_pred_all["ci_status"] == "✅ PASS").sum())
    _pct_all = (_pass_all / _tot_all * 100.0) if _tot_all > 0 else 0.0

    _female_charts = [c["chart"] for c in individual_cards if c["sex"] == "Female"]
    _male_charts = [c["chart"] for c in individual_cards if c["sex"] == "Male"]

    mo.vstack(
        [
            mo.md(
                f"""
                # Moesgaard et al. (2026) — Figure 1B & 1C + Per-Individual All-Measurement Panels (`n = 24`)
                - **Protocol:** 8 weeks ($3\\times/\\text{{wk}}$) of supervised knee-extensor resistance training (`leg press` + `leg extension`, 3 sets of 8–12 RM to momentary failure).
                - **Top Row (`Figure 1B` & `Figure 1C` $\\Delta$ Change):** Reproduces Figure 1B ($\\Delta$ Leg Lean Mass in $\\text{{kg}}$) and Figure 1C ($\\Delta$ 1RM Leg Press in $\\text{{kg}}$) by sex (mean diamond $\\pm$ 95% CI + individual points).
                - **Per-Individual Panels Below:** One dedicated 4-panel row per participant (`Leg Lean Mass`, `1RM Leg Press`, `Type I MHC-I CSA`, `Type II MHC-II CSA`) comparing **Observed (`──` solid blue)** vs. **Model Prediction + 95% MC CI (`--` dashed orange + shaded fan)**.
                - **Individual 95% MC CI Coverage:**
                  - **Figure 1B & 1C (`Leg Lean Mass` + `1RM Leg Press`):** **`{_pass_1bc} / {_tot_1bc}` (`{_pct_1bc:.0f}%` PASS)**
                  - **All 4 Measurements (`Leg Lean Mass`, `1RM Leg Press`, `MHC-I CSA`, `MHC-II CSA`):** **`{_pass_all} / {_tot_all}` (`{_pct_all:.0f}%` PASS)**
                """
            ),
            fig1bc_delta_row,
            mo.md("## Per-Individual Panels (All 4 Measurements per Participant)"),
            mo.ui.tabs(
                {
                    "All Participants (n=24)": mo.vstack([c["chart"] for c in individual_cards]),
                    "Females (n=12)": mo.vstack(_female_charts),
                    "Males (n=12)": mo.vstack(_male_charts),
                    "Summary Table": mo.ui.table(df_table, selection=None),
                }
            ),
        ]
    )
    return


if __name__ == "__main__":
    app.run()
