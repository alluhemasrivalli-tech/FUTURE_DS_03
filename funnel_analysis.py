# ============================================================
#  TASK 3 — Marketing Funnel & Conversion Performance Analysis
#  Internship: Data Science & Analytics | Future Interns
#  Dataset: Marketing Funnel Data (Jan 2023 – Jun 2024)
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import matplotlib.gridspec as gridspec
import matplotlib.patches as mpatches
import seaborn as sns
import warnings
import os

warnings.filterwarnings("ignore")

os.makedirs("outputs", exist_ok=True)

# ── Style ─────────────────────────────────────────────────
plt.rcParams.update({
    "figure.facecolor": "#F8F9FA",
    "axes.facecolor":   "#FFFFFF",
    "axes.edgecolor":   "#CCCCCC",
    "axes.grid":        True,
    "grid.color":       "#EEEEEE",
    "grid.linestyle":   "--",
    "font.family":      "DejaVu Sans",
    "font.size":        10,
})

DARK_BG      = "#1A1A2E"
CARD_BG      = "#16213E"
TOP_COLOR    = "#2E86AB"
CONV_COLOR   = "#44BBA4"
DROP_COLOR   = "#E94560"
WARN_COLOR   = "#F18F01"
PALETTE      = [TOP_COLOR, CONV_COLOR, DROP_COLOR, WARN_COLOR,
                "#A23B72", "#533483", "#0F3460", "#C73E1D"]

CHANNEL_COLORS = {
    "Organic Search": "#2E86AB",
    "Paid Search":    "#A23B72",
    "Social Media":   "#F18F01",
    "Email Campaign": "#44BBA4",
    "Referral":       "#533483",
    "Direct":         "#0F3460",
    "Display Ads":    "#C73E1D",
}


# ════════════════════════════════════════════════════════════
# 1. LOAD & PREPARE
# ════════════════════════════════════════════════════════════
print("=" * 64)
print("   MARKETING FUNNEL & CONVERSION PERFORMANCE ANALYSIS")
print("=" * 64)

df = pd.read_csv("marketing_funnel.csv", parse_dates=["Date"])
df["Month"]   = df["Date"].dt.to_period("M")
df["Quarter"] = df["Date"].dt.to_period("Q")
df["TotalCost"] = df["CostPerLead"]  # cost already per lead

# KPIs
total_leads    = len(df)
total_mql      = df["Reached_MQL"].sum()
total_sql      = df["Reached_SQL"].sum()
total_opp      = df["Reached_Opp"].sum()
total_conv     = df["Converted"].sum()
total_revenue  = df["Revenue"].sum()
total_spend    = df["CostPerLead"].sum()
overall_cr     = total_conv / total_leads * 100
avg_deal_size  = df[df["Converted"]==1]["Revenue"].mean()
roas           = total_revenue / total_spend
avg_ttc        = df["TimeToConvert"].dropna().mean()
cost_per_acq   = total_spend / total_conv

# Stage-to-stage drop-off rates
dr_lead_mql  = (1 - total_mql / total_leads)  * 100
dr_mql_sql   = (1 - total_sql / total_mql)    * 100
dr_sql_opp   = (1 - total_opp / total_sql)    * 100
dr_opp_cust  = (1 - total_conv / total_opp)   * 100

print(f"\n✅ Dataset loaded : {df.shape[0]:,} rows × {df.shape[1]} columns")
print(f"   Date Range     : {df['Date'].min().date()} → {df['Date'].max().date()}")
print(f"   Channels       : {df['Channel'].nunique()} | Campaigns: {df['Campaign'].nunique()}")

