from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():

    name = "Navaneeth Sivaprasad"
    full_name = "Navaneeth Andezhath Sivaprasad"
    title = "Cybersecurity Operations Analyst"
    subtitle = "Endpoint Security & Application Security"
    location = "Toronto, ON, Canada"
    email = "navaneeth.as22295@gmail.com"
    phone = "+1 437-808-2639"
    linkedin = "https://linkedin.com/in/navaneeth-andezhath-sivaprasad"
    summary = ("Cybersecurity professional with hands-on experience in endpoint security "
               "operations and incident response within enterprise environments. Proven ability "
               "to monitor and triage security events across SIEM platforms, perform root cause "
               "analysis, and implement permanent solutions aligned with NIST and MITRE ATT&CK frameworks.")
    availability = "Available for shift work including weekends & statutory holidays"

    stats = [
        ("4+",  "Years Experience"),
        ("30%", "Faster Incident Triage"),
        ("1M+", "Customer Records Protected"),
        ("5+",  "Client Environments Managed"),
    ]

    experience = [
        {
            "title": "Cybersecurity Analyst",
            "subtitle": "Endpoint Security & SOC Operations",
            "company": "Navs Technologies",
            "location": "Canada",
            "dates": "May 2025 – Aug 2025",
            "current": True,
            "bullets": [
                "Reduced incident escalation time by 30% via playbook-driven triage workflows in Splunk SIEM across shift-based SOC operations.",
                "Improved detection accuracy by 25% by correlating Windows Event Logs, Linux syslogs, and network telemetry to minimize false positives.",
                "Strengthened root cause analysis by performing deep-dive firewall and network indicator analysis (DNS, HTTP/HTTPS, TCP/IP).",
                "Enhanced investigation continuity by 40% by escalating validated incidents to Tier 2 with complete evidence packages aligned with NIST.",
                "Identified 15+ recurring alert patterns contributing to SIEM tuning recommendations, reducing alert noise in production.",
            ],
            "tags": ["Splunk SIEM", "CrowdStrike", "NIST", "MITRE ATT&CK", "Incident Response", "TCP/IP"],
        },
        {
            "title": "Application Developer",
            "subtitle": "Application Security & Endpoint Operations",
            "company": "Manappuram Finance Ltd.",
            "location": "India",
            "dates": "Jan 2021 – Nov 2023",
            "current": False,
            "bullets": [
                "Hardened production application security, reducing undetected security events by an estimated 35% on a high-volume digital loan platform.",
                "Cut recurring vulnerability incidents by 40% over 12 months through structured root cause analysis and permanent remediation.",
                "Mitigated critical application-layer threats by applying secure coding (.NET / PL-SQL) to eliminate SQL injection and input validation flaws.",
                "Secured API integrations across 10+ internal and third-party services using authentication controls and encrypted communication (REST, HTTPS).",
                "Protected PII and financial data for 1M+ customer records by enforcing data protection controls within enterprise systems.",
            ],
            "tags": ["C#", ".NET Core", "SQL Server", "RBAC", "OWASP", "REST API", "PL/SQL"],
        },
    ]

    projects = [
        {
            "type": "SOC Lab",
            "dates": "Sept – Oct 2025",
            "title": "SOC Monitoring & Endpoint Security Simulation",
            "description": ("Simulated enterprise SOC operations by analyzing SIEM alerts, triaging endpoint "
                            "and network incidents, documenting investigation steps, and closing cases end-to-end "
                            "— mirroring Tier 1/Tier 2 handoff workflows."),
            "tags": ["Splunk", "SIEM", "Playbooks", "Incident Response"],
        },
        {
            "type": "Threat Lab",
            "dates": "Dec 2025 – Jan 2026",
            "title": "Network Traffic & Threat Surface Analysis",
            "description": ("Identified abnormal traffic patterns through packet-level analysis "
                            "(TCP/IP, DNS, HTTP/HTTPS). Mapped discovered indicators to MITRE ATT&CK TTPs, "
                            "strengthening threat surface awareness."),
            "tags": ["Wireshark", "MITRE ATT&CK", "TCP/IP", "Threat Analysis"],
        },
    ]

    skills = [
        ("Endpoint Security",  ["CrowdStrike Falcon", "Windows Defender", "Wireshark", "Autopsy", "FireEye (Study)", "Illumio (Study)"]),
        ("SIEM & Monitoring",  ["Splunk SIEM", "Alert Triage", "Log Correlation", "Event Prioritization", "False Positive Reduction"]),
        ("Networking",         ["TCP/IP", "DNS", "HTTP/HTTPS", "VPN", "OSI Model", "Firewall Log Analysis"]),
        ("Frameworks",         ["MITRE ATT&CK", "NIST", "ISO 27001", "OWASP", "Information Security Mgmt"]),
        ("Operating Systems",  ["Windows (Event Logs, AD)", "Linux (Syslog, CLI)", "AIX (Awareness)"]),
        ("Dev & Scripting",    ["Python", "C# / .NET Core", "PL/SQL", "JavaScript", "REST APIs", "Git"]),
    ]

    education = [
        ("Postgraduate Certificate — Cybersecurity",           "Sault College, Ontario, Canada",                     "Jan 2024 – Aug 2025"),
        ("B.Tech — Electronics & Communication Engineering",   "Ahalia School of Engineering & Technology, India",   "June 2012 – May 2016"),
    ]

    certifications = [
        ("CompTIA Security+",           "Active — validates network security, threat management & risk identification"),
        ("ISC2 CISSP Pathway",          "Actively pursuing CISSP certification"),
        ("VB.NET Programming Certificate", "Microsoft .NET ecosystem proficiency"),
        ("JavaScript Certificate",      "Client-side attack vectors & API security controls"),
    ]

    return render_template(
        "index.html",
        name=name,
        full_name=full_name,
        title=title,
        subtitle=subtitle,
        location=location,
        email=email,
        phone=phone,
        linkedin=linkedin,
        summary=summary,
        availability=availability,
        stats=stats,
        experience=experience,
        projects=projects,
        skills=skills,
        education=education,
        certifications=certifications,
    )

if __name__ == "__main__":
    app.run(debug=True)
