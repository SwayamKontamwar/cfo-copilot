from pathlib import Path
import pandas as pd
import plotly.express as px

def load_data():
    data_dir = Path("fixtures")
    actuals = pd.read_csv(data_dir / "actuals.csv")
    budget = pd.read_csv(data_dir / "budget.csv")
    fx = pd.read_csv(data_dir / "fx.csv")
    cash = pd.read_csv(data_dir / "cash.csv")
    return actuals, budget, fx, cash

def get_usd(df, fx):
    merged = df.merge(fx, on=["month", "entity"], how="left")
    merged["fx_rate"] = merged["fx_rate"].fillna(1.0)
    merged["usd_amount"] = merged["amount"] * merged["fx_rate"]
    return merged

def revenue_vs_budget(month):
    actuals, budget, fx, _ = load_data()
    a = actuals[(actuals["account_category"] == "Revenue") & (actuals["month"] == month)]
    b = budget[(budget["account_category"] == "Revenue") & (budget["month"] == month)]
    a_usd = get_usd(a, fx)
    b_usd = get_usd(b, fx)
    actual = a_usd["usd_amount"].sum()
    plan = b_usd["usd_amount"].sum()
    diff = actual - plan
    df_plot = pd.DataFrame({"Type": ["Actual", "Budget"], "USD": [actual, plan]})
    fig = px.bar(df_plot, x="Type", y="USD", color="Type", title=f"Revenue vs Budget - {month}", text_auto='.2s')
    fig.update_layout(showlegend=False)
    summary = f"{month}: Actual Revenue ${actual:,.0f}, Budget ${plan:,.0f}, Difference ${diff:,.0f}."
    return summary, fig

def cash_runway():
    _, _, _, cash = load_data()
    cash["month_dt"] = pd.to_datetime(cash["month"], format="%Y-%m")
    cash = cash.sort_values("month_dt")
    if "entity" in cash.columns:
        cash = cash[cash["entity"] == cash["entity"].iloc[-1]]
    if len(cash) < 4:
        return "Not enough data for cash runway (need 4+ months)", None
    last4 = cash.tail(4).copy()
    last4["change"] = last4["cash_usd"].diff()
    burns = -last4["change"].iloc[1:]
    avg_burn = burns.mean()
    current = last4["cash_usd"].iloc[-1]
    if avg_burn <= 0:
        summary = f"Current cash: ${current:,.0f}. No net burn in the last 3 months. Runway is effectively infinite."
    else:
        months = current / avg_burn
        summary = (
            f"Current cash: ${current:,.0f}. "
            f"Average net burn: ${avg_burn:,.0f} per month. "
            f"Estimated runway: {months:.1f} months."
        )
    import plotly.graph_objects as go
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=cash["month"], y=cash["cash_usd"], mode="lines+markers", name="Cash"))
    fig.update_layout(title="Cash Trend", xaxis_title="Month", yaxis_title="Cash (USD)")
    return summary, fig

def gross_margin_trend():
    actuals, _, fx, _ = load_data()
    # Only use months present in both Revenue and COGS
    revenue = actuals[actuals["account_category"] == "Revenue"]
    cogs = actuals[actuals["account_category"] == "COGS"]
    revenue_usd = get_usd(revenue, fx).groupby("month")["usd_amount"].sum()
    cogs_usd = get_usd(cogs, fx).groupby("month")["usd_amount"].sum()
    months = sorted(set(revenue_usd.index) & set(cogs_usd.index))[-6:]  # last 6 months
    gm_pct = []
    for m in months:
        rev = revenue_usd.get(m, 0)
        cgs = cogs_usd.get(m, 0)
        pct = ((rev - cgs) / rev * 100) if rev else 0
        gm_pct.append(pct)
    summary = f"Gross margin % for the last {len(months)} months: " + ", ".join(f"{m}: {p:.1f}%" for m, p in zip(months, gm_pct))
    import plotly.graph_objects as go
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=months, y=gm_pct, mode="lines+markers", name="Gross Margin %"))
    fig.update_layout(title="Gross Margin % Trend", xaxis_title="Month", yaxis_title="Gross Margin %")
    return summary, fig

def opex_breakdown(month):
    actuals, _, fx, _ = load_data()
    opex = actuals[(actuals["account_category"].str.startswith("Opex:")) & (actuals["month"] == month)]
    if opex.empty:
        return f"No Opex data found for {month}.", None
    opex_usd = get_usd(opex, fx)
    by_cat = opex_usd.groupby("account_category")["usd_amount"].sum().sort_values(ascending=False)
    summary = f"Opex breakdown for {month}: " + ", ".join(f"{cat.split(':',1)[1]}: ${amt:,.0f}" for cat, amt in by_cat.items())
    import plotly.express as px
    fig = px.bar(by_cat, x=by_cat.index.str.replace('Opex:', ''), y=by_cat.values, labels={'x':'Category','y':'USD'}, title=f"Opex Breakdown - {month}")
    return summary, fig

def ebitda_trend():
    actuals, _, fx, _ = load_data()
    revenue = actuals[actuals["account_category"] == "Revenue"]
    cogs = actuals[actuals["account_category"] == "COGS"]
    opex = actuals[actuals["account_category"].str.startswith("Opex:")]
    revenue_usd = get_usd(revenue, fx).groupby("month")["usd_amount"].sum()
    cogs_usd = get_usd(cogs, fx).groupby("month")["usd_amount"].sum()
    opex_usd = get_usd(opex, fx).groupby("month")["usd_amount"].sum()
    months = sorted(set(revenue_usd.index) & set(cogs_usd.index) & set(opex_usd.index))[-6:]
    ebitda = []
    for m in months:
        rev = revenue_usd.get(m, 0)
        cgs = cogs_usd.get(m, 0)
        opx = opex_usd.get(m, 0)
        ebitda_val = rev - cgs - opx
        ebitda.append(ebitda_val)
    summary = f"EBITDA for the last {len(months)} months: " + ", ".join(f"{m}: ${val:,.0f}" for m, val in zip(months, ebitda))
    import plotly.graph_objects as go
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=months, y=ebitda, mode="lines+markers", name="EBITDA"))
    fig.update_layout(title="EBITDA Trend", xaxis_title="Month", yaxis_title="EBITDA (USD)")
    return summary, fig