print("\n" + "─" * 64)
print("   📊  KEY PERFORMANCE INDICATORS")
print("─" * 64)
print(f"   Total Leads          : {total_leads:>8,}")
print(f"   MQLs                 : {total_mql:>8,}   ({total_mql/total_leads*100:.1f}%)")
print(f"   SQLs                 : {total_sql:>8,}   ({total_sql/total_leads*100:.1f}%)")
print(f"   Opportunities        : {total_opp:>8,}   ({total_opp/total_leads*100:.1f}%)")
print(f"   Converted Customers  : {total_conv:>8,}   ({overall_cr:.1f}%)")
print(f"   Total Revenue        : ${total_revenue:>12,.2f}")
print(f"   Total Ad Spend       : ${total_spend:>12,.2f}")
print(f"   ROAS                 : {roas:>8.2f}x")
print(f"   Avg Deal Size        : ${avg_deal_size:>12,.2f}")
print(f"   Cost Per Acquisition : ${cost_per_acq:>12,.2f}")
print(f"   Avg Time to Convert  : {avg_ttc:>7.1f} days")
print("─" * 64)

print("\n   📉  FUNNEL DROP-OFF RATES")
print(f"   Lead → MQL   : {dr_lead_mql:.1f}% drop-off")
print(f"   MQL  → SQL   : {dr_mql_sql:.1f}% drop-off")
print(f"   SQL  → Opp   : {dr_sql_opp:.1f}% drop-off")
print(f"   Opp  → Cust  : {dr_opp_cust:.1f}% drop-off")


# ════════════════════════════════════════════════════════════
# 2. CHANNEL PERFORMANCE
# ════════════════════════════════════════════════════════════
ch = df.groupby("Channel").agg(
    Leads      = ("LeadID",       "count"),
    MQLs       = ("Reached_MQL",  "sum"),
    SQLs       = ("Reached_SQL",  "sum"),
    Opps       = ("Reached_Opp",  "sum"),
    Customers  = ("Converted",    "sum"),
    Revenue    = ("Revenue",      "sum"),
    Spend      = ("CostPerLead",  "sum"),
).reset_index()
ch["Conv_Rate"]   = (ch["Customers"] / ch["Leads"]  * 100).round(2)
ch["ROAS"]        = (ch["Revenue"]   / ch["Spend"]).round(2)
ch["CPA"]         = (ch["Spend"]     / ch["Customers"].replace(0, np.nan)).round(2)
ch["Avg_Deal"]    = (ch["Revenue"]   / ch["Customers"].replace(0, np.nan)).round(2)
ch = ch.sort_values("Revenue", ascending=False)

print("\n   📋  CHANNEL PERFORMANCE SUMMARY")
print(f"   {'Channel':<20} {'Leads':>6} {'Conv%':>6} {'Revenue':>12} {'ROAS':>6} {'CPA':>8}")
print("   " + "-"*62)
for _, r in ch.iterrows():
    print(f"   {r['Channel']:<20} {r['Leads']:>6,} {r['Conv_Rate']:>5.1f}% "
          f"${r['Revenue']:>10,.0f} {r['ROAS']:>5.1f}x ${r['CPA']:>7,.0f}")


# ════════════════════════════════════════════════════════════
# 3. MONTHLY TREND
# ════════════════════════════════════════════════════════════
monthly = df.groupby("Month").agg(
    Leads     = ("LeadID",      "count"),
    Customers = ("Converted",   "sum"),
    Revenue   = ("Revenue",     "sum"),
    Spend     = ("CostPerLead", "sum"),
).reset_index()
monthly["Conv_Rate"] = monthly["Customers"] / monthly["Leads"] * 100
monthly["Month_dt"]  = monthly["Month"].dt.to_timestamp()


# ════════════════════════════════════════════════════════════
# 4. DEVICE & REGION BREAKDOWN
# ════════════════════════════════════════════════════════════
dev = df.groupby("Device").agg(
    Leads=("LeadID","count"), Customers=("Converted","sum"),
    Revenue=("Revenue","sum")).reset_index()
dev["Conv_Rate"] = (dev["Customers"] / dev["Leads"] * 100).round(2)

reg = df.groupby("Region").agg(
    Leads=("LeadID","count"), Customers=("Converted","sum"),
    Revenue=("Revenue","sum")).reset_index()
