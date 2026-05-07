class ReportAgent:

    def generate_report(
        self,
        query: str,
        retrieved_chunks: list,
        compliance_analysis: str,
        risk_assessment: str
    ):

        return {
            "query": query,
            "retrieved_chunks": retrieved_chunks,
            "compliance_analysis": compliance_analysis,
            "risk_assessment": risk_assessment
        }