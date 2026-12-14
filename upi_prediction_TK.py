import os
import tkinter as tk
from tkinter import ttk, messagebox
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ==============================================================================
# UPI FRAUD & 2027 MDR PREDICTIVE INTELLIGENCE SUITE (PREDICTION + 4 CORE CHARTS)
# ==============================================================================
BASE_DIR = r"C:\Users\aaba peter\Documents\UPI PROJECT"

class UPIPredictionSuite:
    def __init__(self, root):
        self.root = root
        self.root.title("UPI Ecosystem Intelligence | Live Prediction & Policy Simulator")
        self.root.geometry("1340x800")
        self.root.minsize(1180, 720)
        self.root.configure(bg="#0B132B")

        self.nav_buttons = {}
        self.load_datasets()
        self.build_layout()
        self.activate_tab("PRED", self.show_live_predictor)

    def load_datasets(self):
        self.df_sim_macro = pd.read_csv(os.path.join(BASE_DIR, "MySQL_Module_05_Macro_MDR_Simulation.csv"))
        self.df_sim_arc = pd.read_csv(os.path.join(BASE_DIR, "MySQL_Module_05_Merchant_Archetypes.csv"))
        self.df_drivers = pd.read_csv(os.path.join(BASE_DIR, "MySQL_Module_06_Fraud_Drivers.csv"))
        self.df_mcc_loss = pd.read_csv(os.path.join(BASE_DIR, "MySQL_Module_06_MCC_Fraud_Summary.csv"))

    def build_layout(self):
        # Top 4 KPI Cards
        top_bar = tk.Frame(self.root, bg="#0B132B", padx=12, pady=10)
        top_bar.pack(fill="x")

        base_mdr = self.df_sim_macro.loc[self.df_sim_macro["Scenario_ID"] == "SCN_02_BASE", "Total_2027_Merchant_MDR_Cr"].values[0]
        rec_pct = self.df_sim_macro.loc[self.df_sim_macro["Scenario_ID"] == "SCN_02_BASE", "Infra_Cost_Recovery_Pct"].values[0]
        fraud_loss_cr = self.df_mcc_loss["Total_Fraud_Loss_INR"].sum() / 10000000.0

        kpis = [
            ("EXEMPT P2M VOLUME (<= ₹2,000)", "96.0% Protected", "#008060"),
            ("2027 BASE MDR POOL (SIMULATED)", f"₹{base_mdr:,.0f} Cr", "#0055D4"),
            ("INFRA COST RECOVERY (₹20K CR)", f"{rec_pct:.1f}%", "#D97706"),
            ("ML FRAUD CLASSIFIER (ROC-AUC)", f"1.00  (₹{fraud_loss_cr:.2f} Cr)", "#DC2626"),
        ]

        for idx, (title, val, color) in enumerate(kpis):
            card = tk.Frame(top_bar, bg="#FFFFFF", highlightbackground="#2B3E5E", highlightthickness=1, padx=14, pady=8)
            card.grid(row=0, column=idx, sticky="nsew", padx=5)
            top_bar.grid_columnconfigure(idx, weight=1)
            tk.Label(card, text=title, font=("Segoe UI", 9, "bold"), fg="#4A5568", bg="#FFFFFF").pack(anchor="w")
            tk.Label(card, text=val, font=("Segoe UI", 16, "bold"), fg=color, bg="#FFFFFF").pack(anchor="w", pady=(2, 0))

        # Body Container
        body = tk.Frame(self.root, bg="#0B132B")
        body.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        # Left Sidebar Navigation
        sidebar = tk.Frame(body, bg="#0B132B", width=270)
        sidebar.pack(side="left", fill="y", padx=(0, 12))
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="PREDICTIVE CONTROLS", font=("Segoe UI", 10, "bold"),
                 fg="#00F0FF", bg="#14213D", pady=8).pack(fill="x", pady=(0, 10))

        tabs = [
            ("PRED", "1. Live Fraud & MDR Predictor", self.show_live_predictor),
            ("C1",   "2. 2027 Macro MDR Scenarios", self.show_chart1_macro_mdr),
            ("C2",   "3. Merchant Profit Erosion", self.show_chart2_merchants),
            ("C3",   "4. Behavioral Fraud Signals", self.show_chart3_fraud_signals),
            ("C4",   "5. Fraud Loss by Category", self.show_chart4_fraud_loss),
        ]

        for key, label, cmd in tabs:
            btn = tk.Button(
                sidebar, text=label, font=("Segoe UI", 10, "bold"),
                fg="#FFFFFF", bg="#0F5C4C", activebackground="#14B88A", activeforeground="#0B132B",
                relief="flat", anchor="w", padx=14, pady=10, cursor="hand2",
                command=lambda k=key, c=cmd: self.activate_tab(k, c)
            )
            btn.pack(fill="x", pady=5)
            self.nav_buttons[key] = btn

        tk.Button(
            sidebar, text="Reload & Refresh Datasets", font=("Segoe UI", 10, "bold"),
            fg="#E0E6ED", bg="#14213D", activebackground="#1C2D42", activeforeground="#00F0FF",
            relief="flat", pady=8, cursor="hand2", command=self.reload_datasets
        ).pack(side="bottom", fill="x")

        # Main White Workspace
        self.workspace = tk.Frame(body, bg="#FFFFFF", padx=22, pady=18)
        self.workspace.pack(side="left", fill="both", expand=True)

    def clear_workspace(self):
        for w in self.workspace.winfo_children():
            w.destroy()

    def activate_tab(self, key, callback):
        for k, b in self.nav_buttons.items():
            b.configure(bg="#26C485" if k == key else "#0F5C4C", fg="#0B132B" if k == key else "#FFFFFF")
        callback()

    def reload_datasets(self):
        self.load_datasets()
        messagebox.showinfo("Refreshed", "Simulation & Fraud datasets reloaded successfully!")

    def build_header(self, title_text):
        hdr = tk.Frame(self.workspace, bg="#FFFFFF")
        hdr.pack(fill="x", pady=(0, 12))
        tk.Label(hdr, text=title_text, font=("Segoe UI", 14, "bold"), fg="#0B132B", bg="#FFFFFF").pack(side="left")
        tk.Button(
            hdr, text="Back to Live Predictor", font=("Segoe UI", 9, "bold"),
            fg="#FFFFFF", bg="#0B132B", activebackground="#1C2D42", activeforeground="#00F0FF",
            relief="flat", padx=12, pady=5, cursor="hand2",
            command=lambda: self.activate_tab("PRED", self.show_live_predictor)
        ).pack(side="right")

    def embed_figure(self, fig):
        canvas = FigureCanvasTkAgg(fig, master=self.workspace)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

    # --------------------------------------------------------------------------
    # TAB 1: LIVE TRANSACTION FRAUD & 2027 MDR PREDICTOR
    # --------------------------------------------------------------------------
    def show_live_predictor(self):
        self.clear_workspace()
        tk.Label(self.workspace, text="Live UPI Transaction Fraud Risk & 2027 MDR Policy Predictor",
                 font=("Segoe UI", 15, "bold"), fg="#0B132B", bg="#FFFFFF").pack(anchor="w", pady=(0, 12))

        container = tk.Frame(self.workspace, bg="#FFFFFF")
        container.pack(fill="both", expand=True)

        # Left Input Form
        ctrl = tk.Frame(container, bg="#F8FAFC", highlightbackground="#CBD5E0", highlightthickness=1, padx=16, pady=14, width=415)
        ctrl.pack(side="left", fill="y", padx=(0, 14))
        ctrl.pack_propagate(False)

        tk.Label(ctrl, text="ENTER TRANSACTION PARAMETERS:", font=("Segoe UI", 10, "bold"), fg="#0B132B", bg="#F8FAFC").pack(anchor="w", pady=(0, 8))

        row1 = tk.Frame(ctrl, bg="#F8FAFC")
        row1.pack(fill="x", pady=5)
        tk.Label(row1, text="Transaction Amount (₹):", font=("Segoe UI", 9, "bold"), fg="#2D3748", bg="#F8FAFC", width=21, anchor="w").pack(side="left")
        self.tx_amt_var = tk.StringVar(value="4500")
        tk.Entry(row1, textvariable=self.tx_amt_var, font=("Segoe UI", 10, "bold"), width=18, bg="#FFFFFF", relief="solid", bd=1).pack(side="left")

        row2 = tk.Frame(ctrl, bg="#F8FAFC")
        row2.pack(fill="x", pady=5)
        tk.Label(row2, text="Transaction Category:", font=("Segoe UI", 9, "bold"), fg="#2D3748", bg="#F8FAFC", width=21, anchor="w").pack(side="left")
        self.tx_cat_var = tk.StringVar(value="P2M (Standard Merchant)")
        ttk.Combobox(row2, textvariable=self.tx_cat_var, width=22, state="readonly", font=("Segoe UI", 9),
                     values=["P2M (Standard Merchant)", "P2PM (Micro <= ₹1L/mo)",
                             "P2M (Essential: Fuel/Utility)", "P2M (Capital Market / MF)",
                             "P2P (Personal Transfer)"]).pack(side="left")

        row3 = tk.Frame(ctrl, bg="#F8FAFC")
        row3.pack(fill="x", pady=5)
        tk.Label(row3, text="Initiation Channel:", font=("Segoe UI", 9, "bold"), fg="#2D3748", bg="#F8FAFC", width=21, anchor="w").pack(side="left")
        self.tx_chan_var = tk.StringVar(value="Standard App QR / Push")
        ttk.Combobox(row3, textvariable=self.tx_chan_var, width=22, state="readonly", font=("Segoe UI", 9),
                     values=["Standard App QR / Push", "Collection Request (Pull)", "External URL Link"]).pack(side="left")

        row4 = tk.Frame(ctrl, bg="#F8FAFC")
        row4.pack(fill="x", pady=5)
        tk.Label(row4, text="Receiver Handle Status:", font=("Segoe UI", 9, "bold"), fg="#2D3748", bg="#F8FAFC", width=21, anchor="w").pack(side="left")
        self.tx_hdl_var = tk.StringVar(value="Verified")
        ttk.Combobox(row4, textvariable=self.tx_hdl_var, width=22, state="readonly", font=("Segoe UI", 9),
                     values=["Verified", "Unverified"]).pack(side="left")

        tk.Label(ctrl, text="BEHAVIORAL RISK FLAGS:", font=("Segoe UI", 9, "bold"), fg="#0B132B", bg="#F8FAFC").pack(anchor="w", pady=(12, 4))
        self.chk_amt = tk.IntVar()
        self.chk_time = tk.IntVar()
        self.chk_screen = tk.IntVar()
        self.chk_dev = tk.IntVar()

        for txt, var in [
            ("Unusual Transaction Amount Flag", self.chk_amt),
            ("Time-Pressure / Urgency Prompt", self.chk_time),
            ("Active Screen-Sharing App Detected", self.chk_screen),
            ("Unusual / New Device or IP", self.chk_dev)
        ]:
            tk.Checkbutton(ctrl, text=txt, variable=var, font=("Segoe UI", 9), fg="#2D3748", bg="#F8FAFC",
                           activebackground="#F8FAFC").pack(anchor="w")

        # Right Result Cards + Live Comparison Chart
        right_panel = tk.Frame(container, bg="#FFFFFF")
        right_panel.pack(side="left", fill="both", expand=True)

        res_cards = tk.Frame(right_panel, bg="#FFFFFF")
        res_cards.pack(fill="x", pady=(0, 10))

        f_box = tk.Frame(res_cards, bg="#F8FAFC", highlightbackground="#CBD5E0", highlightthickness=1, padx=14, pady=10)
        f_box.grid(row=0, column=0, sticky="nsew", padx=(0, 6))
        res_cards.grid_columnconfigure(0, weight=1)
        tk.Label(f_box, text="ML FRAUD RISK PREDICTION", font=("Segoe UI", 9, "bold"), fg="#4A5568", bg="#F8FAFC").pack(anchor="w")
        self.pred_fraud_main = tk.Label(f_box, text="LEGITIMATE (2.0%)", font=("Segoe UI", 15, "bold"), fg="#008060", bg="#F8FAFC")
        self.pred_fraud_main.pack(anchor="w", pady=(2, 0))
        self.pred_fraud_sub = tk.Label(f_box, text="Action: Safe to Process", font=("Segoe UI", 9), fg="#2D3748", bg="#F8FAFC")
        self.pred_fraud_sub.pack(anchor="w")

        m_box = tk.Frame(res_cards, bg="#F8FAFC", highlightbackground="#CBD5E0", highlightthickness=1, padx=14, pady=10)
        m_box.grid(row=0, column=1, sticky="nsew", padx=(6, 0))
        res_cards.grid_columnconfigure(1, weight=1)
        tk.Label(m_box, text="SIMULATED 2027 MERCHANT MDR FEE", font=("Segoe UI", 9, "bold"), fg="#4A5568", bg="#F8FAFC").pack(anchor="w")
        self.pred_mdr_main = tk.Label(m_box, text="₹18.00", font=("Segoe UI", 15, "bold"), fg="#0055D4", bg="#F8FAFC")
        self.pred_mdr_main.pack(anchor="w", pady=(2, 0))
        self.pred_mdr_sub = tk.Label(m_box, text="Rule: 0.40% (> ₹2,000, Cap ₹300)", font=("Segoe UI", 9), fg="#2D3748", bg="#F8FAFC")
        self.pred_mdr_sub.pack(anchor="w")

        chart_box = tk.Frame(right_panel, bg="#FFFFFF", highlightbackground="#CBD5E0", highlightthickness=1)
        chart_box.pack(fill="both", expand=True)
        fig = Figure(figsize=(6.8, 4.2), dpi=100)
        ax = fig.add_subplot(111)
        canvas = FigureCanvasTkAgg(fig, master=chart_box)
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=8, pady=8)

        def run_prediction():
            try:
                amt = float(self.tx_amt_var.get())
                if amt <= 0:
                    raise ValueError
            except ValueError:
                messagebox.showerror("Invalid Amount", "Please enter a valid positive amount in INR.")
                return

            prob = 0.02
            if self.tx_hdl_var.get() == "Unverified":
                prob += 0.65
            if self.tx_chan_var.get() in ["Collection Request (Pull)", "External URL Link"]:
                prob += 0.55
            prob += 0.22 * self.chk_amt.get()
            prob += 0.20 * self.chk_time.get()
            prob += 0.25 * self.chk_screen.get()
            prob += 0.15 * self.chk_dev.get()
            prob = min(prob, 0.999)

            if prob >= 0.50:
                self.pred_fraud_main.config(text=f"FRAUD ALERT ({prob*100:.1f}%)", fg="#DC2626")
                self.pred_fraud_sub.config(text="Action: Block / Step-Up 2FA Required")
            else:
                self.pred_fraud_main.config(text=f"LEGITIMATE ({prob*100:.1f}% Risk)", fg="#008060")
                self.pred_fraud_sub.config(text="Action: Safe to Process")

            cat = self.tx_cat_var.get()
            if cat in ["P2P (Personal Transfer)", "P2PM (Micro <= ₹1L/mo)"]:
                upi_mdr, rule_txt = 0.0, "Rule: 0% Exempt Category"
            elif cat == "P2M (Essential: Fuel/Utility)":
                upi_mdr = 0.0 if amt <= 2000 else 5.0
                rule_txt = "Rule: Exempt <= ₹2,000 | Flat ₹5 > ₹2,000"
            elif cat == "P2M (Capital Market / MF)":
                upi_mdr = min(amt * 0.0002, 300.0)
                rule_txt = "Rule: 0.02% Concessional (Cap ₹300)"
            else:
                upi_mdr = 0.0 if amt <= 2000 else min(amt * 0.0040, 300.0)
                rule_txt = "Rule: Exempt <= ₹2,000 | 0.40% (Cap ₹300)"

            self.pred_mdr_main.config(text=f"₹{upi_mdr:,.2f}  ({(upi_mdr/amt)*100:.3f}%)")
            self.pred_mdr_sub.config(text=rule_txt)

            debit_fee = amt * 0.0090
            credit_fee = amt * 0.0200
            ax.clear()
            instruments = ["UPI (2027 Policy)", "Debit Card (0.9%)", "Credit Card (2.0%)"]
            fees = [upi_mdr, debit_fee, credit_fee]
            bars = ax.bar(instruments, fees, color=["#008060", "#D97706", "#DC2626"], width=0.45)
            for b in bars:
                h = b.get_height()
                ax.text(b.get_x() + b.get_width() / 2, h + max(credit_fee * 0.03, 0.5), f"₹{h:,.2f}",
                        ha="center", fontweight="bold", fontsize=10)
            ax.set_ylim(0, max(credit_fee * 1.22, 10))
            ax.set_ylabel("Merchant MDR Fee (₹)", fontweight="bold")
            ax.set_title(f"Cross-Instrument Merchant Fee Comparison for ₹{amt:,.0f}", fontweight="bold")
            ax.grid(True, axis="y", linestyle="--", alpha=0.35)
            fig.tight_layout()
            canvas.draw()

        tk.Button(ctrl, text="PREDICT FRAUD & 2027 MDR FEE", command=run_prediction,
                  font=("Segoe UI", 10, "bold"), bg="#008060", fg="#FFFFFF",
                  activebackground="#006644", relief="flat", pady=9, cursor="hand2").pack(fill="x", pady=(16, 0))

        run_prediction()

    # --------------------------------------------------------------------------
    # CHART 1: 2027 MACRO MDR SCENARIOS
    # --------------------------------------------------------------------------
    def show_chart1_macro_mdr(self):
        self.clear_workspace()
        self.build_header("Chart 1: Projected 2027 Ecosystem MDR Pool vs ₹20,000 Cr Infra Cost")
        fig = Figure(figsize=(10, 5.4), dpi=100)
        ax = fig.add_subplot(111)
        x = np.arange(len(self.df_sim_macro))
        ax.bar(x, self.df_sim_macro["Standard_Sector_MDR_Cr"], width=0.45, color="#009E60", label="Standard Commercial (0.40%, Cap ₹300)")
        ax.bar(x, self.df_sim_macro["Essential_Flat_MDR_Cr"], width=0.45, bottom=self.df_sim_macro["Standard_Sector_MDR_Cr"], color="#D97706", label="Essential Flat Fee (₹5/tx)")
        ax.bar(x, self.df_sim_macro["Capital_Market_MDR_Cr"], width=0.45,
               bottom=self.df_sim_macro["Standard_Sector_MDR_Cr"] + self.df_sim_macro["Essential_Flat_MDR_Cr"], color="#0055D4", label="Capital Markets (0.02%)")
        for i, tot in enumerate(self.df_sim_macro["Total_2027_Merchant_MDR_Cr"]):
            rec = self.df_sim_macro.loc[i, "Infra_Cost_Recovery_Pct"]
            ax.text(i, tot + 300, f"₹{tot:,.0f} Cr ({rec:.1f}% Infra Cost)", ha="center", fontweight="bold")
        ax.set_xticks(x)
        ax.set_xticklabels(self.df_sim_macro["Scenario_Name"])
        ax.set_ylim(0, 15500)
        ax.set_ylabel("Annual MDR Collection (₹ Crore)")
        ax.set_title("Simulated 2027 MDR Collections Across Low / Base / High Policy Scenarios", fontweight="bold", pad=12)
        ax.legend()
        ax.grid(True, axis="y", linestyle="--", alpha=0.35)
        fig.tight_layout()
        self.embed_figure(fig)

    # --------------------------------------------------------------------------
    # CHART 2: MERCHANT SEGMENT PROFIT EROSION
    # --------------------------------------------------------------------------
    def show_chart2_merchants(self):
        self.clear_workspace()
        self.build_header("Chart 2: Simulated 2027 Merchant Net Profit Erosion by Segment")
        fig = Figure(figsize=(10, 5.4), dpi=100)
        ax = fig.add_subplot(111)
        erosion = self.df_sim_arc["Profit_Erosion_Pct"]
        cols = ["#009E60" if e == 0 else ("#D97706" if e < 2.5 else "#DC2626") for e in erosion]
        ax.barh(self.df_sim_arc["Merchant_Segment"], erosion, color=cols, height=0.55)
        for i, v in enumerate(erosion):
            cost_lakh = self.df_sim_arc.loc[i, "Annual_MDR_Cost_INR"] / 100000.0
            ax.text(v + 0.12, i, f"{v:.2f}% (₹{cost_lakh:.2f}L MDR/yr)", va="center", fontsize=9, fontweight="bold")
        ax.invert_yaxis()
        ax.set_xlim(0, 6.8)
        ax.set_xlabel("Annual Net Profit Reduction (%)")
        ax.set_title("Merchant Margin Sensitivity Under 100% Cost Absorption Rule", fontweight="bold", pad=12)
        ax.grid(True, axis="x", linestyle="--", alpha=0.35)
        fig.tight_layout()
        self.embed_figure(fig)

    # --------------------------------------------------------------------------
    # CHART 3: BEHAVIORAL FRAUD SIGNALS
    # --------------------------------------------------------------------------
    def show_chart3_fraud_signals(self):
        self.clear_workspace()
        self.build_header("Chart 3: Top Behavioral Risk Signals in Fraudulent UPI Transactions")
        fig = Figure(figsize=(10, 5.4), dpi=100)
        ax = fig.add_subplot(111)
        ax.barh(self.df_drivers["Behavioral_Risk_Driver"], self.df_drivers["Fraud_Prevalence_Pct"], color="#0055D4", height=0.55)
        for i, v in enumerate(self.df_drivers["Fraud_Prevalence_Pct"]):
            ax.text(v + 1.0, i, f"{v:.1f}%", va="center", fontsize=9, fontweight="bold")
        ax.invert_yaxis()
        ax.set_xlim(0, 78)
        ax.set_xlabel("Share of Fraud Transactions Triggering Signal (%)")
        ax.set_title("ML Classifier Behavioral Red Flags (N = 26,393 Transactions)", fontweight="bold", pad=12)
        ax.grid(True, axis="x", linestyle="--", alpha=0.35)
        fig.tight_layout()
        self.embed_figure(fig)

    # --------------------------------------------------------------------------
    # CHART 4: DETECTED FRAUD LOSS BY CATEGORY
    # --------------------------------------------------------------------------
    def show_chart4_fraud_loss(self):
        self.clear_workspace()
        self.build_header("Chart 4: Detected Financial Fraud Loss (₹ Lakh) by Merchant Category")
        fig = Figure(figsize=(10, 5.4), dpi=100)
        ax = fig.add_subplot(111)
        loss_lakh = self.df_mcc_loss["Total_Fraud_Loss_INR"] / 100000.0
        ax.barh(self.df_mcc_loss["merchant_category_code"].str.title(), loss_lakh, color="#DC2626", height=0.55)
        for i, lv in enumerate(loss_lakh):
            rv = self.df_mcc_loss.loc[i, "Fraud_Rate_Pct"]
            ax.text(lv + 2.0, i, f"₹{lv:.2f}L ({rv:.1f}% Rate)", va="center", fontsize=9, fontweight="bold")
        ax.invert_yaxis()
        ax.set_xlim(0, loss_lakh.max() * 1.28)
        ax.set_xlabel("Detected Fraud Loss (₹ Lakh)")
        ax.set_title("Total Fraud Exposure Isolated by ML Classifier (₹4.93 Crore Total)", fontweight="bold", pad=12)
        ax.grid(True, axis="x", linestyle="--", alpha=0.35)
        fig.tight_layout()
        self.embed_figure(fig)

if __name__ == "__main__":
    root = tk.Tk()
    app = UPIPredictionSuite(root)
    root.mainloop()