CareerPath AI – Multi-Agent Career Guidance System

1. Introduction

CareerPath AI is an intelligent multi-agent system developed using the Microsoft AutoGen framework and Groq API. The system is designed to provide career guidance to students by analysing their educational backgrounds, technical skills, interests and career goals.

The system consists of three specialised AI agents that collaborate with each other to generate personalised career recommendations and learning roadmaps. Each agent has a specific role and responsibility, allowing the system to divide a complex task into smaller tasks and solve them collaboratively.

2. Problem Statement

Students often face difficulties identifying suitable career opportunities, understanding the skills required by industries and preparing for internships or future employment.

CareerPath AI aims to address this problem through an intelligent multi-agent system that analyses student profiles, recommends relevant career paths and provides structured learning guidance.

3. Objectives

The main objectives of this project are:

* To develop a multi-agent system using the AutoGen framework.
* To create multiple AI agents with distinct personas and responsibilities.
* To integrate Groq API as the LLM service provider.
* To establish communication between agents using Group Chat.
* To analyse students’ educational backgrounds, skills and interests.
* To recommend suitable career paths and job roles.
* To generate personalised learning roadmaps.
* To implement conversation termination and basic error handling.
* To evaluate the system using different testing scenarios.

4. Technologies and Tools Used

The project is developed using Python as the primary programming language and Google Colab as the development environment.

Microsoft AutoGen is used as the multi-agent framework to create specialised AI agents and manage their communication.

Groq API is integrated as the Large Language Model service provider. The selected model is GPT-OSS 20B, accessed through Groq’s OpenAI-compatible API endpoint.

AutoGen AgentChat is used to create agents and manage group conversations. RoundRobinGroupChat is implemented to coordinate communication between the agents, while MaxMessageTermination controls the maximum number of messages.

5. System Architecture

CareerPath AI consists of three specialised AI agents working together through a Group Chat mechanism.

The first agent, Skill Analyst, examines the student’s educational background, technical skills, interests, strengths and weaknesses.

The second agent, Career Advisor, reviews the analysis and recommends suitable career paths and job roles based on the student’s profile.

The third agent, Learning Planner, reviews the previous agents’ responses and creates a structured learning roadmap containing skills to develop, practical projects, learning resources and internship preparation recommendations.

The overall workflow begins when the user provides a student profile. The Skill Analyst processes the information, followed by the Career Advisor and Learning Planner. Finally, the system generates a consolidated career guidance report.

6. Implementation

The implementation begins with installing the required AutoGen libraries and importing the necessary Python modules.

The Groq API key is configured securely using Google Colab Secrets. The GPT-OSS 20B model is connected through the OpenAIChatCompletionClient using Groq’s compatible API endpoint.

Three AI agents are created using the AssistantAgent class. Each agent is assigned a unique name, persona, system instructions and responsibility.

RoundRobinGroupChat is used to establish communication between the agents. The agents execute their assigned tasks in a predefined sequence and exchange information through the group conversation.

MaxMessageTermination is implemented to restrict the number of agent messages and prevent unnecessary API consumption.

7. Error Handling

Basic error handling is implemented to improve the reliability of the system.

The system validates user input before starting agent execution. Empty and incomplete inputs are rejected with appropriate error messages.

Exception handling is also included to manage API connection failures, authentication errors, rate-limit errors and unexpected execution problems.

8. Testing and Evaluation

The system is evaluated using five different testing scenarios.

The first test checks simple tasks requiring agent collaboration. The second test evaluates the system’s ability to process complex student profiles. The third test examines feedback and response refinement. The fourth test checks how the system handles invalid or incomplete user input. The fifth test verifies conversation termination and final response generation.

The testing process evaluates the agents’ ability to communicate, analyse information, recommend careers and generate learning roadmaps.

9. Installation and Configuration

First, open Google Colab and create a new Python notebook.

Install the required libraries using: pip install -r requirements.txt Generate a Groq API key through the Groq Console. Store the API key in Google Colab Secrets using the secret name GROQ_API_KEY.

Configure the Groq model using the OpenAI-compatible API endpoint:

https://api.groq.com/openai/v1

After configuration, execute the notebook cells sequentially to initialise the model, create the agents, configure Group Chat and perform the testing scenarios.

10. Security

The Groq API key is stored securely using Google Colab Secrets. API credentials and confidential information are not included in the source code or GitHub repository.

11. Expected Output

The system generates a consolidated career guidance report containing student profile analysis, identified strengths and skill gaps, recommended career paths, skills to develop, suggested projects, learning resources and internship preparation guidance.

12. Future Scope

The system can be improved by introducing additional specialised agents for resume analysis, interview preparation and job searching.

A web-based interface can be developed to make the system more accessible to students.

Future improvements may also include memory management, real-time internship recommendations, iterative agent feedback and downloadable career reports.

13. Conclusion

CareerPath AI demonstrates the practical implementation of a collaborative multi-agent system using the AutoGen framework and Groq API.

The project illustrates how multiple specialised AI agents can communicate, divide responsibilities and work together to solve a real-world problem.

Through this experiment, concepts such as agent personas, system instructions, Group Chat communication, task delegation, termination conditions and collaborative problem-solving are implemented and evaluated.
