import subprocess
import json
from app.config import Config
from app.utils import now_str


def run_tshark_capture(interface_index=None, packet_limit=None, duration_seconds=None):
    """
    Captures packets using tshark and returns extracted fields as a list of dicts.
    Works on Windows with interface index (e.g. 5 for Wi-Fi).
    """
    iface = interface_index or Config.TSHARK_INTERFACE_INDEX
    limit = packet_limit or Config.CAPTURE_PACKET_LIMIT
    timeout = duration_seconds or Config.CAPTURE_TIMEOUT_SECONDS

    # ✅ Tshark JSON output
    cmd = [
        "tshark",
        "-i",
        str(iface),
        "-a",
        f"duration:{timeout}",
        "-c",
        str(limit),
        "-T",
        "json",
    ]

    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
        )

        if result.returncode != 0:
            return {
                "ok": False,
                "error": "Tshark capture failed",
                "details": result.stderr.strip(),
                "packets": [],
            }

        raw = result.stdout.strip()
        if not raw:
            return {"ok": True, "packets": [], "meta": {"captured_at": now_str()}}

        data = json.loads(raw)

        parsed_packets = []
        for p in data:
            layers = p.get("_source", {}).get("layers", {})

            ip_layer = layers.get("ip", {})
            eth_layer = layers.get("eth", {})
            frame_layer = layers.get("frame", {})
            proto_layer = layers.get("frame.protocols", [])

            src_ip = None
            dst_ip = None
            if isinstance(ip_layer, dict):
                src_ip = ip_layer.get("ip.src", [None])[0] if isinstance(ip_layer.get("ip.src"), list) else ip_layer.get("ip.src")
                dst_ip = ip_layer.get("ip.dst", [None])[0] if isinstance(ip_layer.get("ip.dst"), list) else ip_layer.get("ip.dst")

            src_mac = None
            dst_mac = None
            if isinstance(eth_layer, dict):
                src_mac = eth_layer.get("eth.src", [None])[0] if isinstance(eth_layer.get("eth.src"), list) else eth_layer.get("eth.src")
                dst_mac = eth_layer.get("eth.dst", [None])[0] if isinstance(eth_layer.get("eth.dst"), list) else eth_layer.get("eth.dst")

            length = None
            ts = now_str()

            if isinstance(frame_layer, dict):
                length_val = frame_layer.get("frame.len")
                if isinstance(length_val, list):
                    length_val = length_val[0]
                try:
                    length = int(length_val)
                except:
                    length = None

            protocol = "unknown"
            if isinstance(proto_layer, list) and len(proto_layer) > 0:
                protocol = proto_layer[0]
            elif isinstance(layers.get("frame.protocols"), str):
                protocol = layers.get("frame.protocols")

            parsed_packets.append(
                {
                    "timestamp": ts,
                    "src_ip": src_ip,
                    "dst_ip": dst_ip,
                    "src_mac": src_mac,
                    "dst_mac": dst_mac,
                    "protocol": protocol,
                    "length": length if length is not None else 0,
                    "info": "captured",
                }
            )

        return {"ok": True, "packets": parsed_packets, "meta": {"captured_at": now_str(), "count": len(parsed_packets)}}

    except Exception as e:
        return {"ok": False, "error": "Exception while capturing", "details": str(e), "packets": []}
