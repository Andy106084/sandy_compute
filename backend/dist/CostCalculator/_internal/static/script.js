document.getElementById("calcForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const submitBtn = document.getElementById("submitBtn");
  submitBtn.textContent = "計算中...";
  submitBtn.disabled = true;

  const formData = new FormData();
  formData.append(
    "total_cumulative",
    document.getElementById("totalCumulative").value
  );
  formData.append(
    "finance_deduction",
    document.getElementById("financeDeduction").value
  );
  formData.append(
    "amortization",
    document.getElementById("amortization").value
  );
  formData.append("mgmt_fee_percent", document.getElementById("mgmtFee").value);
  formData.append("tax_percent", document.getElementById("taxPercent").value);

  try {
    const response = await fetch("/api/calculate", {
      method: "POST",
      body: formData,
    });

    if (!response.ok) {
      throw new Error("Calculation failed");
    }

    const data = await response.json();
    displayResults(data);
  } catch (error) {
    alert("發生錯誤: " + error.message);
  } finally {
    submitBtn.textContent = "開始計算";
    submitBtn.disabled = false;
  }
});

function displayResults(data) {
  const resultsSection = document.getElementById("resultsSection");
  const stepsContainer = document.getElementById("stepsContainer");
  const finalAmount = document.getElementById("finalAmount");

  stepsContainer.innerHTML = "";
  resultsSection.classList.remove("hidden");

  data.steps.forEach((step) => {
    const stepDiv = document.createElement("div");
    stepDiv.className = "step-card";
    stepDiv.innerHTML = `
            <div class="step-number">${step.step}</div>
            <div class="step-title">${step.title}</div>
            <div class="step-desc">${step.description}</div>
            <div class="step-math">${step.math}</div>
        `;
    stepsContainer.appendChild(stepDiv);
  });

  const lastStep = data.steps[data.steps.length - 1];
  finalAmount.textContent = lastStep.result.toLocaleString();
}
