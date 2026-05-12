
from datetime import date
from .orchestrator import BaseAgent
from .memory import save_vendor_memory, compare_with_previous_vendors


class InformationGatheringAgent(BaseAgent):

    def __init__(self):
        super().__init__("Information Gathering Agent")

    def run(self, input_data):

        vendor_id = input_data.get("vendor_identifier", "Unknown Vendor")

        risk_profile = "medium"

        if "low" in vendor_id.lower():
            risk_profile = "low"

        elif "high" in vendor_id.lower():
            risk_profile = "high"

        if risk_profile == "low":

            subcontractors = ["AWS", "Datadog"]

            audit_rights = "Explicit audit and access rights included in contract"

            exit_plan = "Documented and tested operational exit plan available"

            contractual_controls = "ISO27001, SOC2, GDPR clauses"

            outages = []

            ai_ethics_policy = True

        elif risk_profile == "high":

            subcontractors = []

            audit_rights = None

            exit_plan = None

            contractual_controls = ""

            outages = [
                "2023 outage",
                "2022 outage",
                "2021 outage"
            ]

            ai_ethics_policy = False

        else:

            subcontractors = []

            audit_rights = None

            exit_plan = (
                "90-day contractual exit period mentioned, "
                "but no tested operational exit plan found"
            )

            contractual_controls = "ISO27001 clauses"

            outages = [
                "2023 outage",
                "2022 outage"
            ]

            ai_ethics_policy = False

        input_data["gathered_info"] = {

            "risk_profile": risk_profile,

            "cloud_providers": ["AWS", "Azure"],

            "sourcing_model": "SaaS",

            "integrations": ["Salesforce", "Slack"],

            "uptime_reference": "99.9% uptime",

            "subcontractors_mentioned": subcontractors,

            "audit_rights_mentioned": audit_rights,

            "incident_reporting_process": "Dedicated portal",

            "exit_plan_details": exit_plan,

            "contractual_controls": contractual_controls,

            "infrastructure_clues": {

                "cloud_providers_detected": ["AWS", "Azure"],

                "hosting_type": "Hybrid Cloud",

                "saas_confirmation": True
            },

            "operational_info": {

                "claims_workflows_supported":
                    "Digital claims processing",

                "underwriting_automation":
                    "Limited automation",

                "delegated_authority_integrations":
                    ["Broker portal"],

                "bordereaux_processing":
                    "SFTP uploads"
            },

            "past_incidents_reputation": {

                "major_outages_reported": outages,

                "breaches_public": False
            },

            "ai_governance_signals": {

                "human_review_mentioned": True,

                "explainability_claims":
                    "Basic explainability available",

                "monitoring_in_place":
                    "Internal monitoring",

                "ai_ethics_policy_found":
                    ai_ethics_policy,

                "audit_logs_available":
                    "For user actions only",

                "soc2_certified": True,

                "iso27001_certified": True
            }
        }

        return input_data


class DataClassificationAgent(BaseAgent):

    def __init__(self):
        super().__init__("Data Classification Agent")

    def run(self, input_data):

        gathered_info = input_data.get("gathered_info", {})

        input_data["classified_vendor_data"] = {

            "dora_relevant_points": {

                "exit_plan":
                    gathered_info.get("exit_plan_details"),

                "subcontractor_register":
                    gathered_info.get(
                        "subcontractors_mentioned",
                        []
                    ),

                "audit_rights":
                    gathered_info.get(
                        "audit_rights_mentioned"
                    ),

                "incident_reporting":
                    gathered_info.get(
                        "incident_reporting_process"
                    ),

                "contractual_controls":
                    gathered_info.get(
                        "contractual_controls"
                    )
            },

            "infrastructure": {

                "hosting_type":
                    gathered_info.get(
                        "infrastructure_clues",
                        {}
                    ).get("hosting_type")
            },

            "operations": {

                "claims_workflows_supported":
                    gathered_info.get(
                        "operational_info",
                        {}
                    ).get(
                        "claims_workflows_supported"
                    ),

                "underwriting_automation":
                    gathered_info.get(
                        "operational_info",
                        {}
                    ).get(
                        "underwriting_automation"
                    ),

                "bordereaux_processing":
                    gathered_info.get(
                        "operational_info",
                        {}
                    ).get(
                        "bordereaux_processing"
                    )
            },

            "reputation": {

                "major_outages_reported":
                    gathered_info.get(
                        "past_incidents_reputation",
                        {}
                    ).get(
                        "major_outages_reported",
                        []
                    )
            },

            "ai_governance": {

                "human_review_mentioned":
                    gathered_info.get(
                        "ai_governance_signals",
                        {}
                    ).get(
                        "human_review_mentioned"
                    ),

                "ai_ethics_policy_found":
                    gathered_info.get(
                        "ai_governance_signals",
                        {}
                    ).get(
                        "ai_ethics_policy_found"
                    ),

                "audit_logs_available":
                    gathered_info.get(
                        "ai_governance_signals",
                        {}
                    ).get(
                        "audit_logs_available"
                    )
            }
        }

        return input_data


