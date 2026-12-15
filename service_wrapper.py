"""Service wrapper: owns the Kernel, registers plugins, runs functions and chains."""
import asyncio
from semantic_kernel import Kernel
from plugins.data_plugin import DataPlugin
from plugins.analysis_plugin import AnalysisPlugin
from plugins.report_plugin import ReportPlugin


class StudentAnalysisService:
    def __init__(self, verbose: bool = True):
        self.verbose = verbose
        self.kernel = Kernel()  # no AI service needed: native functions only
        self.kernel.add_plugin(DataPlugin(), plugin_name="data")
        self.kernel.add_plugin(AnalysisPlugin(), plugin_name="analysis")
        self.kernel.add_plugin(ReportPlugin(), plugin_name="report")

    async def run_function(self, plugin: str, function: str, **kwargs) -> str:
        """Run ONE function with validation and error handling."""
        if not self.kernel.get_function(plugin, function):
            raise ValueError(f"Unknown function {plugin}.{function}")
        result = await self.kernel.invoke(plugin_name=plugin, function_name=function, **kwargs)
        return str(result.value if hasattr(result, "value") else result)

    async def run_chain(self, steps: list[tuple[str, str, str]], initial_input: str) -> str:
        """Run a chain. Each step = (plugin, function, input_arg_name).
        The output of step N is passed as the input of step N+1."""
        if not initial_input or not str(initial_input).strip():
            raise ValueError("initial_input must not be empty")
        current = initial_input
        for i, (plugin, function, arg) in enumerate(steps, 1):
            try:
                current = await self.run_function(plugin, function, **{arg: current})
            except Exception as e:
                raise RuntimeError(f"Chain failed at step {i} ({plugin}.{function}): {e}") from e
            if self.verbose:
                preview = current[:90].replace("\n", " ")
                print(f"[Step {i}] {plugin}.{function} -> {preview}...")
        return current

    async def analyse_students(self, csv_path: str) -> str:
        """The main 4-step chain: load -> clean -> calculate -> report."""
        return await self.run_chain(
            [("data", "load_data", "path"),
             ("data", "clean_data", "data"),
             ("analysis", "calculate_marks", "data"),
             ("report", "generate_summary", "data")],
            csv_path,
        )
