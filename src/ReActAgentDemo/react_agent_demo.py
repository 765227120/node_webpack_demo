#!/usr/bin/env python3
"""
ReAct Agent Demo
基于ReAct (Reasoning and Acting) 范式的简单Agent实现
参考: https://zhuanlan.zhihu.com/p/16296016085
"""

import re
import json
import requests
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass


@dataclass
class AgentState:
    """Agent状态"""
    thought: str = ""
    action: str = ""
    observation: str = ""
    final_answer: str = ""
    step: int = 0
    max_steps: int = 10


class ToolRegistry:
    """工具注册中心"""
    
    def __init__(self):
        self.tools = {}
    
    def register(self, name: str, func, description: str):
        """注册工具"""
        self.tools[name] = {
            'func': func,
            'description': description
        }
    
    def get_tool_descriptions(self) -> str:
        """获取所有工具描述"""
        descriptions = []
        for name, tool in self.tools.items():
            descriptions.append(f"{name}: {tool['description']}")
        return "\n".join(descriptions)
    
    def execute(self, tool_name: str, *args, **kwargs) -> str:
        """执行工具"""
        if tool_name not in self.tools:
            return f"Error: Tool '{tool_name}' not found"
        
        try:
            result = self.tools[tool_name]['func'](*args, **kwargs)
            return str(result)
        except Exception as e:
            return f"Error executing {tool_name}: {str(e)}"


