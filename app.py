import streamlit as st
import json
from datetime import datetime

st.set_page_config(page_title="CipherGuard Threat Analyzer", layout="centered")

st.title("🛡️ CipherGuard Threat Intelligence Dashboard")
st.write("Simulated zero-day threat analysis engine (offline mode)")

# Input section
cve_input = st.text_input("Enter CVE / Threat ID", placeholder="e.g. CVE-2024-12345")

asset_inventory = st.text_area(
    "Asset Inventory (comma separated)",
    placeholder="e.g. Windows Server 2019, Ubuntu 22.04, Apache Web Server"
)

if st.button("Analyze Threat"):

    if not cve_input:
        st.warning("Please enter a CVE or threat ID.")
    else:
        assets = [a.strip() for a in asset_inventory.split(",") if a.strip()]

        # Mock intelligence mapping (offline simulation)
        mitre_mapping = {
            "tactic": "Initial Access",
            "technique": "Exploit Public-Facing Application (T1190)"
        }

        severity_score = 9.1 if "windows" in asset_inventory.lower() else 7.4

        response = {
            "threat_id": cve_input,
            "severity": severity_score,
            "affected_assets": assets if assets else ["Unknown assets"],
            "attack_vector": "Remote network exploitation via vulnerable service exposure",
            "mitre_mapping": mitre_mapping,
            "remediation_steps": [
                "1. Immediately isolate affected systems from the network.",
                "2. Apply latest security patches from vendor advisory.",
                "3. Disable or restrict public-facing access to vulnerable service.",
                "4. Enable enhanced logging and monitor lateral movement attempts.",
                "5. Conduct full vulnerability scan across environment."
            ],
            "executive_summary": (
                "A high-risk vulnerability has been identified that may allow remote attackers "
                "to gain unauthorized access to exposed systems. Immediate patching and isolation "
                "of affected assets is strongly recommended. Delayed remediation significantly increases "
                "the risk of lateral movement and data compromise."
            ),
            "generated_at": datetime.utcnow().isoformat() + "Z"
        }

        st.subheader("📊 Threat Analysis Output")
        st.json(response)

        st.success("Analysis complete (simulated intelligence model).")