reg["Conv_Rate"] = (reg["Customers"] / reg["Leads"] * 100).round(2)
reg = reg.sort_values("Revenue", ascending=False)

age = df.groupby("AgeGroup").agg(
    Leads=("LeadID","count"), Customers=("Converted","sum")).reset_index()
age["Conv_Rate"] = (age["Customers"] / age["Leads"] * 100).round(2)


# ════════════════════════════════════════════════════════════
# 5. VISUALIZATIONS
# ════════════════════════════════════════════════════════════

# ── Fig 1 : Funnel Waterfall ─────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6), facecolor="#F8F9FA")
fig.suptitle("Marketing Funnel Overview", fontsize=15, fontweight="bold")

ax = axes[0]
stages_labels = ["Leads", "MQL", "SQL", "Opportunity", "Customer"]
stages_vals   = [total_leads, total_mql, total_sql, total_opp, total_conv]
bar_colors    = [TOP_COLOR, "#5BB5D5", WARN_COLOR, "#D4850A", CONV_COLOR]

bars = ax.barh(stages_labels[::-1], stages_vals[::-1],
               color=bar_colors[::-1], edgecolor="white", height=0.55)
for bar, val, pct in zip(bars, stages_vals[::-1],
                          [v/total_leads*100 for v in stages_vals[::-1]]):
    ax.text(bar.get_width() + 30, bar.get_y() + bar.get_height()/2,
            f"{val:,}  ({pct:.1f}%)", va="center", fontsize=9, fontweight="bold")
ax.set_title("Funnel Volume by Stage", fontweight="bold")
ax.set_xlabel("Number of Leads")
ax.set_xlim(0, total_leads * 1.35)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f"{x:,.0f}"))

# Drop-off rates
ax2 = axes[1]
drop_labels = ["Lead→MQL", "MQL→SQL", "SQL→Opp", "Opp→Customer"]
drop_vals   = [dr_lead_mql, dr_mql_sql, dr_sql_opp, dr_opp_cust]
drop_colors = [DROP_COLOR if d > 40 else WARN_COLOR if d > 25 else CONV_COLOR
               for d in drop_vals]
bars2 = ax2.bar(drop_labels, drop_vals, color=drop_colors, edgecolor="white", width=0.55)
for bar, v in zip(bars2, drop_vals):
    ax2.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.5,
             f"{v:.1f}%", ha="center", fontsize=11, fontweight="bold")
ax2.set_title("Drop-off Rate at Each Funnel Stage", fontweight="bold")
ax2.set_ylabel("Drop-off Rate (%)")
ax2.set_ylim(0, max(drop_vals) * 1.2)
ax2.axhline(30, color=DROP_COLOR, linestyle="--", alpha=0.5, linewidth=1.5,
            label="30% alert line")
ax2.legend(fontsize=8)

plt.tight_layout()
plt.savefig("outputs/01_funnel_overview.png", dpi=150, bbox_inches="tight")
plt.close()
print("\n  ✅  Chart saved: outputs/01_funnel_overview.png")


# ── Fig 2 : Channel Performance ─────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6), facecolor="#F8F9FA")
fig.suptitle("Channel Performance", fontsize=14, fontweight="bold")

ax = axes[0]
ch_s = ch.sort_values("Revenue", ascending=True)
colors_ch = [CHANNEL_COLORS.get(c, TOP_COLOR) for c in ch_s["Channel"]]
ax.barh(ch_s["Channel"], ch_s["Revenue"], color=colors_ch, edgecolor="white", height=0.55)
for i, (v, roas_v) in enumerate(zip(ch_s["Revenue"], ch_s["ROAS"])):
    ax.text(v + 500, i, f"${v:,.0f}  (ROAS {roas_v:.1f}x)",
            va="center", fontsize=8, fontweight="bold")