class ReActAgent:
    """ReAct Agent实现"""
    
    def __init__(self, model_name: str = "gpt-3.5-turbo"):
        self.model_name = model_name
        self.tool_registry = ToolRegistry()
        self.state = AgentState()
        
        # 注册基础工具
        self._register_default_tools()
    
    def _register_default_tools(self):
        """注册默认工具"""
        
        def calculator(expression: str) -> float:
            """计算数学表达式"""
            try:
                # 简单的数学计算，仅支持基本运算
                # 在实际应用中应该使用更安全的计算方法
                result = eval(expression.replace('^', '**'))
                return result
            except:
                return "计算错误：无效的表达式"
        
        def search_web(query: str) -> str:
            """模拟网络搜索"""
            # 这里使用模拟数据，实际应用中可以接入真实的搜索API
            mock_results = {
                "北京天气": "北京今日天气：晴转多云，温度15-25°C",
                "python": "Python是一种高级编程语言，由Guido van Rossum于1991年创造",
                "AI": "人工智能(AI)是计算机科学的一个分支，致力于创建智能机器",
                "默认": f"搜索结果：关于'{query}'的信息暂时无法获取"
            }
            
            for key in mock_results:
                if key in query:
                    return mock_results[key]
            return mock_results["默认"]
        
        def get_current_time() -> str:
            """获取当前时间"""
            from datetime import datetime
            return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # 注册工具
        self.tool_registry.register("calculator", calculator, "执行数学计算，输入数学表达式")
        self.tool_registry.register("search", search_web, "搜索网络信息，输入搜索关键词")
        self.tool_registry.register("time", get_current_time, "获取当前时间，无需参数")
    
    def _create_prompt(self, question: str) -> str:
        """创建ReAct格式的提示词"""
        tools_desc = self.tool_registry.get_tool_descriptions()
        
        prompt = f"""你是一个智能助手，能够通过思考和行动来解决问题。

可用工具：
{tools_desc}

请使用以下格式回答问题：

Thought: 我需要思考如何解决这个问题
Action: tool_name[参数]
Observation: 工具执行的结果
... (重复 Thought/Action/Observation 直到找到答案)
Thought: 我现在知道最终答案了
Final Answer: 最终答案

问题: {question}

让我们开始：

Thought: """
        
        return prompt
    
    def _parse_response(self, response: str) -> Tuple[str, str, str]:
        """解析模型响应，提取思考、行动和观察"""
        
        # 提取 Thought
        thought_match = re.search(r'Thought:\s*(.*?)(?=Action:|Final Answer:|$)', response, re.DOTALL)
        thought = thought_match.group(1).strip() if thought_match else ""
        
        # 提取 Action
        action_match = re.search(r'Action:\s*(.*?)(?=Observation:|Thought:|Final Answer:|$)', response, re.DOTALL)
        action = action_match.group(1).strip() if action_match else ""
        
        # 提取 Final Answer
        final_answer_match = re.search(r'Final Answer:\s*(.*?)$', response, re.DOTALL)
        final_answer = final_answer_match.group(1).strip() if final_answer_match else ""
        
        return thought, action, final_answer
    
    def _execute_action(self, action: str) -> str:
        """执行行动"""
        if not action:
            return "无行动"
        
        # 解析行动格式: tool_name[参数]
        match = re.match(r'(\w+)\[(.*?)\]', action)
        if not match:
            return f"行动格式错误: {action}"
        
        tool_name = match.group(1)
        params = match.group(2)
        
        # 执行工具
        if tool_name == "time":
            return self.tool_registry.execute(tool_name)
        else:
            return self.tool_registry.execute(tool_name, params)
    
    def _simulate_llm_response(self, prompt: str) -> str:
        """模拟LLM响应（在实际应用中这里应该调用真实的LLM API）"""
        
        # 检查是否是基于观察结果的后续思考
        if "Observation:" in prompt:
            lines = prompt.split('\n')
            last_observation = ""
            for line in reversed(lines):
                if line.startswith("Observation:"):
                    last_observation = line.replace("Observation:", "").strip()
                    break
            
            if last_observation and "Error" not in last_observation:
                return f"""Thought: 我已经得到了需要的信息
Final Answer: {last_observation}"""
        
        # 分析初始问题并返回相应的思考和行动
        question_lower = prompt.lower()
        
        if "计算" in prompt and ("2" in prompt and "3" in prompt):
            return """Thought: 我需要计算2+3的结果
Action: calculator[2+3]"""
        elif "计算" in prompt and ("10" in prompt and "5" in prompt):
            return """Thought: 我需要计算10乘以5的结果
Action: calculator[10*5]"""
        elif "计算" in prompt:
            # 提取数学表达式
            import re
            math_expr = re.search(r'(\d+\s*[+\-*/]\s*\d+)', prompt)
            if math_expr:
                expr = math_expr.group(1).replace(' ', '')
                return f"""Thought: 我需要计算{expr}的结果
Action: calculator[{expr}]"""
        
        elif "天气" in prompt:
            return """Thought: 用户询问天气，我需要搜索天气信息
Action: search[北京天气]"""
        
        elif "时间" in prompt or "几点" in prompt:
            return """Thought: 用户询问时间，我需要获取当前时间
Action: time[]"""
        
        elif "python" in question_lower:
            return """Thought: 用户询问Python相关信息，我需要搜索
Action: search[python]"""
        
        # 默认响应
        return """Thought: 我需要更多信息来回答这个问题
Final Answer: 抱歉，我无法理解这个问题，请提供更多详细信息。"""
    
    def solve(self, question: str) -> str:
        """解决问题的主方法"""
        print(f"\n🤖 开始解决问题: {question}")
        print("=" * 50)
        
        # 重置状态
        self.state = AgentState()
        
        conversation_history = ""
        
        while self.state.step < self.state.max_steps:
            self.state.step += 1
            print(f"\n📍 步骤 {self.state.step}:")
            
            # 构建当前提示
            if self.state.step == 1:
                # 第一步：分析问题并决定行动
                current_prompt = f"问题: {question}\n"
            else:
                # 后续步骤：基于观察结果继续思考
                current_prompt = conversation_history + "Thought: "
            
            # 获取模型响应
            response = self._simulate_llm_response(current_prompt)
            
            # 解析响应
            thought, action, final_answer = self._parse_response(response)
            
            # 处理思考
            if thought:
                self.state.thought = thought
                print(f"💭 Thought: {thought}")
                conversation_history += f"Thought: {thought}\n"
            
            # 处理最终答案
            if final_answer:
                self.state.final_answer = final_answer
                print(f"✅ Final Answer: {final_answer}")
                return final_answer
            
            # 处理行动
            if action:
                self.state.action = action
                print(f"🔧 Action: {action}")
                conversation_history += f"Action: {action}\n"
                
                # 执行行动并获取观察
                observation = self._execute_action(action)
                self.state.observation = observation
                print(f"👁️ Observation: {observation}")
                conversation_history += f"Observation: {observation}\n"
                
                # 继续下一轮思考
                continue
            
            # 如果没有行动也没有最终答案，返回错误
            if not action and not final_answer:
                return "❌ 无法解析模型响应"
        
        return "❌ 超过最大步骤限制，无法找到答案"


def demo():
    """演示ReAct Agent"""
    print("🚀 ReAct Agent Demo")
    print("=" * 50)
    
    # 创建Agent
    agent = ReActAgent()
    
    # 测试用例
    test_cases = [
        "密云今天的天气怎么样？"
        # "计算 2 + 3 等于多少？",
        # "密云今天的天气怎么样？", 
        # "现在几点了？",
        # "什么是Python？",
        # "计算 10 * 5 的结果"
    ]
    
    for i, question in enumerate(test_cases, 1):
        print(f"\n🔍 测试案例 {i}")
        answer = agent.solve(question)
        print(f"\n🎯 最终结果: {answer}")
        print("\n" + "="*80)


if __name__ == "__main__":
    demo()
