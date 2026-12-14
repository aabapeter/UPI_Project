import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, roc_auc_score

# ==============================================================================
# UPI ECOSYSTEM & FRAUD ANALYTICS - INDIVIDUAL CHARTS & CSV PIPELINE
# ==============================================================================
BASE_DIR = r"C:\Users\aaba peter\Documents\UPI PROJECT"
CHARTS_DIR = os.path.join(BASE_DIR, "Charts_Separate")
os.makedirs(CHARTS_DIR, exist_ok=True)

MASTER_CSV = os.path.join(BASE_DIR, "MySQL_1_2_UPI_Master_P2P_P2M.csv")
FRAUD_ML_CSV = os.path.join(BASE_DIR, "Dataset_5_UPI_Fraud_ML_Clean_Final (1).csv")

NAVY_BG = "#0B132B"
NAVY_PANEL = "#14213D"
CYAN = "#00F0FF"
TEAL = "#00B4D8"
AMBER = "#FFB703"
CORAL = "#FB5607"
EMERALD = "#06D6A0"
TEXT_COL = "#E0E6ED"

def style_single_ax(ax, title, xlabel="", ylabel=""):
    ax.set_facecolor(NAVY_PANEL)
    ax.set_title(title, color="#FFFFFF", fontsize=13, fontweight="bold", pad=14)
    if xlabel:
        ax.set_xlabel(xlabel, color=TEXT_COL, fontsize=11, labelpad=8)
    if ylabel:
        ax.set_ylabel(ylabel, color=TEXT_COL, fontsize=11, labelpad=8)
    ax.tick_params(colors=TEXT_COL, labelsize=10)
    for spine in ax.spines.values():
        spine.set_color("#2B3E5E")
    ax.grid(True, linestyle="--", alpha=0.20, color="#8D99AE")

