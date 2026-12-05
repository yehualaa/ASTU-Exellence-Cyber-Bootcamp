# AEC Cyber Bootcamp — Day 1 Assignment: Information Security Risk Assessment

| Field | Details |
| :--- | :--- |
| **Student Name** | Yehualeshet Temesgen |
| **Institution** | Adama Science and Technology University (ASTU) |
| **Student ID** | `ugr/40753/18` |
| **Date** | December 4, 2026 |

---

## Overview

```text
[ 1. ASSET: ASTU Student Portal ] ──▶ [ 2. RISK: Phishing & Shared Logins ] ──▶ [ 3. SAFEGUARD: MFA & Role Separation ]
```

---

## 1. Selected Information Asset & Why It Needs Protection

For this assessment, I selected the **ASTU Student Portal & Grade Management System**. At Adama Science and Technology University, this platform serves as the central hub where students register for semester courses, check academic standing, and view official exam results, while instructors and registrar staff enter and approve grades.

This asset requires strong protection because it stores sensitive personal records alongside official academic transcripts. If the data inside this system were leaked or altered, it would directly damage student privacy, disrupt graduation clearance, and harm the academic credibility of ASTU degrees.

---

## 2. Risk Breakdown: Threat, Vulnerability, and Impact

Even when the portal software itself is well built, everyday human habits and administrative shortcuts can create serious security gaps. Below is a realistic risk scenario involving the grade management workflow:

| Component | Description |
| :--- | :--- |
| **Plausible Threat** | **Targeted Phishing Attack:** An external attacker—or an opportunistic insider—sends a convincing fake email disguised as an urgent *"ASTU ICT Password Expiry Notice"* to lecturers right before final semester grade submission deadlines. |
| **Human / Process Vulnerability** | **Lack of Phishing Awareness & Informal Credential Sharing:** Busy instructors who have not received regular security training may click the fake link and enter their login details. Additionally, an informal habit where lecturers share account credentials with teaching assistants or lab coordinators to help upload lab marks widens the exposure. |
| **Likely Impact** | **Unauthorized Grade Manipulation & Data Exposure:** Using stolen instructor credentials, an attacker could secretly alter student grades, download personal student records, or lock legitimate faculty out during critical grading windows—leading to disciplinary disputes and loss of institutional trust. |

---

## 3. Recommended Safeguard & CIA Triad Connection

* **Practical Safeguard:** Enforce **Multi-Factor Authentication (MFA)** on all faculty and registrar accounts, paired with strict **Role-Based Access Control (RBAC)** so teaching assistants use their own limited-privilege accounts rather than borrowing an instructor's login.
* **Connection to the CIA Triad:** This safeguard primarily protects **Integrity** and **Confidentiality**. Even if a lecturer falls for a phishing email and gives away their password, MFA blocks the attacker from logging in and tampering with official grades (preserving *Integrity*) or viewing private student records (preserving *Confidentiality*). Eliminating password sharing also creates clear audit trails showing exactly who entered or modified each grade.

---

## Reasoning & Questions for the Next Session

* **Reasoning:** Technical defenses alone cannot stop breaches if everyday processes allow password sharing; combining MFA with proper role separation addresses both human error and workflow habits.
* **Question 1:** During busy exam weeks at ASTU, how can ICT enforce Multi-Factor Authentication without slowing down lecturers who have poor mobile network reception on campus?
* **Question 2:** When a phishing incident occurs due to credential sharing, how should university policy balance user accountability with better administrative support for faculty?
