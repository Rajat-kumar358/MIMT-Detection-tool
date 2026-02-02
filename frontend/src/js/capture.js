// Live Capture Page Script
// Calls backend capture API and prints response in output

async function startCapture() {
    const output = document.getElementById("output");
    output.innerText = "⏳ Capturing packets... Please wait...";

    const interfaceIndex = document.getElementById("iface").value.trim();
    const packetLimit = parseInt(document.getElementById("limit").value);
    const durationSeconds = parseInt(document.getElementById("duration").value);

    const body = {
        interface_index: interfaceIndex,
        packet_limit: packetLimit,
        duration_seconds: durationSeconds,
    };

    try {
        const res = await apiPost("/capture/start", body);

        if (!res.ok) {
            output.innerText =
                "❌ Capture Failed\n\n" +
                JSON.stringify(res, null, 2) +
                "\n\n✅ Tip: Run PowerShell as Administrator.";
            return;
        }

        output.innerText =
            "✅ Capture Completed Successfully ✅\n\n" +
            JSON.stringify(res, null, 2) +
            "\n\n➡️ Now go to Alerts / ML Analysis pages to see results.";

    } catch (err) {
        output.innerText =
            "❌ Error communicating with backend\n\n" +
            String(err) +
            "\n\n✅ Make sure backend is running: python run.py";
    }
}