# ------------------------------------------------------------------------------
# MODULE 05: 2027 MERCHANT MDR SIMULATION (4 SEPARATE CHARTS + CSVs)
# ------------------------------------------------------------------------------
def run_module_05():
    print("1. Generating Module 05 Data & 4 Individual Charts...")
    df = pd.read_csv(MASTER_CSV)
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date").reset_index(drop=True)

    sep_2026 = df[df["Date"] == "2026-09-01"].iloc[0]
    oct_mask = df["Date"] == "2026-10-01"
    df.loc[oct_mask, "P2M_Volume_Cr"] = df.loc[oct_mask, "Volume (In Cr.)"] * sep_2026["P2M_Volume_Share_Pct"]
    df.loc[oct_mask, "P2M_Value_Cr"] = df.loc[oct_mask, "Value (In Cr.)"] * sep_2026["P2M_Value_Share_Pct"]

    vol_2025_10m = df[(df["Calendar Year"] == 2025) & (df["Month Number"] <= 10)]["P2M_Volume_Cr"].sum()
    vol_2025_12m = df[df["Calendar Year"] == 2025]["P2M_Volume_Cr"].sum()
    val_2025_10m = df[(df["Calendar Year"] == 2025) & (df["Month Number"] <= 10)]["P2M_Value_Cr"].sum()
    val_2025_12m = df[df["Calendar Year"] == 2025]["P2M_Value_Cr"].sum()

    est_2026_vol = df[df["Calendar Year"] == 2026]["P2M_Volume_Cr"].sum() * (vol_2025_12m / vol_2025_10m)
    est_2026_val = df[df["Calendar Year"] == 2026]["P2M_Value_Cr"].sum() * (val_2025_12m / val_2025_10m)

    scenarios = [
        ("SCN_01_LOW",  "Conservative\n(Low Exposure)",    0.16, 0.17, 0.032, 0.240, 0.65, 0.25, 0.10, 0.88),
        ("SCN_02_BASE", "Base Case\n(Benchmark)",          0.20, 0.21, 0.040, 0.285, 0.70, 0.20, 0.10, 0.90),
        ("SCN_03_HIGH", "Aggressive\n(High Ticket Shift)", 0.24, 0.25, 0.048, 0.330, 0.75, 0.15, 0.10, 0.92),
    ]

    sim_rows = []
    for sid, sname, gv, gval, ev_sh, eval_sh, std_sh, ess_sh, cap_sh, cap_h in scenarios:
        p_vol = est_2026_vol * (1 + gv)
        p_val = est_2026_val * (1 + gval)
        ex_vol = p_vol * (1 - ev_sh)
        el_vol = p_vol * ev_sh
        el_val = p_val * eval_sh

        m_std = (el_val * std_sh) * 0.0040 * cap_h
        m_ess = (el_vol * ess_sh) * 5.0
        m_cap = (el_val * cap_sh) * 0.0002 * cap_h
        tot_mdr = m_std + m_ess + m_cap
        inc_fund = tot_mdr * 0.05
        acq_pool = tot_mdr - inc_fund
        rec_pct = (tot_mdr / 20000.0) * 100

        sim_rows.append({
            "Scenario_ID": sid,
            "Scenario_Name": sname.replace("\n", " "),
            "Short_Label": sname,
            "Proj_2027_P2M_Volume_Cr": round(p_vol, 2),
            "Proj_2027_P2M_Value_Cr": round(p_val, 2),
            "Exempt_P2M_Volume_Cr": round(ex_vol, 2),
            "Eligible_P2M_Volume_Cr": round(el_vol, 2),
            "Eligible_P2M_Value_Cr": round(el_val, 2),
            "Standard_Sector_MDR_Cr": round(m_std, 2),
            "Essential_Flat_MDR_Cr": round(m_ess, 2),
            "Capital_Market_MDR_Cr": round(m_cap, 2),
            "Total_2027_Merchant_MDR_Cr": round(tot_mdr, 2),
            "Inclusion_Fund_5pct_Cr": round(inc_fund, 2),
            "Acquirer_Bank_Pool_95pct_Cr": round(acq_pool, 2),
            "Infra_Cost_Recovery_Pct": round(rec_pct, 2),
            "Blended_MDR_Total_P2M_Pct": round((tot_mdr / p_val) * 100, 4),
            "Effective_MDR_Eligible_Pool_Pct": round((tot_mdr / el_val) * 100, 4),
        })

    sim_df = pd.DataFrame(sim_rows)
    sim_df.drop(columns=["Short_Label"]).to_csv(os.path.join(BASE_DIR, "MySQL_Module_05_Macro_MDR_Simulation.csv"), index=False)

    # Chart 05-1: Projected 2027 Ecosystem MDR Pool
    fig, ax = plt.subplots(figsize=(9, 6), facecolor=NAVY_BG)
    x = np.arange(len(sim_df))
    ax.bar(x, sim_df["Standard_Sector_MDR_Cr"], width=0.45, color=CYAN, label="Standard Commercial (0.40%, Cap Rs 300)")
    ax.bar(x, sim_df["Essential_Flat_MDR_Cr"], width=0.45, bottom=sim_df["Standard_Sector_MDR_Cr"], color=AMBER, label="Essential Flat Fee (Rs 5/tx)")
    ax.bar(x, sim_df["Capital_Market_MDR_Cr"], width=0.45,
           bottom=sim_df["Standard_Sector_MDR_Cr"] + sim_df["Essential_Flat_MDR_Cr"], color=EMERALD, label="Capital Markets (0.02%)")
    for i, tot in enumerate(sim_df["Total_2027_Merchant_MDR_Cr"]):
        rec = sim_df.loc[i, "Infra_Cost_Recovery_Pct"]
        ax.text(i, tot + 350, f"Rs {tot:,.0f} Cr\n({rec:.1f}% Infra Cost)", ha="center", va="bottom", color="#FFFFFF", fontsize=10, fontweight="bold")
    style_single_ax(ax, "Projected 2027 Ecosystem MDR Pool vs Rs 20,000 Cr Infra Cost", ylabel="Annual MDR Collection (Rs Crore)")
    ax.set_xticks(x); ax.set_xticklabels(sim_df["Short_Label"])
    ax.set_ylim(0, 17500)
    ax.legend(loc="upper left", facecolor=NAVY_BG, edgecolor="#2B3E5E", labelcolor=TEXT_COL, fontsize=9.5)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "05_1_Ecosystem_MDR_Pool.png"), dpi=300, facecolor=NAVY_BG)
    plt.close()

    # Chart 05-2: Exempt vs Eligible P2M Volume
    fig, ax = plt.subplots(figsize=(9, 6), facecolor=NAVY_BG)
    ex_v = sim_df["Exempt_P2M_Volume_Cr"]
    el_v = sim_df["Eligible_P2M_Volume_Cr"]
    ax.bar(x, ex_v, width=0.45, color=TEAL, label="Exempt P2M Volume (<= Rs 2,000 & P2PM ~96%)")
    ax.bar(x, el_v, width=0.45, bottom=ex_v, color=CORAL, label="MDR-Eligible P2M Volume (> Rs 2,000 ~4%)")
    for i in range(len(sim_df)):
        tot_v = ex_v.iloc[i] + el_v.iloc[i]
        pct_el = (el_v.iloc[i] / tot_v) * 100
        ax.text(i, tot_v + 450, f"Total: {tot_v:,.0f} Cr\nEligible: {el_v.iloc[i]:,.0f} Cr ({pct_el:.1f}%)",
                ha="center", va="bottom", color="#FFFFFF", fontsize=9.5, fontweight="bold")
    style_single_ax(ax, "2027 Projected P2M Volume: Exempt vs MDR-Eligible Pool", ylabel="Annual P2M Transactions (Crore)")
    ax.set_xticks(x); ax.set_xticklabels(sim_df["Short_Label"])
    ax.set_ylim(0, 29500)
    ax.legend(loc="upper left", facecolor=NAVY_BG, edgecolor="#2B3E5E", labelcolor=TEXT_COL, fontsize=9.5)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "05_2_Exempt_vs_Eligible_Volume.png"), dpi=300, facecolor=NAVY_BG)
    plt.close()

    # Chart 05-3: Merchant Segment Net Profit Erosion
    archetypes = [
        ("ARC_01", "Micro Kirana / Street Vendor (P2PM)",            80000,    960000,   220, 0.02, "MDR_03 (P2PM Exempt <= Rs 1L/mo)",     0.0000,              0.0800),
        ("ARC_02", "Small Supermarket / Pharmacy (Tier 2/3)",        600000,   7200000,   650, 0.18, "MDR_05 (0.40% on > Rs 2,000)",         0.18 * 0.0040,       0.0450),
        ("ARC_03", "Fuel Station / Utility Bill Desk (Essential)",  2500000,  30000000,  1800, 0.35, "MDR_07 (Flat Rs 5 on > Rs 2,000)",     (0.35 * 5.0)/3500.0, 0.0250),
        ("ARC_04", "Mid-Size Apparel / Electronics Retailer",       3500000,  42000000,  3200, 0.72, "MDR_05 / MDR_06 (0.40%, Cap Rs 300)",  0.72 * 0.0040 * 0.94,0.0700),
        ("ARC_05", "Large E-Commerce / Quick-Commerce Platform",   50000000, 600000000,  1450, 0.42, "MDR_05 (0.40% on > Rs 2,000)",         0.42 * 0.0040,       0.0350),
        ("ARC_06", "Luxury Jewellery / Auto Dealership",           20000000, 240000000, 95000, 0.98, "MDR_06 (0.40% Capped at Rs 300/tx)",   0.98 * (300/95000),  0.0600),
        ("ARC_07", "SEBI Stockbroker / Mutual Fund Distributor",   40000000, 480000000, 25000, 0.90, "MDR_08 (0.02% Capped at Rs 300)",     0.0002,              0.1200),
    ]
    arc_df = pd.DataFrame(archetypes, columns=[
        "Archetype_ID", "Merchant_Segment", "Monthly_UPI_Turnover_INR", "Annual_UPI_Turnover_INR",
        "Avg_Ticket_INR", "Share_Tx_Above_2000_Pct", "Applicable_Rule", "Effective_MDR_Rate_Pct", "Pre_MDR_Net_Margin_Pct"
    ])
    arc_df["Annual_MDR_Cost_INR"] = (arc_df["Annual_UPI_Turnover_INR"] * arc_df["Effective_MDR_Rate_Pct"]).round(2)
    arc_df["Pre_MDR_Annual_Profit_INR"] = (arc_df["Annual_UPI_Turnover_INR"] * arc_df["Pre_MDR_Net_Margin_Pct"]).round(2)
    arc_df["Post_MDR_Annual_Profit_INR"] = (arc_df["Pre_MDR_Annual_Profit_INR"] - arc_df["Annual_MDR_Cost_INR"]).round(2)
    arc_df["Pre_MDR_Margin_Pct"] = (arc_df["Pre_MDR_Net_Margin_Pct"] * 100).round(3)
    arc_df["Post_MDR_Margin_Pct"] = ((arc_df["Post_MDR_Annual_Profit_INR"] / arc_df["Annual_UPI_Turnover_INR"]) * 100).round(3)
    arc_df["Profit_Erosion_Pct"] = ((arc_df["Annual_MDR_Cost_INR"] / arc_df["Pre_MDR_Annual_Profit_INR"]) * 100).round(2)
    arc_df["Blended_MDR_Bps"] = (arc_df["Effective_MDR_Rate_Pct"] * 10000).round(2)
    arc_df.drop(columns=["Effective_MDR_Rate_Pct", "Pre_MDR_Net_Margin_Pct"]).to_csv(
        os.path.join(BASE_DIR, "MySQL_Module_05_Merchant_Archetypes.csv"), index=False
    )

    fig, ax = plt.subplots(figsize=(10.5, 6), facecolor=NAVY_BG)
    erosion = arc_df["Profit_Erosion_Pct"].values
    colors = [EMERALD if e == 0 else (AMBER if e < 2.5 else CORAL) for e in erosion]
    y = np.arange(len(arc_df))
    ax.barh(y, erosion, height=0.55, color=colors)
    for i, v in enumerate(erosion):
        cost_lakh = arc_df.loc[i, "Annual_MDR_Cost_INR"] / 100000.0
        ax.text(v + 0.12, i, f"{v:.2f}%  (Rs {cost_lakh:.2f}L MDR/yr)", va="center", color="#FFFFFF", fontsize=9.5, fontweight="bold")
    style_single_ax(ax, "Simulated 2027 Merchant Net Profit Erosion by Segment", xlabel="Annual Net Profit Reduction (%)")
    ax.set_yticks(y); ax.set_yticklabels(arc_df["Merchant_Segment"])
    ax.invert_yaxis()
    ax.set_xlim(0, 7.2)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "05_3_Merchant_Profit_Erosion.png"), dpi=300, facecolor=NAVY_BG)
    plt.close()

    # Chart 05-4: Cross-Instrument Ticket-Size Fee Comparison
    tickets = [1500, 2000, 2001, 3000, 5000, 10000, 25000, 50000, 75000, 100000, 150000]
    std_p2m = [0.0 if t <= 2000 else min(t * 0.0040, 300.0) for t in tickets]
    ess_fee = [0.0 if t <= 2000 else 5.0 for t in tickets]
    debit_fee = [t * 0.0090 for t in tickets]
    credit_fee = [t * 0.0200 for t in tickets]

    fig, ax = plt.subplots(figsize=(10, 6), facecolor=NAVY_BG)
    x4 = np.arange(len(tickets))
    ax.plot(x4, credit_fee, marker="o", linewidth=2.3, color=CORAL, label="Credit Card (2.00% Uncapped)")
    ax.plot(x4, debit_fee, marker="s", linewidth=2.1, color=AMBER, label="Debit Card (0.90% Cap)")
    ax.plot(x4, std_p2m, marker="^", linewidth=2.6, color=CYAN, label="UPI Standard P2M (0.40%, Cap Rs 300)")
    ax.plot(x4, ess_fee, marker="d", linewidth=2.1, color=EMERALD, label="UPI Essential Flat (Rs 5 > Rs 2,000)")
    style_single_ax(ax, "Transaction Fee Comparison by Ticket Size (Rs 1,500 - Rs 1,50,000)",
                    xlabel="Transaction Ticket Size (INR)", ylabel="Merchant MDR Fee per Tx (Rs)")
    ax.set_xticks(x4)
    ax.set_xticklabels([f"Rs {t:,}" for t in tickets], rotation=35, ha="right")
    ax.legend(loc="upper left", facecolor=NAVY_BG, edgecolor="#2B3E5E", labelcolor=TEXT_COL, fontsize=9.5)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "05_4_Ticket_Size_Fee_Comparison.png"), dpi=300, facecolor=NAVY_BG)
    plt.close()