ax.set_title("Revenue by Channel", fontweight="bold")
ax.set_xlabel("Total Revenue ($)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f"${x:,.0f}"))
ax.set_xlim(0, ch_s["Revenue"].max() * 1.45)

ax2 = axes[1]
ch_cr = ch.sort_values("Conv_Rate", ascending=True)
colors_cr = [CONV_COLOR if r > overall_cr else DROP_COLOR for r in ch_cr["Conv_Rate"]]
bars = ax2.barh(ch_cr["Channel"], ch_cr["Conv_Rate"], color=colors_cr,
                edgecolor="white", height=0.55)
for i, v in enumerate(ch_cr["Conv_Rate"]):
    ax2.text(v + 0.1, i, f"{v:.1f}%", va="center", fontsize=9, fontweight="bold")
ax2.axvline(overall_cr, color=WARN_COLOR, linestyle="--", linewidth=1.5,
            label=f"Avg: {overall_cr:.1f}%")
ax2.set_title("Conversion Rate by Channel", fontweight="bold")
ax2.set_xlabel("Conversion Rate (%)")
ax2.set_xlim(0, ch_cr["Conv_Rate"].max() * 1.35)
ax2.legend(fontsize=9)

plt.tight_layout()
plt.savefig("outputs/02_channel_performance.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✅  Chart saved: outputs/02_channel_performance.png")


# ── Fig 3 : Monthly Trend ────────────────────────────────────
fig, axes = plt.subplots(2, 1, figsize=(14, 8), facecolor="#F8F9FA")
fig.suptitle("Monthly Funnel Trends (2023 – 2024)", fontsize=14, fontweight="bold")

ax = axes[0]
ax.fill_between(monthly["Month_dt"], monthly["Leads"],
                alpha=0.15, color=TOP_COLOR)
ax.plot(monthly["Month_dt"], monthly["Leads"],
        color=TOP_COLOR, linewidth=2.5, marker="o", markersize=5, label="Leads")
ax2_twin = ax.twinx()
ax2_twin.plot(monthly["Month_dt"], monthly["Customers"],
              color=CONV_COLOR, linewidth=2.5, marker="s", markersize=5,
              linestyle="--", label="Customers")
ax.set_title("Monthly Leads vs Customers", fontweight="bold")
ax.set_ylabel("Leads", color=TOP_COLOR)
ax2_twin.set_ylabel("Customers", color=CONV_COLOR)
ax.tick_params(axis="y", labelcolor=TOP_COLOR)
ax2_twin.tick_params(axis="y", labelcolor=CONV_COLOR)
lines1, labs1 = ax.get_legend_handles_labels()
lines2, labs2 = ax2_twin.get_legend_handles_labels()
ax.legend(lines1+lines2, labs1+labs2, loc="upper left")

ax3 = axes[1]
ax3.fill_between(monthly["Month_dt"], monthly["Revenue"],
                 alpha=0.15, color=WARN_COLOR)
ax3.plot(monthly["Month_dt"], monthly["Revenue"],
         color=WARN_COLOR, linewidth=2.5, marker="D", markersize=5, label="Revenue")
ax4_twin = ax3.twinx()
ax4_twin.plot(monthly["Month_dt"], monthly["Conv_Rate"],
              color=DROP_COLOR, linewidth=2.5, marker="^", markersize=5,
              linestyle="--", label="Conv Rate %")
ax3.set_title("Monthly Revenue vs Conversion Rate", fontweight="bold")
ax3.set_ylabel("Revenue ($)", color=WARN_COLOR)
ax4_twin.set_ylabel("Conv Rate (%)", color=DROP_COLOR)
ax3.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f"${x:,.0f}"))
ax3.tick_params(axis="y", labelcolor=WARN_COLOR)
ax4_twin.tick_params(axis="y", labelcolor=DROP_COLOR)
lines3, labs3 = ax3.get_legend_handles_labels()
lines4, labs4 = ax4_twin.get_legend_handles_labels()
ax3.legend(lines3+lines4, labs3+labs4, loc="upper left")

