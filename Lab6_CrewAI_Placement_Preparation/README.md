# Lab 6: CrewAI Role-Based Agents (Placement Preparation Crew)

## How to run
    ollama pull llama3.2
    pip install "crewai[litellm]"
    python lab6_crew.py sequential
    python lab6_crew.py hierarchical

## Agent and task design
| Agent | Role | Goal | Task | Context received |
|---|---|---|---|---|
| analyst | Job Market Analyst | Extract the 5 key skills | extract_skills | Job post (input) |
| advisor | Skill Gap Advisor | Rank Riya's gaps | find_gaps | Output of extract_skills, profile |
| coach | Study Plan Coach | 2-week day-wise plan | study_plan | Output of find_gaps, profile |
| officer | Placement Officer (manager, hierarchical only) | Assign and review | Manages all three | Task outputs |

## Comparison (150-200 words)
TODO: write after both runs.

| Measure | Sequential | Hierarchical |
|---|---|---|
| Time (seconds) | TODO | TODO |
| Total tokens | TODO | TODO |
| Plan quality | TODO | TODO |
| Delegation seen | TODO | TODO |
