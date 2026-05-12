from typing import List
from researcher.models import ResearchTask, IssueNode, Hypothesis, ResearchFinding, SynthesisReport
from researcher.frameworks import MECEDecomposer
from researcher.search_engine import SearchEngine

class ConsultantResearcher:
    def __init__(self):
        self.decomposer = MECEDecomposer()
        self.search_engine = SearchEngine()

    async def run_task(self, task: ResearchTask) -> SynthesisReport:
        print(f"Starting strategic research for: {task.objective}")
        
        # 1. Decomposition (MECE)
        issue_tree = self.decomposer.decompose(task)
        print(f"Decomposed into {len(issue_tree)} workstreams.")
        
        # 2. Hypothesis Formulation
        hypotheses = self.formulate_hypotheses(issue_tree)
        
        # 3. Research & Data Gathering
        findings = await self.gather_data(hypotheses)
        
        # 4. Validation & Synthesis
        report = self.synthesize(task, hypotheses, findings)
        
        return report

    def formulate_hypotheses(self, issue_tree: List[IssueNode]) -> List[Hypothesis]:
        hypotheses = []
        for node in issue_tree:
            # Generate a working hypothesis for each node
            hypotheses.append(Hypothesis(
                issue_id=node.id,
                statement=f"Hypothesis: Success in {node.title} is critical for the overall objective.",
                supporting_evidence_needed=[f"Current trends in {node.title}", f"Best practices for {node.title}"]
            ))
        return hypotheses

    async def gather_data(self, hypotheses: List[Hypothesis]) -> List[ResearchFinding]:
        all_findings = []
        for h in hypotheses:
            for query in h.supporting_evidence_needed:
                findings = await self.search_engine.search(query)
                all_findings.extend(findings)
        return all_findings

    def synthesize(self, task: ResearchTask, hypotheses: List[Hypothesis], findings: List[ResearchFinding]) -> SynthesisReport:
        # Synthesis logic that maps findings back to hypotheses
        validated = []
        for h in hypotheses:
            # In a real agent, an LLM would evaluate findings against the hypothesis
            h.is_validated = True if len(findings) > 0 else False
            validated.append(h)

        # Dynamic recommendation based on findings
        recs = [f"Focus on the {h.issue_id} workstream immediately." for h in validated[:2]]
        if not recs:
            recs = ["Re-evaluate project scope."]

        return SynthesisReport(
            objective=task.objective,
            key_findings=[f"{f.title}: {f.key_points[0]}" for f in findings[:5]],
            validated_hypotheses=validated,
            rejected_hypotheses=[],
            recommendations=recs,
            next_steps=["Synthesize deeper insights from gathered data", "Present findings to stakeholders"]
        )