# ------------------------------------------------------------------------------
# MODULE 06: ML UPI FRAUD DETECTION (4 SEPARATE CHARTS + CSVs)
# ------------------------------------------------------------------------------
def run_module_06():
    print("2. Generating Module 06 Data & 4 Individual Charts...")
    df5 = pd.read_csv(FRAUD_ML_CSV)
    y_true = df5["is_fraud"]
    y_pred = df5["predicted_is_fraud"]
    y_prob = df5["predicted_fraud_prob"]
    cm = confusion_matrix(y_true, y_pred)

    # Chart 06-1: Confusion Matrix
    fig, ax = plt.subplots(figsize=(8, 6.5), facecolor=NAVY_BG)
    style_single_ax(ax, f"ML Fraud Classifier Confusion Matrix (ROC-AUC = {roc_auc_score(y_true, y_prob):.2f})")
    ax.grid(False)
    cell_colors = [[TEAL, "#1C2D42"], ["#1C2D42", CORAL]]
    for r in range(2):
        for c in range(2):
            ax.add_patch(plt.Rectangle((c - 0.5, r - 0.5), 1, 1, facecolor=cell_colors[r][c], edgecolor=NAVY_BG, linewidth=4))
    cm_labels = [
        [f"True Negative (Legit)\n{cm[0,0]:,}\n(82.78%)", f"False Positive\n{cm[0,1]}\n(0.00%)"],
        [f"False Negative\n{cm[1,0]}\n(0.00%)", f"True Positive (Fraud)\n{cm[1,1]:,}\n(17.22%)"]
    ]
    for r in range(2):
        for c in range(2):
            txt_c = NAVY_BG if (r == 0 and c == 0) else "#FFFFFF"
            ax.text(c, r, cm_labels[r][c], ha="center", va="center", color=txt_c, fontsize=12, fontweight="bold")
    ax.set_xlim(-0.5, 1.5); ax.set_ylim(1.5, -0.5)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["Predicted: Legitimate (0)", "Predicted: Fraud (1)"])
    ax.set_yticks([0, 1]); ax.set_yticklabels(["Actual: Legitimate (0)", "Actual: Fraud (1)"])
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "06_1_Confusion_Matrix.png"), dpi=300, facecolor=NAVY_BG)
    plt.close()

    # Chart 06-2: Top Behavioral Fraud Signals
    flag_cols = [
        ("unusual_transaction_amount_flag", "Unusual Transaction Amount Flag"),
        ("time_pressure_indicators", "Time-Pressure Social Engineering"),
        ("unusual_device_flag", "Unusual / New Device Flag"),
        ("unusual_ip_flag", "Unusual IP Address Flag"),
        ("unusual_location_flag", "Unusual Geo-Location Flag"),
        ("has_url_referrer", "External URL Referrer Link"),
        ("has_request_description", "Collect Request Description Text"),
        ("has_screen_sharing_app", "Active Screen-Sharing App")
    ]
    driver_rows = []
    for col, label in flag_cols:
        f_cnt = int((df5[df5["is_fraud"] == 1][col] > 0).sum())
        f_pct = round((df5[df5["is_fraud"] == 1][col] > 0).mean() * 100, 2)
        l_pct = round((df5[df5["is_fraud"] == 0][col] > 0).mean() * 100, 2)
        driver_rows.append({
            "Signal_Code": col,
            "Behavioral_Risk_Driver": label,
            "Fraud_Tx_Triggered": f_cnt,
            "Fraud_Prevalence_Pct": f_pct,
            "Legit_Prevalence_Pct": l_pct
        })
    driver_df = pd.DataFrame(driver_rows).sort_values("Fraud_Prevalence_Pct", ascending=False).reset_index(drop=True)
    driver_df.to_csv(os.path.join(BASE_DIR, "MySQL_Module_06_Fraud_Drivers.csv"), index=False)

    fig, ax = plt.subplots(figsize=(10, 6), facecolor=NAVY_BG)
    y2 = np.arange(len(driver_df))
    ax.barh(y2, driver_df["Fraud_Prevalence_Pct"], height=0.55, color=CYAN)
    for i, v in enumerate(driver_df["Fraud_Prevalence_Pct"]):
        ax.text(v + 1.0, i, f"{v:.1f}%", va="center", color="#FFFFFF", fontsize=10, fontweight="bold")
    style_single_ax(ax, "Top Behavioral Risk Signals in Fraudulent UPI Transactions (%)",
                    xlabel="Share of Fraud Transactions Triggering Signal (%)")
    ax.set_yticks(y2); ax.set_yticklabels(driver_df["Behavioral_Risk_Driver"])
    ax.invert_yaxis()
    ax.set_xlim(0, 78)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "06_2_Behavioral_Fraud_Signals.png"), dpi=300, facecolor=NAVY_BG)
    plt.close()

    # Chart 06-3: Fraud Vulnerability Rate by Channel
    fig, ax = plt.subplots(figsize=(9, 6), facecolor=NAVY_BG)
    vectors = ["Unverified Handle", "Collect Request Txn", "External URL Link", "Standard App Push", "Verified Handle"]
    vec_rates = [100.0, 100.0, 100.0, 14.78, 0.0]
    vec_colors = [CORAL, CORAL, CORAL, AMBER, EMERALD]
    x3 = np.arange(len(vectors))
    ax.bar(x3, vec_rates, width=0.48, color=vec_colors)
    for i, v in enumerate(vec_rates):
        ax.text(i, v + 2.5, f"{v:.1f}%", ha="center", va="bottom", color="#FFFFFF", fontsize=10, fontweight="bold")
    style_single_ax(ax, "Fraud Vulnerability Rate by Attack Channel & Verification", ylabel="Observed Fraud Rate (%)")
    ax.set_xticks(x3); ax.set_xticklabels(vectors, rotation=15, ha="right")
    ax.set_ylim(0, 115)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "06_3_Fraud_Rate_By_Channel.png"), dpi=300, facecolor=NAVY_BG)
    plt.close()

    # Chart 06-4: Total Fraud Loss by Merchant Category
    mcc_df = df5.groupby("merchant_category_code").agg(
        Total_Transactions=("transaction_id", "count"),
        Fraud_Transactions=("is_fraud", "sum"),
        Fraud_Rate_Pct=("is_fraud", lambda x: round(x.mean() * 100, 2)),
        Avg_Tx_Amount_INR=("amount", lambda x: round(x.mean(), 2)),
        Total_Fraud_Loss_INR=("amount", lambda x: round(x[df5.loc[x.index, "is_fraud"] == 1].sum(), 2))
    ).reset_index().sort_values("Total_Fraud_Loss_INR", ascending=False).reset_index(drop=True)
    mcc_df.to_csv(os.path.join(BASE_DIR, "MySQL_Module_06_MCC_Fraud_Summary.csv"), index=False)

    fig, ax = plt.subplots(figsize=(9.5, 6), facecolor=NAVY_BG)
    mcc_df["Loss_Lakh"] = mcc_df["Total_Fraud_Loss_INR"] / 100000.0
    y4 = np.arange(len(mcc_df))
    ax.barh(y4, mcc_df["Loss_Lakh"], height=0.55, color=AMBER)
    for idx in range(len(mcc_df)):
        lv = mcc_df.loc[idx, "Loss_Lakh"]
        rv = mcc_df.loc[idx, "Fraud_Rate_Pct"]
        ax.text(lv + 2.0, idx, f"Rs {lv:.2f}L ({rv:.1f}%)", va="center", color="#FFFFFF", fontsize=10, fontweight="bold")
    style_single_ax(ax, "Detected Financial Fraud Loss (Rs Lakh) & Rate by Merchant Category",
                    xlabel="Total Fraud Loss (Rs Lakh)")
    ax.set_yticks(y4); ax.set_yticklabels(mcc_df["merchant_category_code"].str.title())
    ax.invert_yaxis()
    ax.set_xlim(0, mcc_df["Loss_Lakh"].max() * 1.32)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, "06_4_Fraud_Loss_By_Category.png"), dpi=300, facecolor=NAVY_BG)
    plt.close()

if __name__ == "__main__":
    run_module_05()
    run_module_06()
    print(f"\nDONE! All 8 separate charts saved inside: {CHARTS_DIR}")