Lab 2: Gemini API Integration with Python for Chat Completions

1. Introduction

This laboratory exercise focuses on developing an AI-powered conversational assistant using Python and the Google Gemini API. The project demonstrates how generative AI capabilities can be integrated into Python applications to process natural language queries and generate intelligent responses.

The application uses Google’s Gemini API through the official Google Gen AI Python SDK. It is developed in Google Colab and supports single-turn conversations, multi-turn conversations, conversational memory, and basic exception handling.

Note: The original laboratory requirement specifies OpenAI API integration. Google Gemini API has been used as an alternative AI provider for this implementation.

2. Objectives

The primary objectives of this laboratory exercise are:

* To understand the integration of generative AI APIs with Python.
* To configure API credentials securely using Google Colab Secrets.
* To implement single-turn conversations for processing individual user queries.
* To develop multi-turn conversations that maintain conversational context.
* To incorporate conversational memory into the AI assistant.
* To implement basic exception handling for managing errors.
* To test the application using different user queries and evaluate its responses.

3. Technologies and Tools Used

Python: Python is used as the primary programming language for developing the conversational assistant and implementing its functionalities.

Google Gemini API: The Gemini API provides generative AI capabilities that allow the application to understand user prompts and generate relevant responses.

Google Colab: Google Colab is used as the cloud-based development environment for writing and executing Python code.

Google Gen AI SDK: The official Google Gen AI Python SDK enables communication between the Python application and Google’s Gemini models.

Google Colab Secrets: Colab Secrets provides a secure way to store and access sensitive information such as API credentials without directly exposing them in the source code.

4. API Configuration and Authentication

The application uses a Gemini API key generated through Google AI Studio. The API key is stored securely in Google Colab Secrets under the variable name GEMINI_API_KEY.

The credentials are accessed programmatically using the Google Colab userdata module. The retrieved API key is then used to initialize the Gemini client through the Google Gen AI SDK.

This approach helps protect sensitive credentials and prevents accidental exposure of the API key in the notebook or GitHub repository.

5. Implementation Overview

Single-Turn Conversation

A single-turn conversation allows a user to submit an individual query and receive an AI-generated response. Each request is processed independently without depending on previous conversational messages.

The Gemini generate_content() method is used to send the user prompt to the selected model and retrieve the generated response.

This functionality demonstrates the basic interaction between a Python application and a generative AI API.

Multi-Turn Conversation

Multi-turn conversation enables users to interact with the AI assistant through multiple consecutive messages.

Unlike single-turn interaction, multi-turn conversation maintains the context of an ongoing discussion. This allows the assistant to understand follow-up questions and generate responses based on previous messages.

The Gemini chat functionality is implemented using a chat session, which maintains the conversation history during the active session.

Conversational Memory

Conversational memory allows the assistant to retain and refer to information shared earlier in a conversation.

For example, when a user introduces themselves and subsequently asks the assistant to recall their name, the assistant can use the existing conversation history to provide an appropriate response.

The application uses Gemini chat history to maintain conversational context and demonstrate memory-based interactions.

Interactive Chatbot

An interactive chatbot is implemented using a Python while loop that continuously accepts user input and generates responses.

Users can ask multiple questions within the same session. The chatbot processes each query and displays the corresponding Gemini response.

The conversation continues until the user enters the exit command, which terminates the interaction.

Exception Handling

Exception handling is incorporated using Python’s try-except mechanism to manage unexpected errors during API communication.

It helps handle issues such as invalid credentials, API request failures, connectivity problems, unavailable models, and other runtime exceptions.

This prevents unexpected errors from unnecessarily terminating the application and improves its reliability.

6. Execution Procedure

The application can be executed using Google Colab by following these steps:

1. Open Google Colab and upload the provided Jupyter Notebook.
2. Install the required Google Gen AI Python SDK.
3. Generate a Gemini API key through Google AI Studio.
4. Store the API key securely in Google Colab Secrets using the name GEMINI_API_KEY.
5. Enable notebook access to the stored secret.
6. Execute the API initialization code to establish the connection with Gemini.
7. Run the single-turn conversation implementation.
8. Execute the multi-turn conversation implementation.
9. Test conversational memory by asking follow-up questions.
10. Run the interactive chatbot and test it with different queries.
11. Enter exit to terminate the chatbot.

An active internet connection and a valid API key are required for successful execution.

7. Testing and Evaluation

The developed AI assistant is tested using different types of user queries to evaluate its response generation and conversational capabilities.

The testing includes general knowledge questions, follow-up questions, personal information recall within the conversation, and programming-related queries.

The application is evaluated based on its ability to generate relevant responses, maintain conversational context, retrieve previous conversation history, and handle errors during execution.

Screenshots of the implementation and actual execution outputs are provided in the screenshots directory.

8. Learning Outcomes

Through this laboratory exercise, the following concepts and practical skills were explored:

* Understanding generative AI and API-based applications.
* Integrating Google’s Gemini API with Python.
* Using the Google Gen AI Python SDK.
* Managing API credentials securely using Google Colab Secrets.
* Understanding the difference between single-turn and multi-turn conversations.
* Implementing conversational memory using chat history.
* Developing an interactive AI chatbot using Python.
* Implementing exception handling for API-based applications.
* Testing and evaluating AI-generated responses.

9. Conclusion

This laboratory exercise demonstrates the practical implementation of a Python-based AI conversational assistant using the Google Gemini API.

The application successfully incorporates the essential concepts of API integration, single-turn and multi-turn conversations, conversational memory, and basic exception handling.

The exercise provides practical exposure to generative AI technologies and demonstrates how conversational AI capabilities can be integrated into Python applications.

10. References

* Google AI Studio: https://aistudio.google.com/
* Gemini API Documentation: https://ai.google.dev/gemini-api/docs
* Google Gen AI Python SDK: https://github.com/googleapis/python-genai
* Google Colab: https://colab.research.google.com/