plt.tight_layout()
plt.savefig("outputs/03_monthly_trends.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✅  Chart saved: outputs/03_monthly_trends.png")


# ── Fig 4 : Device, Region, Age ─────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(16, 5), facecolor="#F8F9FA")
fig.suptitle("Conversion by Device, Region & Age Group", fontsize=14, fontweight="bold")

ax = axes[0]
colors_d = [CONV_COLOR if r > overall_cr else DROP_COLOR for r in dev["Conv_Rate"]]
bars = ax.bar(dev["Device"], dev["Conv_Rate"], color=colors_d, edgecolor="white", width=0.45)
for bar, v in zip(bars, dev["Conv_Rate"]):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.1,
            f"{v:.1f}%", ha="center", fontsize=10, fontweight="bold")
ax.axhline(overall_cr, color=WARN_COLOR, linestyle="--", linewidth=1.5,
           label=f"Avg {overall_cr:.1f}%")
ax.set_title("Conversion Rate by Device", fontweight="bold")
ax.set_ylabel("Conv Rate (%)")
ax.set_ylim(0, dev["Conv_Rate"].max() * 1.25)
ax.legend(fontsize=8)

ax2 = axes[1]
reg_s = reg.sort_values("Conv_Rate", ascending=False)
colors_r = [TOP_COLOR, CONV_COLOR, WARN_COLOR, DROP_COLOR, "#533483"]
ax2.bar(reg_s["Region"], reg_s["Conv_Rate"], color=colors_r, edgecolor="white", width=0.5)
for i, (v, rev) in enumerate(zip(reg_s["Conv_Rate"], reg_s["Revenue"])):
    ax2.text(i, v+0.1, f"{v:.1f}%\n${rev/1000:.0f}K",
             ha="center", fontsize=8, fontweight="bold")
ax2.set_title("Conversion Rate & Revenue by Region", fontweight="bold")
ax2.set_ylabel("Conv Rate (%)")
ax2.set_ylim(0, reg_s["Conv_Rate"].max() * 1.35)

ax3 = axes[2]
colors_a = [CONV_COLOR if r > overall_cr else WARN_COLOR if r > overall_cr*0.8
            else DROP_COLOR for r in age["Conv_Rate"]]
ax3.bar(age["AgeGroup"], age["Conv_Rate"], color=colors_a, edgecolor="white", width=0.5)
for i, v in enumerate(age["Conv_Rate"]):
    ax3.text(i, v+0.1, f"{v:.1f}%", ha="center", fontsize=10, fontweight="bold")
ax3.axhline(overall_cr, color=WARN_COLOR, linestyle="--", linewidth=1.5,
            label=f"Avg {overall_cr:.1f}%")
ax3.set_title("Conversion Rate by Age Group", fontweight="bold")
ax3.set_ylabel("Conv Rate (%)")
ax3.set_ylim(0, age["Conv_Rate"].max() * 1.25)
ax3.legend(fontsize=8)

plt.tight_layout()
plt.savefig("outputs/04_device_region_age.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✅  Chart saved: outputs/04_device_region_age.png")


# ── Fig 5 : CPA & ROAS Scatter + Spend vs Revenue ───────────
fig, axes = plt.subplots(1, 2, figsize=(14, 5), facecolor="#F8F9FA")
fig.suptitle("ROI & Spend Efficiency by Channel", fontsize=14, fontweight="bold")

ax = axes[0]
for _, row in ch.iterrows():
    color = CHANNEL_COLORS.get(row["Channel"], TOP_COLOR)
    ax.scatter(row["Spend"], row["Revenue"], s=row["Customers"]*8,
               color=color, alpha=0.85, edgecolors="white", linewidths=1.5,
               label=row["Channel"], zorder=3)
    ax.annotate(row["Channel"], (row["Spend"], row["Revenue"]),
                fontsize=7, ha="center", va="bottom",
                xytext=(0, 6), textcoords="offset points")
