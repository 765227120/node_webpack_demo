#!/usr/bin/env python3
"""
ReAct Agent 实际应用版本
展示如何接入真实的LLM API (如OpenAI GPT)
"""

import os
import re
import json
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass

# 如果要使用真实的OpenAI API，需要安装: pip install openai
try:
    import openai
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False
    print("⚠️  OpenAI包未安装，使用模拟模式")


class RealReActAgent:
    """接入真实LLM的ReAct Agent"""
    
    def __init__(self, api_key: str = None, model: str = "gpt-3.5-turbo"):
        self.model = model
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.use_real_llm = HAS_OPENAI and self.api_key
        
        if self.use_real_llm:
            openai.api_key = self.api_key
            print(f"✅ 使用真实LLM: {model}")
        else:
            print("🔄 使用模拟LLM")
        
        # 工具定义
        self.tools = {
            "calculator": self._calculator,
            "search": self._search_web,
            "time": self._get_time
        }
    
    def _calculator(self, expression: str) -> str:
        """计算工具"""
        try:
            result = eval(expression.replace('^', '**'))
            return str(result)
        except:
            return "计算错误"
    
    def _search_web(self, query: str) -> str:
        """搜索工具（模拟）"""
        results = {
            "北京天气": "北京今日：晴，温度18-26°C，东南风2级",
            "python": "Python是一种解释型、面向对象的编程语言",
            "AI": "人工智能是模拟人类智能的计算机科学分支"
        }
        
        for key in results:
            if key in query:
                return results[key]
        return f"搜索'{query}'的结果暂时无法获取"
    
    def _get_time(self) -> str:
        """获取时间工具"""
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def _call_llm(self, prompt: str) -> str:
        """调用LLM（真实或模拟）"""
        if self.use_real_llm:
            try:
                response = openai.ChatCompletion.create(
                    model=self.model,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=500,
                    temperature=0.1
                )
                return response.choices[0].message.content.strip()
            except Exception as e:
                print(f"❌ LLM调用失败: {e}")
                return "LLM调用失败"
        else:
            # 模拟逻辑（简化版）
            return self._simulate_response(prompt)
    
    def _simulate_response(self, prompt: str) -> str:
        """模拟LLM响应"""
        if "Observation:" in prompt:
            return "Thought: 我现在有了答案\nFinal Answer: [基于观察结果的答案]"
        
        if "计算" in prompt:
            return "Thought: 我需要进行计算\nAction: calculator[表达式]"
        elif "天气" in prompt:
            return "Thought: 我需要查询天气\nAction: search[北京天气]"
        elif "时间" in prompt:
            return "Thought: 我需要获取时间\nAction: time[]"
        else:
            return "Thought: 我需要更多信息\nFinal Answer: 请提供更具体的问题"
    
    def _parse_response(self, response: str) -> Tuple[str, str, str]:
        """解析LLM响应"""
        thought = ""
        action = ""
        final_answer = ""
        
        # 提取Thought
        thought_match = re.search(r'Thought:\s*(.*?)(?=Action:|Final Answer:|$)', response, re.DOTALL)
        if thought_match:
            thought = thought_match.group(1).strip()
        
        # 提取Action
        action_match = re.search(r'Action:\s*(.*?)(?=Observation:|Thought:|Final Answer:|$)', response, re.DOTALL)
        if action_match:
            action = action_match.group(1).strip()
        
        # 提取Final Answer
        final_match = re.search(r'Final Answer:\s*(.*?)$', response, re.DOTALL)
        if final_match:
            final_answer = final_match.group(1).strip()
        
        return thought, action, final_answer
    
    def _execute_tool(self, action: str) -> str:
        """执行工具"""
        match = re.match(r'(\w+)\[(.*?)\]', action)
        if not match:
            return f"工具格式错误: {action}"
        
        tool_name, params = match.groups()
        
        if tool_name not in self.tools:
            return f"工具不存在: {tool_name}"
        
        try:
            if tool_name == "time":
                return self.tools[tool_name]()
            else:
                return self.tools[tool_name](params)
        except Exception as e:
            return f"工具执行错误: {e}"
    
    def solve(self, question: str, max_steps: int = 5) -> str:
        """使用ReAct模式解决问题"""
        print(f"\n🤖 ReAct Agent 开始解决: {question}")
        print("=" * 60)
        
        # ReAct提示模板
        system_prompt = f"""你是一个智能助手，使用ReAct模式解决问题。

可用工具:
- calculator[表达式]: 计算数学表达式
- search[关键词]: 搜索信息  
- time[]: 获取当前时间

请严格按照以下格式回答:

Thought: 你的思考过程
Action: 工具名[参数]
Observation: 工具执行结果
... (重复直到得到答案)
Thought: 我现在知道最终答案了
Final Answer: 最终答案

问题: {question}

请开始:"""

        conversation = system_prompt
        
        for step in range(1, max_steps + 1):
            print(f"\n📍 步骤 {step}:")
            
            # 调用LLM
            response = self._call_llm(conversation)
            print(f"🧠 LLM响应: {response}")
            
            # 解析响应
            thought, action, final_answer = self._parse_response(response)
            
            # 处理思考
            if thought:
                print(f"💭 Thought: {thought}")
                conversation += f"\nThought: {thought}"
            
            # 检查最终答案
            if final_answer:
                print(f"✅ Final Answer: {final_answer}")
                return final_answer
            
            # 执行工具
            if action:
                print(f"🔧 Action: {action}")
                conversation += f"\nAction: {action}"
                
                # 执行工具并获取观察
                observation = self._execute_tool(action)
                print(f"👁️ Observation: {observation}")
                conversation += f"\nObservation: {observation}"
            
            # 如果没有行动也没有最终答案，继续下一轮
            if not action and not final_answer:
                conversation += "\n继续思考..."
        
        return "❌ 达到最大步骤限制"


def interactive_demo():
    """交互式演示"""
    print("🚀 ReAct Agent 交互式演示")
    print("输入 'quit' 退出\n")
    
    # 创建Agent（如果有OpenAI API Key会自动使用真实LLM）
    agent = RealReActAgent()
    
    while True:
        question = input("💬 请输入问题: ").strip()
        
        if question.lower() in ['quit', 'exit', '退出']:
            print("👋 再见！")
            break
        
        if not question:
            continue
        
        try:
            answer = agent.solve(question)
            print(f"\n🎯 最终答案: {answer}")
        except Exception as e:
            print(f"❌ 出错了: {e}")
        
        print("\n" + "="*60)


def batch_demo():
    """批量测试演示"""
    agent = RealReActAgent()
    
    test_cases = [
        "计算 15 + 27 的结果",
        "现在是几点？",
        "查询北京今天的天气",
        "什么是Python编程语言？"
    ]
    
    print("🧪 批量测试演示")
    print("=" * 60)
    
    for i, question in enumerate(test_cases, 1):
        print(f"\n🔍 测试 {i}: {question}")
        answer = agent.solve(question)
        print(f"🎯 结果: {answer}")
        print("-" * 40)


if __name__ == "__main__":
    print("选择演示模式:")
    print("1. 交互式演示")
    print("2. 批量测试")
    
    choice = input("请选择 (1/2): ").strip()
    
    if choice == "1":
        interactive_demo()
    else:
        batch_demo()