class AIGovernanceReviewer(BaseAgent):

    def __init__(self):
        super().__init__("AI Governance Reviewer")

    def run(self, input_data):

        ai_data = input_data.get(
            "classified_vendor_data",
            {}
        ).get("ai_governance", {})

        findings = []

        recommendations = []

        if not ai_data.get("ai_ethics_policy_found"):

            findings.append(
                "No AI ethics policy identified."
            )

            recommendations.append(
                "Request AI governance documentation."
            )

        audit_logs = str(
            ai_data.get("audit_logs_available", "")
        ).lower()

        if "only" in audit_logs:

            findings.append(
                "AI audit logs incomplete."
            )

            recommendations.append(
                "Request auditability for AI decisions."
            )

        input_data["ai_governance_report"] = {

            "status": "Review Complete",

            "findings": findings,

            "recommendations": recommendations
        }

        return input_data


class InsuranceOpsAnalyst(BaseAgent):

    def __init__(self):
        super().__init__("Insurance Operations Analyst")

    def run(self, input_data):

        ops_data = input_data.get(
            "classified_vendor_data",
            {}
        ).get("operations", {})

        reputation = input_data.get(
            "classified_vendor_data",
            {}
        ).get("reputation", {})

        findings = []

        recommendations = []

        if not ops_data.get(
            "claims_workflows_supported"
        ):

            findings.append(
                "Claims workflow support unclear."
            )

        outages = reputation.get(
            "major_outages_reported",
            []
        )

        if len(outages) >= 2:

            findings.append(
                "Multiple outages identified."
            )

            recommendations.append(
                "Review resilience controls."
            )

        input_data["insurance_ops_report"] = {

            "status": "Review Complete",

            "findings": findings,

            "recommendations": recommendations
        }

        return input_data


class DORAComplianceAnalyst(BaseAgent):

    def __init__(self):
        super().__init__("DORA Compliance Analyst")

    def run(self, input_data):

        dora_points = input_data.get(
            "classified_vendor_data",
            {}
        ).get("dora_relevant_points", {})

        gaps = []

        concerns = []

        recommendations = []

        exit_plan = dora_points.get("exit_plan")

        if not exit_plan:

            gaps.append(
                "Missing operational exit plan."
            )

            recommendations.append(
                "Require tested exit procedures."
            )

        elif "no tested operational" in str(exit_plan).lower():

            concerns.append(
                "Exit plan exists contractually but "
                "not operationally tested."
            )

        subcontractors = dora_points.get(
            "subcontractor_register",
            []
        )

        if len(subcontractors) == 0:

            concerns.append(
                "No subcontractor register identified."
            )

        if not dora_points.get("audit_rights"):

            gaps.append(
                "Audit rights missing."
            )

        controls = str(
            dora_points.get(
                "contractual_controls",
                ""
            )
        )

        if "GDPR" not in controls:

            concerns.append(
                "GDPR clauses not explicitly identified."
            )

        input_data["compliance_analysis"] = {

            "status": "Review Complete",

            "gaps": gaps,

            "concerns": concerns,

            "recommendations": recommendations
        }

        return input_data


class JudgeAgent(BaseAgent):

    def __init__(self):
        super().__init__("Judge Agent")

    def run(self, input_data):

        compliance = input_data.get(
            "compliance_analysis",
            {}
        )

        ai_report = input_data.get(
            "ai_governance_report",
            {}
        )

        ops_report = input_data.get(
            "insurance_ops_report",
            {}
        )

        total_issues = (
            len(compliance.get("gaps", []))
            + len(compliance.get("concerns", []))
            + len(ai_report.get("findings", []))
            + len(ops_report.get("findings", []))
        )

        if total_issues <= 2:
            risk = "Low"

        elif total_issues <= 5:
            risk = "Moderate"

        else:
            risk = "High"

        input_data["judge_agent_assessments"] = {

            "overall_operational_risk": risk,

            "total_issues_identified": total_issues
        }

        return input_data


class FinalReportAgent(BaseAgent):

    def __init__(self):
        super().__init__("Final Report Agent")

    def run(self, input_data):

        compliance = input_data.get(
            "compliance_analysis",
            {}
        )

        judge = input_data.get(
            "judge_agent_assessments",
            {}
        )

        gaps = compliance.get("gaps", [])

        concerns = compliance.get("concerns", [])

        penalty = (
            len(gaps) * 2
            + len(concerns)
        )

        rating = max(1, 10 - penalty)

        if rating >= 8:

            status = "Conditionally acceptable"

        elif rating >= 5:

            status = (
                "Requires remediation before approval"
            )

        else:

            status = (
                "High Risk / Significant Gaps"
            )

        memory_record = {

            "vendor_name":
                input_data.get("vendor_identifier"),

            "review_date":
                str(date.today()),

            "risk_rating":
                rating,

            "status":
                status
        }

        comparison = compare_with_previous_vendors(
            rating
        )

        save_vendor_memory(memory_record)

        input_data["final_compliance_report"] = {

            "dora_compliance_rating":
                rating,

            "recommendation_status":
                status,

            "gaps":
                gaps,

            "concerns":
                concerns,

            "judge_assessment":
                judge,

            "memory_comparison":
                comparison
        }

        return input_data