# Break-even line
max_spend = ch["Spend"].max()
ax.plot([0, max_spend], [0, max_spend], color="gray", linestyle="--",
        alpha=0.5, linewidth=1.5, label="Break-even (ROAS=1)")
ax.set_title("Ad Spend vs Revenue (Bubble = # Customers)", fontweight="bold")
ax.set_xlabel("Total Ad Spend ($)")
ax.set_ylabel("Total Revenue ($)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f"${x:,.0f}"))
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f"${x:,.0f}"))
ax.legend(fontsize=7, loc="upper left")

ax2 = axes[1]
ch_cpa = ch.dropna(subset=["CPA"]).sort_values("CPA", ascending=True)
colors_cpa = [CONV_COLOR if v < cost_per_acq else DROP_COLOR for v in ch_cpa["CPA"]]
bars = ax2.barh(ch_cpa["Channel"], ch_cpa["CPA"], color=colors_cpa,
                edgecolor="white", height=0.5)
for bar, v in zip(bars, ch_cpa["CPA"]):
    ax2.text(bar.get_width()+2, bar.get_y()+bar.get_height()/2,
             f"${v:,.0f}", va="center", fontsize=9, fontweight="bold")
ax2.axvline(cost_per_acq, color=WARN_COLOR, linestyle="--", linewidth=1.5,
            label=f"Avg CPA ${cost_per_acq:,.0f}")
ax2.set_title("Cost Per Acquisition (CPA) by Channel", fontweight="bold")
ax2.set_xlabel("CPA ($)")
ax2.set_xlim(0, ch_cpa["CPA"].max() * 1.3)
ax2.legend(fontsize=9)

plt.tight_layout()
plt.savefig("outputs/05_roi_spend_efficiency.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✅  Chart saved: outputs/05_roi_spend_efficiency.png")


# ── Fig 6 : Funnel by Channel Heatmap ───────────────────────
fig, ax = plt.subplots(figsize=(10, 5), facecolor="#F8F9FA")
ch_heat = ch.set_index("Channel")[["Conv_Rate","ROAS"]].copy()
ch_heat.columns = ["Conv Rate (%)", "ROAS (x)"]
ch_heat_norm = (ch_heat - ch_heat.min()) / (ch_heat.max() - ch_heat.min())
sns.heatmap(ch_heat_norm.T, annot=ch_heat.T.round(2), fmt="g",
            cmap="RdYlGn", ax=ax, linewidths=0.8,
            cbar_kws={"label": "Normalized Score (0=Low, 1=High)"})
ax.set_title("Channel Performance Heatmap — Conversion Rate & ROAS",
             fontweight="bold", fontsize=13)
ax.set_xlabel("Channel")
ax.set_ylabel("")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig("outputs/06_channel_heatmap.png", dpi=150, bbox_inches="tight")
plt.close()
print("  ✅  Chart saved: outputs/06_channel_heatmap.png")


# ── Fig 7 : Executive KPI Dashboard (Dark) ───────────────────
fig = plt.figure(figsize=(20, 12), facecolor=DARK_BG)
gs  = gridspec.GridSpec(3, 5, figure=fig, hspace=0.50, wspace=0.40)

def kpi_card(ax, title, value, sub="", accent=TOP_COLOR):
    ax.set_facecolor(CARD_BG)
    for sp in ax.spines.values():
        sp.set_edgecolor(accent); sp.set_linewidth(2)
    ax.set_xticks([]); ax.set_yticks([])
    ax.text(0.5, 0.60, value, transform=ax.transAxes,
            ha="center", va="center", fontsize=16, fontweight="bold", color=accent)
    ax.text(0.5, 0.30, title, transform=ax.transAxes,
            ha="center", va="center", fontsize=9,  color="#CCCCCC")
    ax.text(0.5, 0.12, sub,   transform=ax.transAxes,
            ha="center", va="center", fontsize=8,  color="#777777")

