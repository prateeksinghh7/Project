import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.io as pio

sns.set_theme(style="whitegrid")

def calculate_emi_analysis():
    print("--- Python Data Science EMI Analyzer ---")

    try:
        principal = float(input("Enter Principal Loan Amount (e.g., 500000): "))
        rate_annual = float(input("Enter Annual Interest Rate % (e.g., 8.5): "))
        tenure_years = float(input("Enter Tenure in Years (e.g., 5): "))
    except EOFError:

        print("\n Non-interactive environment detected (EOFError).")
        print(" Using DEFAULT values to generate report:")
        print("   - Principal: 500,000")
        print("   - Rate: 8.5%")
        print("   - Tenure: 5 Years\n")
        principal = 500000.0
        rate_annual = 8.5
        tenure_years = 5.0
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return
    months = int(tenure_years * 12)
    rate_monthly = rate_annual / (12 * 100)
    emi = principal * rate_monthly * ((1 + rate_monthly) ** months) / (((1 + rate_monthly) ** months) - 1)

    print("\n" + "="*40)
    print(f" Monthly EMI: {emi:,.2f}")
    print("="*40 + "\n")

    schedule_data = []
    remaining_balance = principal

    for m in range(1, months + 1):
        interest_payment = remaining_balance * rate_monthly
        principal_payment = emi - interest_payment
        remaining_balance -= principal_payment

        if remaining_balance < 0:
            remaining_balance = 0

        schedule_data.append({
            "Month": m,
            "Principal Payment": principal_payment,
            "Interest Payment": interest_payment,
            "Total Payment": emi,
            "Remaining Balance": remaining_balance
        })
    df = pd.DataFrame(schedule_data)

    df['Year'] = np.ceil(df['Month'] / 12).astype(int)

    print("--- Generated Amortization Schedule (First 5 Months) ---")
    print(df.head().to_string(index=False))
    print("\n... (See charts for full analysis) ...\n")

    plt.figure(figsize=(10, 6))

    df_melted = df.melt(id_vars=['Month'], value_vars=['Principal Payment', 'Interest Payment'],
                        var_name='Component', value_name='Amount')

    sns.lineplot(data=df_melted, x='Month', y='Amount', hue='Component', linewidth=2.5)

    plt.title(f'Loan Repayment Curve ({tenure_years} Years)', fontsize=15)
    plt.xlabel('Month', fontsize=12)
    plt.ylabel('Amount (Currency)', fontsize=12)
    plt.legend(title='Payment Component')

    print(" Displaying Matplotlib/Seaborn Chart...")
    plt.show()

    total_payment = df['Total Payment'].sum()
    total_interest = df['Interest Payment'].sum()
    pie_data = pd.DataFrame({
        'Category': ['Principal Amount', 'Total Interest'],
        'Amount': [principal, total_interest]
    })

    fig = px.pie(pie_data, values='Amount', names='Category',
                 title='Total Cost Breakdown (Interactive)',
                 color_discrete_sequence=px.colors.sequential.RdBu,
                 hole=0.4)

    fig.update_traces(textposition='inside', textinfo='percent+label')

    print(" Displaying Plotly Interactive Chart...")
    fig.show()

if __name__ == "__main__":
    calculate_emi_analysis()