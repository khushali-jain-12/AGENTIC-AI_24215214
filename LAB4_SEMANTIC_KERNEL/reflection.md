# Reflection

1. Why did you select this application?
I chose student performance analysis because it is a clear, real-world workflow that fits naturally into sequential steps: load data, clean it, calculate results and report them. Student marks are easy to understand, so I could focus on learning how Semantic Kernel plugins and function chains work rather than on a complicated domain. The dataset also lets me test realistic problems like missing marks and invalid values.

2. What is the role of Semantic Kernel in your application?
Semantic Kernel is the orchestration layer. I create a Kernel instance, register my Python functions as plugins using the @kernel_function decorator, and invoke them by plugin and function name through the kernel. This turns ordinary Python functions into named, reusable, discoverable components that can be called in a consistent way. My application uses only native functions and no AI model, which keeps it free and local.

3. What functions did you develop, and how are they connected?
I built four functions across three plugins:

data.load_data reads the CSV and validates that the required columns exist.
data.clean_data treats marks outside 0–100 as missing and fills missing values with the subject mean.
analysis.calculate_marks computes each student's average and assigns a category (Excellent, Good, Average, Needs Improvement).
report.generate_summary produces a text report with class average, top and lowest performers, subject averages and the category distribution.

They form one chain: file path → load → clean → calculate → report. Each function returns JSON, which becomes the input of the next function.

4. How does the service wrapper manage function execution?
The StudentAnalysisService class in service_wrapper.py creates the kernel and registers all plugins in one place. Its run_function method runs a single function and checks that it exists. Its run_chain method takes an ordered list of steps and passes each output to the next step, printing intermediate results. It validates input, such as rejecting an empty path, and wraps errors with the step that failed. analyse_students defines the full chain, so main.py only needs one call.

5. How does function chaining improve data processing and automation?
Chaining replaces many manual steps with one automated run. Each function does one job, so it is easy to test, reuse and replace separately. It also reduces mistakes from manual copying between steps, makes results repeatable and makes debugging easier, because the wrapper shows the intermediate output of every step and which step failed. Adding a new stage, such as outlier detection, only means adding a function and one entry to the chain.

6. What challenges did you encounter, and how did you resolve them?
My first problem was that pip install failed with "No matching distribution found for semantic-kernel>=1.0.0". I found that my Mac's default Python was 3.9.6, but current Semantic Kernel needs Python 3.10 or newer. I installed Homebrew and Python 3.12, created a new virtual environment with python3.12 -m venv .venv, activated it and reinstalled the requirements. I also got pip: command not found and ModuleNotFoundError: No module named 'semantic_kernel' because I was running the system Python instead of the virtual environment. I fixed that by activating .venv and selecting it as the interpreter in VS Code. A final challenge was passing data between functions, since Semantic Kernel functions work best with simple types. I solved this by converting the DataFrame to JSON between steps.

7. How would you extend your application to solve a more complex problem?
I would add more plugins, such as outlier detection, normalization and grade trends across several exams. I could add a machine learning step, such as predicting at-risk students with scikit-learn, and wrap it as another plugin in the chain. I could also connect the service to the FastAPI app from Lab 3 so users can upload a CSV and receive the report through an API. To use generative AI, I could add a local model through Ollama to write personalised feedback for each student. Finally, I would add automated tests, logging and support for several chains for different datasets.
