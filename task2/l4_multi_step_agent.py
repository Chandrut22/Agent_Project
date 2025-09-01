from utils import generate_text
import re
import json
import time
import random


class MultiStepAgent:
    """Level 4: Multi-Step Agent - Model controls iteration and program continuation"""
   
    def __init__(self):
        self.tools = {
            "search_web": self.search_web,
            "extract_info": self.extract_info,
            "summarize_text": self.summarize_text,
            "create_report": self.create_report
        }
        self.memory = []
        self.max_steps = 5
   
    def run(self, user_task):
        self.memory.append({"role": "user", "content": user_task})
       
        steps_taken = 0
        while steps_taken < self.max_steps:
            next_action = self.determine_next_action()
           
            if next_action["action"] == "complete":
                return next_action["output"]
           
            tool_name = next_action["tool"]
            tool_args = next_action["args"]
           
            print(f"\n📌 Step {steps_taken + 1}: Using tool '{tool_name}' with arguments: {tool_args}")
           
            tool_result = self.tools[tool_name](**tool_args)
           
            self.memory.append({
                "role": "tool",
                "content": json.dumps(tool_result)
            })
           
            steps_taken += 1
       
        return self.generate_final_response("Maximum steps reached. Here's what I've found so far.")
   
    def determine_next_action(self):
        context = "Current memory state:\n"
        for item in self.memory:
            if item["role"] == "user":
                context += f"USER INPUT: {item['content']}\n\n"
            elif item["role"] == "tool":
                context += f"TOOL RESULT: {item['content']}\n\n"
       
        prompt = f"""{context}
       
        Based on the above information, determine the next action to take.
        Choose one of the following options:
        1. search_web: Search for information (args: query)
        2. extract_info: Extract specific information from a text (args: text, target_info)
        3. summarize_text: Create a summary of text (args: text)
        4. create_report: Create a structured report (args: title, content)
        5. complete: Task is complete (include final output)
       
        Respond with a JSON object with the following structure:
        For tools: {{"action": "tool", "tool": "tool_name", "args": {{"query": "your_query"}}}}
        For extract_info: {{"action": "tool", "tool": "extract_info", "args": {{"text": "your_text", "target_info": "your_target_info"}}}}
        For summarize_text: {{"action": "tool", "tool": "summarize_text", "args": {{"text": "your_text"}}}}
        For create_report: {{"action": "tool", "tool": "create_report", "args": {{"title": "your_title", "content": "your_content"}}}}
        For completion: {{"action": "complete", "output": "final output text"}}
       
        Only return the JSON object and nothing else."""
       
        next_action_response = generate_text(prompt)
       
        try:
            json_match = re.search(r'({.*})', next_action_response, re.DOTALL)
            if json_match:
                next_action = json.loads(json_match.group(1))
            else:
                return {"action": "complete", "output": "I encountered an error in planning. Here's what I know so far: " + self.generate_final_response("Error in planning")}
        except json.JSONDecodeError:
            return {"action": "complete", "output": "I encountered an error in planning. Here's what I know so far: " + self.generate_final_response("Error in planning")}
           
        self.memory.append({"role": "assistant", "content": next_action_response})
        return next_action
   
    def generate_final_response(self, prefix=""):
        context = "Task history:\n"
        for item in self.memory:
            if item["role"] == "user":
                context += f"USER INPUT: {item['content']}\n\n"
            elif item["role"] == "tool":
                context += f"TOOL RESULT: {item['content']}\n\n"
            elif item["role"] == "assistant":
                context += f"AGENT ACTION: {item['content']}\n\n"
       
        prompt = f"""{context}
       
        {prefix} Generate a comprehensive final response that addresses the original user task."""
       
        final_response = generate_text(prompt)
        return final_response
   
    def search_web(self, query):
        time.sleep(1)  
       
        query_hash = sum(ord(c) for c in query)
        num_results = (query_hash % 3) + 2
       
        results = []
        for i in range(num_results):
            results.append(f"Result {i+1}: Information about '{query}' related to aspect {chr(97 + i)}.")
       
        return {
            "query": query,
            "results": results
        }
   
    def extract_info(self, text, target_info):
        time.sleep(0.5)  
       
        return {
            "extracted_info": f"Extracted information about '{target_info}' from the text: The text indicates that {target_info} is related to several key aspects mentioned in the content.",
            "confidence": round(random.uniform(0.7, 0.95), 2)
        }
   
    def summarize_text(self, text):
        time.sleep(0.5)
       
        word_count = len(text.split())
       
        return {
            "summary": f"Summary of the provided text ({word_count} words): The text discusses key points related to the subject matter, highlighting important aspects and providing context.",
            "original_length": word_count,
            "summary_length": round(word_count * 0.3)
        }
   
    def create_report(self, title, content):
        time.sleep(0.7)
       
        report_sections = [
            "## Introduction",
            f"This report provides an overview of {title}.",
            "",
            "## Key Findings",
            content,
            "",
            "## Conclusion",
            f"This analysis of {title} highlights several important aspects that warrant consideration."
        ]
       
        return {
            "report": "\n".join(report_sections),
            "word_count": len(content.split()),
            "section_count": 3
        }


def demo_level4():
    print("\n" + "="*50)
    print("LEVEL 4: MULTI-STEP AGENT DEMO")
    print("="*50)
    print("At this level, the AI manages the entire workflow, deciding which tools")
    print("to use, when to use them, and determining when the task is complete.\n")
   
    user_task = input("Enter a research or analysis task: ") or "Research quantum computing recent developments and create a brief report"
    print("\nProcessing your request... (this may take a minute)\n")
   
    agent = MultiStepAgent()
    result = agent.run(user_task)
    print("\nFINAL OUTPUT:")
    print("-"*50)
    print(result)
    print("-"*50)

# demo_level4()