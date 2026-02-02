// Dashboard Script
// Loads dashboard stats + recent alerts

async function loadDashboard() {
    const data = await apiGet("/dashboard");

    if (!data || !data.ok) {
        alert("❌ Dashboard load failed. Is backend running at 127.0.0.1:5000 ?");
        return;
    }

    document.getElementById("packetsStat").innerText = data.stats.packets ? ? 0;
    document.getElementById("alertsStat").innerText = data.stats.alerts ? ? 0;
    document.getElementById("mlStat").innerText = data.stats.ml_predictions ? ? 0;

    const tbody = document.getElementById("recentAlertsBody");
    tbody.innerHTML = "";

    if (!data.recent_alerts || data.recent_alerts.length === 0) {
        tbody.innerHTML = `
      <tr>
        <td colspan="5" style="color:#94a3b8;">
          ✅ No recent alerts. Start a capture from Live Capture.
        </td>
      </tr>
    `;
        return;
    }

    data.recent_alerts.forEach((a) => {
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

// Auto-load
loadDashboard();