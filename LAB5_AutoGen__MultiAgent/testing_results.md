Testing and Evaluation Report

1. Introduction

Testing and evaluation were conducted to verify the functionality and performance of the CareerPath AI multi-agent system.

The system was evaluated using five different test scenarios to examine agent collaboration, task execution, feedback processing, input validation and conversation termination.

The testing was performed using Google Colab, Microsoft AutoGen and the Groq GPT-OSS 20B model.

2. Test Case 1 – Simple Task Requiring Agent Collaboration

Objective:

To verify whether the three AI agents can collaborate to provide basic career guidance.

Test Scenario:

A B.Sc. Computer Science student with knowledge of Python and SQL and an interest in Data Science requests suitable career recommendations and learning guidance.

Expected Result:

The Skill Analyst should identify the student’s skills and interests. The Career Advisor should recommend suitable career options, and the Learning Planner should generate a learning roadmap.

Observation:

The system successfully executed the task through multi-agent collaboration. The agents analysed the student’s profile and generated relevant career recommendations and learning guidance.

Result: PASSED

3. Test Case 2 – Complex Task Requiring Multiple Agent Interactions

Objective:

To evaluate the system’s ability to process a detailed student profile and provide comprehensive career recommendations.

Test Scenario:

A second-year B.Sc. Data Science and Artificial Intelligence student with knowledge of Python, SQL, Machine Learning, Pandas, NumPy, Scikit-learn and Deep Learning requests internship preparation guidance.

Expected Result:

The agents should analyse the student’s strengths, identify missing skills, recommend suitable career roles and suggest practical projects.

Observation:

The system successfully processed the detailed student profile. The agents generated career recommendations and a learning plan based on the student’s academic background, existing skills and internship goals.

Result: PASSED

4. Test Case 3 – Feedback and Response Refinement

Objective:

To evaluate whether the system can incorporate additional requirements and generate improved career recommendations.

Test Scenario:

A student interested in becoming an AI Engineer requests a career development plan with additional requirements. The student asks for beginner-friendly recommendations, practical projects, free learning resources and internship preparation guidance.

Expected Result:

The agents should consider the additional requirements and generate recommendations that match the student’s preferences.

Observation:

The system processes the additional requirements provided in the user request and incorporates them into the career guidance recommendations.

Result: Record based on the actual execution output.

5. Test Case 4 – Invalid or Incomplete User Input

Objective:

To verify whether the system can identify invalid or incomplete user input and handle it appropriately.

Test Scenario:

Two situations were tested:

* Empty user input.
* Incomplete user input, such as “I need a job”.

Expected Result:

The system should reject empty and incomplete inputs and display appropriate error messages without starting the agent execution process.

Observation:

The input validation mechanism successfully identified the invalid inputs and displayed appropriate error messages. The system prevented unnecessary API calls for these requests.

Result: PASSED

6. Test Case 5 – Conversation Termination and Final Response Generation

Objective:

To verify whether the Group Chat mechanism terminates after reaching its configured message limit and produces the final response.

Test Scenario:

A Data Science student interested in Artificial Intelligence requests suitable career recommendations and a learning roadmap.

Expected Result:

The Skill Analyst should analyse the profile, the Career Advisor should recommend suitable career paths, and the Learning Planner should generate the final career guidance report.

The conversation should terminate after reaching the configured maximum of three agent messages.

Observation:

The Group Chat executed using the configured termination condition. The agents participated in the conversation and the Learning Planner generated the final response within the configured message limit.

Result: PASSED

7. Overall Evaluation

The testing process demonstrates that CareerPath AI can process different types of student requests and generate structured career guidance through multiple specialised AI agents.

The system successfully demonstrates role-based agent creation, persona definition, system instructions, Group Chat communication, collaborative task execution, input validation and conversation termination.

The experiment also demonstrates the use of a free-tier LLM API for developing a practical multi-agent application.

8. Limitations

The system depends on Groq API availability and usage limits. The quality of recommendations depends on the information provided by the user.

The current implementation follows a predefined sequence of agent communication. The maximum message limit also restricts the number of interactions and refinement opportunities.

Career recommendations generated by the system should be treated as guidance and independently verified.

9. Conclusion

The testing and evaluation demonstrate the successful implementation of a collaborative multi-agent career guidance system.

The experiment provides practical understanding of how specialised AI agents can communicate, exchange information and coordinate their tasks to solve a real-world problem using the AutoGen framework.