kpi_card(fig.add_subplot(gs[0,0]), "Total Leads",      f"{total_leads:,}",         "All Channels",             TOP_COLOR)
kpi_card(fig.add_subplot(gs[0,1]), "Converted",        f"{total_conv:,}",          f"Conv Rate: {overall_cr:.1f}%", CONV_COLOR)
kpi_card(fig.add_subplot(gs[0,2]), "Total Revenue",    f"${total_revenue/1e6:.2f}M","From Converted Leads",    WARN_COLOR)
kpi_card(fig.add_subplot(gs[0,3]), "ROAS",             f"{roas:.2f}x",             f"Spend: ${total_spend/1e3:.0f}K", "#A23B72")
kpi_card(fig.add_subplot(gs[0,4]), "Avg CPA",          f"${cost_per_acq:,.0f}",    f"Avg Deal: ${avg_deal_size:,.0f}", DROP_COLOR)

# Funnel bars
ax = fig.add_subplot(gs[1,:3])
ax.set_facecolor(CARD_BG)
stage_names = ["Leads", "MQL", "SQL", "Opportunity", "Customer"]
stage_vals  = [total_leads, total_mql, total_sql, total_opp, total_conv]
colors_s    = [TOP_COLOR, "#5BB5D5", WARN_COLOR, "#D4850A", CONV_COLOR]
bars = ax.bar(stage_names, stage_vals, color=colors_s, edgecolor=DARK_BG, width=0.6)
for bar, v, pct in zip(bars, stage_vals, [v/total_leads*100 for v in stage_vals]):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+20,
            f"{v:,}\n({pct:.1f}%)", ha="center", color="white",
            fontsize=9, fontweight="bold")
ax.set_title("Full Funnel Volume by Stage", color="white", fontweight="bold")
ax.tick_params(colors="white"); ax.spines[:].set_color("#333355")
ax.set_ylabel("Count", color="white")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f"{x:,.0f}"))
plt.setp(ax.get_xticklabels(), color="white")

# Conv Rate by Channel
ax = fig.add_subplot(gs[1,3:])
ax.set_facecolor(CARD_BG)
ch_cr2 = ch.sort_values("Conv_Rate", ascending=True)
colors_ch2 = [CHANNEL_COLORS.get(c, TOP_COLOR) for c in ch_cr2["Channel"]]
ax.barh(ch_cr2["Channel"], ch_cr2["Conv_Rate"],
        color=colors_ch2, edgecolor=DARK_BG, height=0.5)
for i, v in enumerate(ch_cr2["Conv_Rate"]):
    ax.text(v+0.1, i, f"{v:.1f}%", va="center", color="white",
            fontsize=8, fontweight="bold")
ax.set_title("Conv Rate by Channel", color="white", fontweight="bold")
ax.tick_params(colors="white"); ax.spines[:].set_color("#333355")
ax.set_xlabel("Conv Rate (%)", color="white")
plt.setp(ax.get_yticklabels(), color="white", fontsize=8)

# Monthly revenue
ax = fig.add_subplot(gs[2,:3])
ax.set_facecolor(CARD_BG)
ax.fill_between(monthly["Month_dt"], monthly["Revenue"], alpha=0.3, color=WARN_COLOR)
ax.plot(monthly["Month_dt"], monthly["Revenue"], color=WARN_COLOR,
        linewidth=2.5, marker="o", markersize=4)
ax.set_title("Monthly Revenue Trend", color="white", fontweight="bold")
ax.tick_params(colors="white"); ax.spines[:].set_color("#333355")
ax.set_ylabel("Revenue ($)", color="white")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f"${x:,.0f}"))
plt.setp(ax.get_xticklabels(), color="white", rotation=30, ha="right", fontsize=8)

# Drop-off
ax = fig.add_subplot(gs[2,3:])
ax.set_facecolor(CARD_BG)
drop_c = [DROP_COLOR if d > 40 else WARN_COLOR if d > 25 else CONV_COLOR
          for d in drop_vals]
