import numpy as np


def extract_features(packets):
    """
    Convert packet list into numeric feature vector for ML.
    Very simple baseline features:
    - avg length
    - unique src IP count
    - unique dst IP count
    - unique MAC count
    - protocol variety
    """
    if not packets:
        return np.array([[0, 0, 0, 0, 0]], dtype=float)

    lengths = [p.get("length", 0) for p in packets]
    src_ips = set([p.get("src_ip") for p in packets if p.get("src_ip")])
    dst_ips = set([p.get("dst_ip") for p in packets if p.get("dst_ip")])
    macs = set([p.get("src_mac") for p in packets if p.get("src_mac")]) | set([p.get("dst_mac") for p in packets if p.get("dst_mac")])
    protos = set([p.get("protocol") for p in packets if p.get("protocol")])

    avg_len = float(np.mean(lengths)) if lengths else 0.0

    features = np.array(
        [[avg_len, len(src_ips), len(dst_ips), len(macs), len(protos)]],
        dtype=float,
    )
    return features
