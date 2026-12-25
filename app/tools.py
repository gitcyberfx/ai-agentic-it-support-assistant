"""Safe demo diagnostics. No shell commands or device changes are performed."""
from datetime import datetime, timezone

def run_diagnostic(kind: str) -> dict:
    checks = {
        "network": {"check":"network_connectivity","status":"not_run","detail":"Demo only: connect an authorized diagnostic provider to inspect network state."},
        "dns": {"check":"dns_resolution","status":"not_run","detail":"Demo only: no DNS query was sent."},
        "storage": {"check":"storage_capacity","status":"not_run","detail":"Demo only: local disk usage was not inspected."},
    }
    if kind not in checks:
        return {"status":"unsupported","detail":"Only network, dns and storage demo checks are available."}
    return {**checks[kind],"timestamp":datetime.now(timezone.utc).isoformat(),"read_only":True}

SENSITIVE_ACTIONS={"reset_password","change_dns","delete_files","restart_service"}

def request_action(action: str, ticket_id: int) -> dict:
    if action not in SENSITIVE_ACTIONS:
        return {"status":"not_allowed","action":action}
    return {"status":"pending_approval","action":action,"ticket_id":ticket_id,
            "message":"No change has been made. Explicit authorized human approval is required."}
