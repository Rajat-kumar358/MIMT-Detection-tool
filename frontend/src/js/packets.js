// Packets Viewer Script
// Fetch last 300 packets from backend

async function loadPackets() {
    const res = await apiGet("/packets");

    const tbody = document.getElementById("packetsBody");
    tbody.innerHTML = "";

    if (!res || !res.ok) {
        tbody.innerHTML = `
      <tr>
        <td colspan="8" style="color:#94a3b8;">
          ❌ Failed to load packets. Make sure backend is running.
        </td>
      </tr>
    `;
        return;
    }

    if (!res.packets || res.packets.length === 0) {
        tbody.innerHTML = `
      <tr>
        <td colspan="8" style="color:#94a3b8;">
          ✅ No packets stored yet. Start capture from Live Capture page.
        </td>
      </tr>
    `;
        return;
    }

    res.packets.forEach((p) => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
      <td>${p.id ?? "-"}</td>
      <td>${p.timestamp ?? "-"}</td>
      <td>${p.src_ip ?? "-"}</td>
      <td>${p.dst_ip ?? "-"}</td>
      <td>${p.src_mac ?? "-"}</td>
      <td>${p.dst_mac ?? "-"}</td>
      <td>${p.protocol ?? "-"}</td>
      <td>${p.length ?? 0}</td>
    `;
        tbody.appendChild(tr);
    });
}

// Auto load on open
loadPackets();