def calculate_steps(total_cumulative: int, finance_deduction: int, management_fee_percent: float, amortization: int, tax_percent: float):
    """
    Performs the 5-step calculation.
    Returns a list of steps with descriptions and results.
    """
    steps = []

    # Step 1: Initial Value
    steps.append({
        "step": 1,
        "title": "初始值 (總累計值)",
        "description": f"輸入的總累計值",
        "math": f"{total_cumulative:,}",
        "result": total_cumulative
    })

    # Step 2: Deduct Finance Dept Deduction
    step2_res = total_cumulative - finance_deduction
    steps.append({
        "step": 2,
        "title": "扣除 財務部提供扣除金額",
        "description": f"扣除輸入的金額: {finance_deduction:,}",
        "math": f"{total_cumulative:,} - {finance_deduction:,} = {step2_res:,}",
        "result": step2_res
    })

    # Step 3: Add Management Fee
    # Rounding logic: standard rounding
    mgmt_fee = step2_res * (management_fee_percent / 100)
    mgmt_fee_rounded = int(mgmt_fee + 0.5) # Manual rounding for .5 cases
    step3_res = step2_res + mgmt_fee_rounded
    steps.append({
        "step": 3,
        "title": "加上 管理費",
        "description": f"加上 {management_fee_percent}% 管理費",
        "math": f"{step2_res:,} * {management_fee_percent}% ≈ {mgmt_fee_rounded:,} (加總: {step3_res:,})",
        "result": step3_res
    })

    # Step 4: Deduct Amortization
    step4_res = step3_res - amortization
    steps.append({
        "step": 4,
        "title": "扣除 各項攤提",
        "description": f"扣除輸入的各項攤提: {amortization:,}",
        "math": f"{step3_res:,} - {amortization:,} = {step4_res:,}",
        "result": step4_res
    })

    # Step 5: Add Tax
    tax = step4_res * (tax_percent / 100)
    tax_rounded = int(tax + 0.5)
    step5_res = step4_res + tax_rounded
    steps.append({
        "step": 5,
        "title": "加上 營業稅 (最終結果)",
        "description": f"加上 {tax_percent}% 營業稅",
        "math": f"{step4_res:,} * {tax_percent}% ≈ {tax_rounded:,} (最終: {step5_res:,})",
        "result": step5_res
    })

    return steps
