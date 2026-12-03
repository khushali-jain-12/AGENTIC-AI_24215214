ctivity 6: Critical Thinking and Reflection

1. How does your AI agent differ from a conventional chatbot?
A conventional chatbot mainly provides text-based answers to user questions. However, my Student Performance Agent does more than just answer questions. It can understand student queries, perform actual calculations using Python functions, analyse academic performance, identify weak subjects and generate personalised suggestions for improvement.

2. How does the LLM identify the appropriate function?
The LLM understands the user’s question and decides which function is required based on its description and available parameters. For example, if a student asks to calculate average marks, the LLM identifies the calculate_mean() function. It can also select multiple functions when a query requires more than one calculation.

3. Does the LLM execute Python functions directly?
No, the LLM does not execute Python functions directly. It only understands the request and decides which function should be called. The actual execution is handled by Python. After execution, the results are sent back to the LLM, which uses them to prepare a meaningful response.

4. What happens when an incorrect function is selected?
If the LLM selects an incorrect function, the agent may produce an irrelevant or incorrect result. For example, if it selects the percentage function instead of the average function, the user’s request will not be fulfilled properly. This issue can be reduced by improving function descriptions, using better prompts and adding validation checks.

5. How does Semantic Kernel improve code reusability?
Semantic Kernel makes code more organised and reusable by allowing us to register Python functions as plugins. Once registered, these functions can be called whenever required without writing the same code again. It also makes it easier to add new features, modify existing functions and manage the overall application.

6. What is the difference between native and semantic functions?
Native functions are written directly in Python and are used to perform actual tasks such as calculating averages, percentages and identifying the weakest subject.
Semantic functions use AI models and natural-language prompts to understand information, interpret numerical results and generate meaningful responses. In my project, native functions handle calculations, while semantic functions generate the final academic performance report.

7. How can your agent be made more reliable?
The agent can be made more reliable by adding proper input validation, error handling and better instructions. It should also be able to identify missing information, ask users for clarification and avoid answering unrelated questions. Testing the agent with different queries and situations can further improve its accuracy and performance.

8. What limitations did you observe while using the free API?
While working with the free Groq API, I faced a few challenges, especially with model availability, discontinued models and function-calling compatibility. I also encountered API errors that required changes in the code and model configuration. Free API services may have restrictions on the number of requests and usage limits. These experiences helped me understand that API integration requires proper error handling, compatible models and regular testing.
