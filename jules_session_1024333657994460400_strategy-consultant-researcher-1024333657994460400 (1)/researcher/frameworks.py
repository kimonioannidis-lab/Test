from typing import List
from researcher.models import ResearchTask, IssueNode

class MECEDecomposer:
    """Handles MECE (Mutually Exclusive, Collectively Exhaustive) decomposition."""
    
    def decompose(self, task: ResearchTask) -> List[IssueNode]:
        # Improved decomposition that adapts to keywords in the objective
        objective = task.objective.lower()
        
        nodes = []
        if any(kw in objective for kw in ["market", "launch", "entry"]):
            nodes.append(IssueNode(id="1", title="Market Dynamics", description="Market size, growth, and segmentation."))
        if any(kw in objective for kw in ["competitor", "competitive", "landscape"]):
            nodes.append(IssueNode(id="2", title="Competitive Positioning", description="Direct and indirect competitors."))
        if any(kw in objective for kw in ["customer", "segment", "demand"]):
            nodes.append(IssueNode(id="3", title="Customer Insights", description="Needs, behaviors, and willingness to pay."))
        if any(kw in objective for kw in ["product", "service", "feature"]):
            nodes.append(IssueNode(id="4", title="Product Offering", description="Key features and value proposition."))
            
        # Default nodes if none of the above are triggered
        if not nodes:
            nodes = [
                IssueNode(id="1", title="Foundational Research", description="Baseline data for the objective."),
                IssueNode(id="2", title="Stakeholder Analysis", description="Key players and their interests.")
            ]
            
        return nodes
