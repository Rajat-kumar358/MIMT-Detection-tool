// Alerts Page Script
// Loads latest alerts from backend and renders inside table

async function loadAlerts() {
    const res = await apiGet("/alerts");

    const tbody = document.getElementById("alertsBody");
    tbody.innerHTML = "";

    if (!res || !res.ok) {
        tbody.innerHTML = `
      <tr>
        <td colspan="5" style="color:#94a3b8;">
          ❌ Failed to load alerts. Make sure backend is running at 127.0.0.1:5000
        </td>
      </tr>
    `;
        return;
    }

    if (!res.alerts || res.alerts.length === 0) {
        tbody.innerHTML = `
      <tr>
        <td colspan="5" style="color:#94a3b8;">
          ✅ No alerts generated yet. Start capture from Live Capture page.
        </td>
      </tr>
    `;
        return;
    }

    res.alerts.forEach((a) => {
        const sev = (a.severity || "LOW").toLowerCase();

        const tr = document.createElement("tr");
        tr.innerHTML = `
      <td>${a.timestamp || "-"}</td>
      <td>${a.alert_type || "-"}</td>
      <td><span class="badge ${sev}">${a.severity || "LOW"}</span></td>
      <td>${(a.score ?? 0).toFixed(2)}</td>
      <td>${a.message || "-"}</td>
    `;
        tbody.appendChild(tr);
    });
}

// Auto-load when page opens
loadAlerts();