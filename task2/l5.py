import re   
from utils import generate_text

class AutonomousAgent:
    """Level 5: Fully Autonomous Agent - Model creates & executes new code"""
   
    def __init__(self):
        self.memory = []
   
    def run(self, user_task):
        self.memory.append({"role": "user", "content": user_task})
       
        print("🧠 Planning solution approach...")
        planning_message = self.plan_solution(user_task)
        self.memory.append({"role": "assistant", "content": planning_message})
       
        print("💻 Generating solution code...")
        generated_code = self.generate_solution_code()
        self.memory.append({"role": "assistant", "content": f"Generated code: ```python\n{generated_code}\n```"})
       
        print("🔍 Validating code...")
        validation_result = self.validate_code(generated_code)
        if not validation_result["valid"]:
            print("⚠️ Code validation found issues - refining...")
            refined_code = self.refine_code(generated_code, validation_result["issues"])
            self.memory.append({"role": "assistant", "content": f"Refined code: ```python\n{refined_code}\n```"})
            generated_code = refined_code
        else:
            print("✅ Code validation passed")
       
        try:
            print("🚀 Executing solution...")
            execution_result = self.safe_execute_code(generated_code, user_task)
            self.memory.append({"role": "system", "content": f"Execution result: {execution_result}"})
           
            # Generate a final report
            print("📝 Creating final report...")
            final_report = self.create_final_report(execution_result)
            return final_report
           
        except Exception as e:
            return f"Error executing the solution: {str(e)}\n\nGenerated code was:\n```python\n{generated_code}\n```"
   
    def plan_solution(self, task):
        prompt = f"""Task: {task}


        You are an autonomous problem-solving agent. Create a detailed plan to solve this task.
        Include:
        1. Breaking down the task into subtasks
        2. What algorithms or approaches you'll use
        3. What data structures are needed
        4. Any external resources or libraries required
        5. Expected challenges and how to address them


        Provide a step-by-step plan.
        """
       
        return generate_text(prompt)
   
    def generate_solution_code(self):
        context = "Task and planning information:\n"
        for item in self.memory:
            if item["role"] == "user":
                context += f"USER TASK: {item['content']}\n\n"
            elif item["role"] == "assistant":
                context += f"PLANNING: {item['content']}\n\n"
       
        prompt = f"""{context}


        Generate clean, efficient Python code that solves this task. Include comments to explain the code.
        The code should be self-contained and able to run inside a Python script or notebook.
        Only include the Python code itself without any markdown formatting.
        """
       
        code = generate_text(prompt)
       
        code = re.sub(r'^```python\n|```$', '', code, flags=re.MULTILINE)
       
        return code
   
    def validate_code(self, code):
        prompt = f"""Code to validate:
        ```python
        {code}
        ```


        Examine the code for the following issues:
        1. Syntax errors
        2. Logic errors
        3. Inefficient implementations
        4. Security concerns
        5. Missing error handling
        6. Import statements for unavailable libraries


        If the code has any issues, describe them in detail. If the code looks good, state "No issues found."
        """
       
        validation_response = generate_text(prompt)
       
        if "no issues" in validation_response.lower() or "code looks good" in validation_response.lower():
            return {"valid": True, "issues": None}
        else:
            return {"valid": False, "issues": validation_response}
   
    def refine_code(self, original_code, issues):
        prompt = f"""Original code:
        ```python
        {original_code}
        ```


        Issues identified:
        {issues}


        Please provide a corrected version of the code that addresses these issues.
        Only include the Python code itself without any markdown formatting.
        """
       
        refined_code = generate_text(prompt)
       
        refined_code = re.sub(r'^```python\n|```$', '', refined_code, flags=re.MULTILINE)
       
        return refined_code
   


    def safe_execute_code(self, code, user_task):
       
        safe_imports = """
    # Standard library imports
    import math
    import random
    import re
    import time
    import json
    from datetime import datetime


    # Define a function to capture printed output
    captured_output = []
    original_print = print


    def safe_print(*args, **kwargs):
        output = " ".join(str(arg) for arg in args)
        captured_output.append(output)
        original_print(output)
       
    print = safe_print


    # Define a result variable to store the final output
    result = None


    # Function to store the final result
    def store_result(value):
        global result
        result = value
        return value
    """
       
        result_capture = """
    # Store the final result if not already done
    if 'result' not in locals() or result is None:
        try:
            # Look for variables that might contain the final result
            potential_results = [var for var in locals() if not var.startswith('_') and var not in
                                ['math', 'random', 're', 'time', 'json', 'datetime',
                                'captured_output', 'original_print', 'safe_print',
                                'result', 'store_result']]
            if potential_results:
                # Use the last defined variable as the result
                store_result(locals()[potential_results[-1]])
        except:
            pass
    """
       
        full_code = safe_imports + "\n# User code starts here\n" + code + "\n\n" + result_capture
       
        code_lines = code.split('\n')
        first_lines = code_lines[:3]
        print(f"\nExecuting (first 3 lines):\n{first_lines}")
       
        local_env = {}
       
        try:
            exec(full_code, {}, local_env)
           
            return {
                "output": local_env.get('captured_output', []),
                "result": local_env.get('result', "No explicit result returned")
            }
        except Exception as e:
            return {"error": str(e)}
       
    def create_final_report(self, execution_result):
        if isinstance(execution_result.get('output'), list):
            output_text = "\n".join(execution_result.get('output', []))
        else:
            output_text = str(execution_result.get('output', ''))
       
        result_text = str(execution_result.get('result', ''))
        error_text = execution_result.get('error', '')
       
        context = "Task history:\n"
        for item in self.memory:
            if item["role"] == "user":
                context += f"USER TASK: {item['content']}\n\n"
       
        prompt = f"""{context}
       
        EXECUTION OUTPUT:
        {output_text}
       
        EXECUTION RESULT:
        {result_text}
       
        {f"ERROR: {error_text}" if error_text else ""}
       
        Create a final report that explains the solution to the original task. Include:
        1. What was done
        2. How it was accomplished
        3. The final results
        4. Any insights or conclusions drawn from the analysis
       
        Format the report in a professional, easy to read manner.
        """
       
        return generate_text(prompt)


def demo_level5():
    print("\n" + "="*50)
    print("LEVEL 5: FULLY AUTONOMOUS AGENT DEMO")
    print("="*50)
    print("At this level, the AI generates and executes code to solve complex problems.")
    print("It can create, validate, refine, and run custom code solutions.\n")
   
    user_task = input("Enter a data analysis or computational task: ") or "Analyze a dataset of numbers [10, 45, 65, 23, 76, 12, 89, 32, 50] and create visualizations of the distribution"
    print("\nProcessing your request... (this may take a minute or two)\n")
   
    agent = AutonomousAgent()
    result = agent.run(user_task)
    print("\nFINAL REPORT:")
    print("-"*50)
    print(result)
    print("-"*50)

# demo_level5()