// ML Analysis Page Script
// Loads ML predictions history from backend

async function loadMLHistory() {
    const res = await apiGet("/ml/history");

    const tbody = document.getElementById("mlBody");
    tbody.innerHTML = "";

    if (!res || !res.ok) {
        tbody.innerHTML = `
      <tr>
        <td colspan="4" style="color:#94a3b8;">
          ❌ Failed to load ML history. Ensure backend is running.
        </td>
      </tr>
    `;
        return;
    }

    if (!res.history || res.history.length === 0) {
        tbody.innerHTML = `
      <tr>
        <td colspan="4" style="color:#94a3b8;">
          ✅ No ML predictions yet. Run Live Capture first.
        </td>
      </tr>
    `;
        return;
    }

    res.history.forEach((x) => {
        const risk = (x.anomaly_score ? ? 0).toFixed(2);
        const badge = x.label === "ANOMALY" ? "high" : "low";

        const tr = document.createElement("tr");
        tr.innerHTML = `
      <td>${x.timestamp || "-"}</td>
      <td>${risk}</td>
      <td><span class="badge ${badge}">${x.label || "-"}</span></td>
      <td>${x.details || "-"}</td>
    `;
        tbody.appendChild(tr);
    });
}

// Auto-load on page open
loadMLHistory();