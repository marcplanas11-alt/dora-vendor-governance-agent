
from datetime import datetime


class BaseAgent:
    def __init__(self, name):
        self.name = name

    def run(self, input_data):
        raise NotImplementedError("Subclasses must implement run()")


class CrewAgent:
    def __init__(self):
        self.agents = {}
        self.pipeline = []
        self.edges = []

    def register_agent(self, agent_id, agent):
        self.agents[agent_id] = agent

    def set_pipeline(self, pipeline_steps):
        self.pipeline = pipeline_steps
        self.edges = list(zip(pipeline_steps[:-1], pipeline_steps[1:]))

    def get_graph(self):
        return {
            "nodes": list(self.agents.keys()),
            "execution_edges": self.edges
        }

    def process_vendor(self, initial_vendor_identifier):

        current_data = {
            "vendor_identifier": initial_vendor_identifier,
            "raw_issues": [],
            "audit_log": []
        }

        for agent_id in self.pipeline:

            agent = self.agents[agent_id]

            before_keys = set(current_data.keys())

            try:

                current_data = agent.run(current_data)

                after_keys = set(current_data.keys())

                added_keys = list(after_keys - before_keys)

                current_data["audit_log"].append({
                    "agent_id": agent_id,
                    "agent_name": agent.name,
                    "status": "completed",
                    "timestamp": datetime.now().isoformat(timespec="seconds"),
                    "output_keys_added": added_keys
                })

            except Exception as e:

                current_data["audit_log"].append({
                    "agent_id": agent_id,
                    "agent_name": agent.name,
                    "status": "error",
                    "timestamp": datetime.now().isoformat(timespec="seconds"),
                    "message": str(e)
                })

                break

        return current_data
