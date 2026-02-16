// Dashboard Script
// Loads dashboard stats + recent alerts

async function loadDashboard() {
    console.log("✅ Dashboard loading...");

    var data = await apiGet("/dashboard");
    console.log("✅ Dashboard API:", data);

    if (!data || !data.ok) {
        alert("❌ Dashboard load failed. Is backend running at 127.0.0.1:5000 ?");
        return;
    }

    // ✅ Safe stats extraction (NO optional chaining)
    var stats = data.stats || {};

    document.getElementById("packetsStat").innerText =
        stats.packets !== undefined && stats.packets !== null ? stats.packets : 0;

    document.getElementById("alertsStat").innerText =
        stats.alerts !== undefined && stats.alerts !== null ? stats.alerts : 0;

    document.getElementById("mlStat").innerText =
        stats.ml_predictions !== undefined && stats.ml_predictions !== null ? stats.ml_predictions : 0;

    var tbody = document.getElementById("recentAlertsBody");
    tbody.innerHTML = "";

    if (!data.recent_alerts || data.recent_alerts.length === 0) {
        tbody.innerHTML =
            '<tr><td colspan="5" style="color:#94a3b8;">✅ No recent alerts. Start a capture from Live Capture.</td></tr>';
        return;
    }

    data.recent_alerts.forEach(function(a) {
        var sev = (a.severity || "LOW").toLowerCase();

        var tr = document.createElement("tr");
        tr.innerHTML =
            "<td>" + (a.timestamp || "-") + "</td>" +
            "<td>" + (a.alert_type || "-") + "</td>" +
            '<td><span class="badge ' + sev + '">' + (a.severity || "LOW") + "</span></td>" +
            "<td>" + ((a.score !== undefined && a.score !== null) ? Number(a.score).toFixed(2) : "0.00") + "</td>" +
            "<td>" + (a.message || "-") + "</td>";

        tbody.appendChild(tr);
    });
}

// Auto-load
loadDashboard();