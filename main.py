
import json

from src.orchestrator import CrewAgent

from src.agents import (
    InformationGatheringAgent,
    DataClassificationAgent,
    AIGovernanceReviewer,
    InsuranceOpsAnalyst,
    DORAComplianceAnalyst,
    JudgeAgent,
    FinalReportAgent
)


crew = CrewAgent()

crew.register_agent(
    "info_gatherer",
    InformationGatheringAgent()
)

crew.register_agent(
    "vendor_classifier",
    DataClassificationAgent()
)

crew.register_agent(
    "ai_reviewer",
    AIGovernanceReviewer()
)

crew.register_agent(
    "insurance_analyst",
    InsuranceOpsAnalyst()
)

crew.register_agent(
    "dora_analyst",
    DORAComplianceAnalyst()
)

crew.register_agent(
    "judge_agent",
    JudgeAgent()
)

crew.register_agent(
    "final_reporter",
    FinalReportAgent()
)


crew.set_pipeline([

    "info_gatherer",

    "vendor_classifier",

    "ai_reviewer",

    "insurance_analyst",

    "dora_analyst",

    "judge_agent",

    "final_reporter"
])


vendors = [

    "Low Risk Vendor",

    "Medium Risk Vendor",

    "High Risk Vendor"
]


results = {}

for vendor in vendors:

    result = crew.process_vendor(vendor)

    report = result.get(
        "final_compliance_report",
        {}
    )

    results[vendor] = {

        "rating":
            report.get(
                "dora_compliance_rating"
            ),

        "status":
            report.get(
                "recommendation_status"
            ),

        "gaps":
            report.get("gaps", []),

        "concerns":
            report.get("concerns", [])
    }


print(
    json.dumps(
        results,
        indent=2,
        ensure_ascii=False
    )
)
