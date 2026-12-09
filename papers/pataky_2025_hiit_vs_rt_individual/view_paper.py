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
        pd,
        simulate_all_individuals,
    )


@app.cell(hide_code=True)
def _(load_numbers, pd, simulate_all_individuals):
    data = load_numbers()
    ind_runs = simulate_all_individuals(
        data, include_questionable=False, mc_samples=150, seed=42
    )

    # 4 Panel B metrics from Pataky et al. (2025) Figure 2B in absolute physical units
    metrics_meta = [
        {
            "key": "vo2peak",
            "title": "VO₂peak",
            "unit": "mL·kg⁻¹·min⁻¹",
            "pre_field": "vo2peak_pre",
            "post_field": "vo2peak_post",
            "model_fold_key": "VO2_max_scale",
        },
        {
            "key": "state3_resp",
            "title": "Mitochondrial State 3 Respiration",
            "unit": "pmol O₂·s⁻¹·mg⁻¹",
            "pre_field": "state3_resp_pre",
            "post_field": "state3_resp_post",
            "model_fold_key": "legs_Vv_mito",
        },
        {
            "key": "leg_press_1rm",
            "title": "Leg Press 1RM Strength",
            "unit": "lb / kg leg FFM",
            "pre_field": "leg_press_1rm_pre",
            "post_field": "leg_press_1rm_post",
            "model_fold_key": "legs_Strength_1RM",
        },
        {
            "key": "lean_mass",
            "title": "Total Lean Mass (DXA FFM)",
            "unit": "kg",
            "pre_field": "lean_mass_kg_pre",
            "post_field": "lean_mass_kg_post",
            "model_fold_key": "WholeBody_FFM_scale",
        },
    ]

    _rows_paired = []
    _rows_table = []

    for _grp in ["HIIT", "RT"]:
        for _item in ind_runs[_grp]:
            _subj = _item["subj"]
            _sim = _item["sim"]

            _tbl_row = {
                "ID": _subj["id"],
                "Group": _grp,
                "Sex": _subj["sex"],
                "Age": _subj["age_yr"],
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

                    _tbl_row[f"{_m['title']} Pre"] = round(_pre_f, 2)
                    _tbl_row[f"{_m['title']} Obs Post"] = round(_post_f, 2)
                    _tbl_row[f"{_m['title']} Pred [95% MC CI]"] = (
                        f"{_pred_post_f:.2f} [{_pred_lo:.2f}, {_pred_hi:.2f}] {_status_icon}"
                    )

                    # Observed Pre -> Post
                    for _tp, _val, _lo, _hi in [
                        ("Pre", _pre_f, _pre_f, _pre_f),
                        ("Post", _post_f, _post_f, _post_f),
                    ]:
                        _rows_paired.append(
                            {
                                "id": _subj["id"],
                                "group": _grp,
                                "sex": _subj["sex"],
                                "age_yr": _subj["age_yr"],
                                "metric_key": _m["key"],
                                "source": "Observed",
                                "id_source": f"{_subj['id']}_obs",
                                "timepoint": _tp,
                                "val": _val,
                                "ci_lo": _lo,
                                "ci_hi": _hi,
                                "ci68_lo": _lo,
                                "ci68_hi": _hi,
                                "obs_pre": _pre_f,
                                "obs_post": _post_f,
                                "pred_post": _pred_post_f,
                                "ci_status": _status_icon,
                            }
                        )

                    # Model Predicted Pre -> Post for this individual (with Monte Carlo parameter CI)
                    for _tp, _val, _lo, _hi, _lo68, _hi68 in [
                        ("Pre", _pre_f, _pre_f, _pre_f, _pre_f, _pre_f),
                        ("Post", _pred_post_f, _pred_lo, _pred_hi, _pred_lo68, _pred_hi68),
                    ]:
                        _rows_paired.append(
                            {
                                "id": _subj["id"],
                                "group": _grp,
                                "sex": _subj["sex"],
                                "age_yr": _subj["age_yr"],
                                "metric_key": _m["key"],
                                "source": "Model Prediction",
                                "id_source": f"{_subj['id']}_pred",
                                "timepoint": _tp,
                                "val": _val,
                                "ci_lo": _lo,
                                "ci_hi": _hi,
                                "ci68_lo": _lo68,
                                "ci68_hi": _hi68,
                                "obs_pre": _pre_f,
                                "obs_post": _post_f,
                                "pred_post": _pred_post_f,
                                "ci_status": _status_icon,
                            }
                        )

            _rows_table.append(_tbl_row)

    df_paired = pd.DataFrame(_rows_paired)
    df_table = pd.DataFrame(_rows_table)
    return df_paired, df_table, metrics_meta


@app.cell(hide_code=True)
def _(alt, df_paired, metrics_meta):
    _panel_charts = []

    for _m in metrics_meta:
        _m_key = _m["key"]
        _df_m = df_paired[df_paired["metric_key"] == _m_key].copy()

        _group_subcharts = []
        for _grp in ["HIIT", "RT"]:
            _df_g = _df_m[_df_m["group"] == _grp].copy()
            _df_g_pred_post = _df_g[
                (_df_g["source"] == "Model Prediction") & (_df_g["timepoint"] == "Post")
            ].copy()
            _df_g_pred_band = _df_g[_df_g["source"] == "Model Prediction"].copy()
            _n_subj = len(_df_g["id"].unique())
            _n_pass = int(
                (_df_g_pred_post["ci_status"] == "✅ PASS").sum()
            )

            # Shaded per-individual model prediction confidence interval fan (Pre -> Post)
            _pred_band = (
                alt.Chart(_df_g_pred_band)
                .mark_area(opacity=0.14)
                .encode(
                    x=alt.X(
                        "timepoint:N",
                        sort=["Pre", "Post"],
                        title=f"{_grp} (CI Pass: {_n_pass}/{_n_subj})",
                        axis=alt.Axis(labelAngle=0, labelFontWeight="bold"),
                    ),
                    y=alt.Y(
                        "ci_lo:Q",
                        title=f"{_m['title']} ({_m['unit']})"
                        if _grp == "HIIT"
                        else None,
                        scale=alt.Scale(zero=False),
                    ),
                    y2="ci_hi:Q",
                    detail="id:N",
                    color=alt.Color(
                        "id:N",
                        title="Participant",
                        scale=alt.Scale(scheme="category10"),
                    ),
                )
            )

            # Vertical 95% Monte Carlo CI tick at Post for each individual's model prediction
            _pred_errbar = (
                alt.Chart(_df_g_pred_post)
                .mark_errorbar(ticks=True, thickness=1.8, opacity=0.75)
                .encode(
                    x=alt.X("timepoint:N", sort=["Pre", "Post"]),
                    y=alt.Y("ci_lo:Q", scale=alt.Scale(zero=False)),
                    y2="ci_hi:Q",
                    detail="id:N",
                    color=alt.Color("id:N", scale=alt.Scale(scheme="category10")),
                    tooltip=[
                        alt.Tooltip("id:N", title="Participant"),
                        alt.Tooltip("obs_pre:Q", title=f"Pre ({_m['unit']})", format=".2f"),
                        alt.Tooltip("obs_post:Q", title=f"Observed Post ({_m['unit']})", format=".2f"),
                        alt.Tooltip("pred_post:Q", title=f"Model Post ({_m['unit']})", format=".2f"),
                        alt.Tooltip("ci68_lo:Q", title="MC 68% CI Low (1 SD)", format=".2f"),
                        alt.Tooltip("ci68_hi:Q", title="MC 68% CI High (1 SD)", format=".2f"),
                        alt.Tooltip("ci_lo:Q", title="MC 95% CI Low", format=".2f"),
                        alt.Tooltip("ci_hi:Q", title="MC 95% CI High", format=".2f"),
                        alt.Tooltip("ci_status:N", title="95% CI Check"),
                    ],
                )
            )

            # Individual lines connecting Pre -> Post (Solid = Observed, Dashed = Model Prediction)
            _indiv_lines = (
                alt.Chart(_df_g)
                .mark_line(point=alt.OverlayMarkDef(size=65, filled=True))
                .encode(
                    x=alt.X(
                        "timepoint:N",
                        sort=["Pre", "Post"],
                        title=f"{_grp} (CI Pass: {_n_pass}/{_n_subj})",
                        axis=alt.Axis(labelAngle=0, labelFontWeight="bold"),
                    ),
                    y=alt.Y(
                        "val:Q",
                        title=f"{_m['title']} ({_m['unit']})"
                        if _grp == "HIIT"
                        else None,
                        scale=alt.Scale(zero=False),
                    ),
                    detail="id_source:N",
                    color=alt.Color(
                        "id:N",
                        title="Participant",
                        scale=alt.Scale(scheme="category10"),
                    ),
                    strokeDash=alt.StrokeDash(
                        "source:N",
                        title="Trajectory",
                        scale=alt.Scale(
                            domain=["Observed", "Model Prediction"],
                            range=[[1, 0], [5, 3]],
                        ),
                    ),
                    strokeWidth=alt.condition(
                        alt.datum.source == "Observed",
                        alt.value(2.5),
                        alt.value(2.0),
                    ),
                    opacity=alt.condition(
                        alt.datum.source == "Observed",
                        alt.value(0.95),
                        alt.value(0.80),
                    ),
                    tooltip=[
                        alt.Tooltip("id:N", title="Participant"),
                        alt.Tooltip("sex:N", title="Sex"),
                        alt.Tooltip("age_yr:Q", title="Age"),
                        alt.Tooltip("source:N", title="Trajectory"),
                        alt.Tooltip("timepoint:N", title="Timepoint"),
                        alt.Tooltip("val:Q", title=f"Value ({_m['unit']})", format=".2f"),
                        alt.Tooltip("obs_pre:Q", title="Pre", format=".2f"),
                        alt.Tooltip("obs_post:Q", title="Observed Post", format=".2f"),
                        alt.Tooltip("pred_post:Q", title="Model Post", format=".2f"),
                        alt.Tooltip("ci_lo:Q", title="MC 95% CI Low", format=".2f"),
                        alt.Tooltip("ci_hi:Q", title="MC 95% CI High", format=".2f"),
                        alt.Tooltip("ci_status:N", title="95% CI Check"),
                    ],
                )
            )

            _subchart = alt.layer(_pred_band, _pred_errbar, _indiv_lines).properties(
                width=185, height=300
            )
            _group_subcharts.append(_subchart)

        _combined_metric_chart = (
            alt.hconcat(*_group_subcharts, spacing=16)
            .resolve_scale(y="shared")
            .properties(title=f"{_m['title']} ({_m['unit']})")
        )
        _panel_charts.append(_combined_metric_chart)

    fig2b_grid = alt.vconcat(
        alt.hconcat(_panel_charts[0], _panel_charts[1], spacing=45),
        alt.hconcat(_panel_charts[2], _panel_charts[3], spacing=45),
        spacing=30,
    ).resolve_scale(color="independent", strokeDash="shared")

    return (fig2b_grid,)


@app.cell(hide_code=True)
def _(df_paired, df_table, fig2b_grid, mo):
    _post_pred = df_paired[
        (df_paired["source"] == "Model Prediction")
        & (df_paired["timepoint"] == "Post")
    ]
    _total_pts = len(_post_pred)
    _total_pass = int((_post_pred["ci_status"] == "✅ PASS").sum())
    _pct_pass = (_total_pass / _total_pts * 100.0) if _total_pts > 0 else 0.0

    mo.vstack(
        [
            mo.md(
                f"""
                # Pataky et al. (2025) — Individual `Pre → Post` Trajectories (`Figure 2B`, Absolute Units)
                - **Solid lines (`──`):** Observed individual participant `Pre → Post` measurements (`HIIT 1–6`, `RT 2, 3, 4, 6, 7`; questionable samples `HIIT 7`, `RT 1`, `RT 5` excluded).
                - **Dashed lines (`--`) + shaded fan / error bar at `Post`:** Model prediction + **Monte Carlo 95% confidence interval (`N=150` draws/individual)** propagating kinetic parameter uncertainty through `models/adaptation.ant`.
                - **Individual 95% MC CI Coverage Across All 4 Panels:** **`{_total_pass} / {_total_pts}` (`{_pct_pass:.0f}%` PASS, `{_total_pts - _total_pass}` FAIL)** — each subplot x-axis and table cell below explicitly reports `CI Pass: k/n` (`✅ PASS` vs `❌ FAIL`).
                """
            ),
            fig2b_grid,
            mo.md("### Per-Individual Absolute Values (`Pre`, `Observed Post`, `Model Pred [95% MC CI]`)"),
            mo.ui.table(df_table, selection=None),
        ]
    )
    return


if __name__ == "__main__":
    app.run()

