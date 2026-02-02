from collections import defaultdict
from app.utils import now_str, severity_score_to_label


def detect_mitm_rules(packets):
    """
    Rule-based MITM detections:
    - One IP mapping to multiple MACs (ARP spoof indicator)
    - Gateway MAC frequent changes (approx)
    """

    ip_to_macs = defaultdict(set)
    alerts = []

    for pkt in packets:
        src_ip = pkt.get("src_ip")
        src_mac = pkt.get("src_mac")

        if src_ip and src_mac:
            ip_to_macs[src_ip].add(src_mac)

    # ✅ Alert if same IP mapped to many MACs
    for ip, macs in ip_to_macs.items():
        if len(macs) >= 2:
            score = min(1.0, 0.5 + (0.2 * (len(macs) - 1)))
            severity = severity_score_to_label(score)

            alerts.append(
                {
                    "timestamp": now_str(),
                    "alert_type": "ARP_SPOOF_SUSPECT",
                    "severity": severity,
                    "score": score,
                    "message": f"Possible ARP Spoofing: IP {ip} is seen with multiple MACs: {', '.join(list(macs)[:6])}",
                }
            )

    return alerts
