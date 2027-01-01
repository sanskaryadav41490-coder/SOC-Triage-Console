
# Local IP reputation checker
# Uses only a local demo list. No external network requests.

IP_REPUTATION = {
    "203.0.113.99": {
        "status": "suspicious",
        "reason": "Synthetic demo indicator used in the brute-force scenario"
    }
}


def check_ip_reputation(ip_address: str):
    if not ip_address:
        return {
            "ip": ip_address,
            "status": "unknown",
            "reason": "No IP address provided"
        }

    result = IP_REPUTATION.get(ip_address)

    if result:
        return {
            "ip": ip_address,
            "status": result["status"],
            "reason": result["reason"],
            "source": "local_demo_list"
        }

    return {
        "ip": ip_address,
        "status": "unknown",
        "reason": "IP address not found in local reputation list",
        "source": "local_demo_list"
    }