bars = ax.bar(drop_labels, drop_vals, color=drop_c, edgecolor=DARK_BG, width=0.55)
for bar, v in zip(bars, drop_vals):
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
            f"{v:.1f}%", ha="center", color="white", fontsize=9, fontweight="bold")
ax.set_title("Funnel Drop-off Rates", color="white", fontweight="bold")
ax.tick_params(colors="white"); ax.spines[:].set_color("#333355")
ax.set_ylabel("Drop-off %", color="white")
plt.setp(ax.get_xticklabels(), color="white", fontsize=8)

fig.suptitle("Marketing Funnel & Conversion Performance Dashboard  |  2023–2024",
             fontsize=16, fontweight="bold", color="white", y=1.01)
plt.savefig("outputs/07_funnel_dashboard.png", dpi=150, bbox_inches="tight",
            facecolor=fig.get_facecolor())
plt.close()
print("  ✅  Chart saved: outputs/07_funnel_dashboard.png")


# ════════════════════════════════════════════════════════════
# 6. INSIGHTS & RECOMMENDATIONS
# ════════════════════════════════════════════════════════════
best_ch_conv  = ch.sort_values("Conv_Rate", ascending=False).iloc[0]
best_ch_roas  = ch.sort_values("ROAS",      ascending=False).iloc[0]
worst_ch_conv = ch.sort_values("Conv_Rate", ascending=True).iloc[0]
worst_ch_cpa  = ch.dropna(subset=["CPA"]).sort_values("CPA", ascending=False).iloc[0]
worst_drop    = dict(zip(drop_labels, drop_vals))
max_drop_stage = max(worst_drop, key=worst_drop.get)
best_device   = dev.sort_values("Conv_Rate", ascending=False).iloc[0]
worst_device  = dev.sort_values("Conv_Rate", ascending=True).iloc[0]

print("\n" + "═"*64)
print("   💡  KEY INSIGHTS & RECOMMENDATIONS")
print("═"*64)
print(f"""
  1. TOP CHANNEL     ▶  '{best_ch_conv['Channel']}' leads conversion ({best_ch_conv['Conv_Rate']:.1f}%).
     → Scale budget allocation to this channel immediately.
     → Replicate its messaging framework in other channels.

  2. BEST ROI        ▶  '{best_ch_roas['Channel']}' delivers {best_ch_roas['ROAS']:.1f}x ROAS.
     → Highest return on spend — prioritize in budget reviews.
     → Build automated bidding strategies to maximize reach.

  3. WORST CHANNEL   ▶  '{worst_ch_conv['Channel']}' converts at only {worst_ch_conv['Conv_Rate']:.1f}%.
     → Audit creatives, targeting, and landing page alignment.
     → Consider pausing or reallocating budget if no improvement.

  4. BIGGEST DROP-OFF ▶ '{max_drop_stage}' stage has the highest drop ({worst_drop[max_drop_stage]:.1f}%).
     → Review lead qualification criteria and scoring models.
     → Add nurturing sequences between this stage transition.

  5. DEVICE INSIGHT  ▶  '{best_device['Device']}' converts best ({best_device['Conv_Rate']:.1f}%).
     → Optimize landing pages and CTAs for {best_device['Device'].lower()} users.
     → '{worst_device['Device']}' underperforms — fix UX/speed for this device.

  6. COST EFFICIENCY ▶  '{worst_ch_cpa['Channel']}' has highest CPA (${worst_ch_cpa['CPA']:,.0f}).
     → Review bid strategy and audience targeting for this channel.
     → Set CPA caps to prevent budget overspend.

  7. REVENUE GROWTH  ▶  Monthly revenue shows seasonal spikes — leverage them.
     → Pre-load campaign budgets 2 weeks before peak months.
     → Use retargeting to re-engage MQLs who didn't convert.
""")
print("═"*64)
print("  ✅  All outputs saved in → outputs/ folder")
print("═"*64)
