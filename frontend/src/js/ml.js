// ML Analysis Script
// Loads ML prediction history

async function loadMLHistory() {
    console.log("✅ Loading ML history...");

    var data = await apiGet("/ml/history");
    console.log("✅ ML History API:", data);

    if (!data || !data.ok) {
        alert("❌ ML history load failed. Backend not responding.");
        return;
    }

    var tbody = document.getElementById("mlHistoryBody");
    if (!tbody) {
        console.error("❌ Missing mlHistoryBody in ml-analysis.html");
        return;
    }

    tbody.innerHTML = "";

    if (!data.history || data.history.length === 0) {
        tbody.innerHTML =
            '<tr><td colspan="4" style="color:#94a3b8;">✅ No ML predictions yet. Run Live Capture first.</td></tr>';
        return;
    }

    data.history.forEach(function(row) {
        var tr = document.createElement("tr");

        tr.innerHTML =
            "<td>" + (row.timestamp || "-") + "</td>" +
            "<td>" + ((row.anomaly_score !== undefined && row.anomaly_score !== null) ? Number(row.anomaly_score).toFixed(3) : "0.000") + "</td>" +
            "<td>" + (row.label || "-") + "</td>" +
            "<td>" + (row.details || "-") + "</td>";

        tbody.appendChild(tr);
    });
}

loadMLHistory();