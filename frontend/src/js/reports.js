// Reports Page Script
// Loads reports summary from backend and prints it

async function loadReportSummary() {
    const repOut = document.getElementById("repOut");
    repOut.innerText = "⏳ Loading report...";

    try {
        const res = await apiGet("/reports/summary");

        if (!res || !res.ok) {
            repOut.innerText =
                "❌ Failed to load report.\n\n" +
                JSON.stringify(res, null, 2);
            return;
        }

        repOut.innerText = JSON.stringify(res, null, 2);

    } catch (err) {
        repOut.innerText =
            "❌ Error fetching report summary\n\n" +
            String(err) +
            "\n\n✅ Make sure backend is running: python run.py";
    }
}

// Auto-load on page open
loadReportSummary();