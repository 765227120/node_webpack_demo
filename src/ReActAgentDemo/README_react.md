# ReAct Agent Demo

基于ReAct (Reasoning and Acting) 范式的智能Agent实现演示。

## 什么是ReAct？

ReAct是一种结合推理(Reasoning)和行动(Acting)的AI Agent框架，它让语言模型能够：

1. **Thought (思考)**: 分析问题，制定计划
2. **Action (行动)**: 调用外部工具获取信息
3. **Observation (观察)**: 观察行动结果
4. **重复循环**: 直到找到最终答案

## 项目结构

```
react_agent_demo.py    # ReAct Agent核心实现
README_react.md        # 项目说明文档
```

## 核心组件

### 1. AgentState
管理Agent的状态，包括当前的思考、行动、观察结果等。

### 2. ToolRegistry
工具注册中心，负责管理和执行各种外部工具：
- `calculator`: 数学计算工具
- `search`: 网络搜索工具（模拟）
- `time`: 获取当前时间工具

### 3. ReActAgent
核心Agent类，实现ReAct循环：
- 解析用户问题
- 生成思考和行动
- 执行工具调用
- 观察结果并继续推理

## 使用方法

### 运行Demo
```bash
python react_agent_demo.py
```

### 示例对话

**用户**: 计算 2 + 3 等于多少？

**Agent执行流程**:
```
Thought: 我需要计算2+3的结果
Action: calculator[2+3]
Observation: 5
Thought: 我现在知道最终答案了
Final Answer: 2 + 3 = 5
```

## 支持的问题类型

1. **数学计算**: "计算 10 * 5 的结果"
2. **信息查询**: "什么是Python？"
3. **天气查询**: "北京今天的天气怎么样？"
4. **时间查询**: "现在几点了？"

## 扩展功能

### 添加新工具

```python
def new_tool(param):
    """新工具功能"""
    return "工具执行结果"

agent.tool_registry.register("new_tool", new_tool, "新工具描述")
```

### 集成真实LLM

在实际应用中，可以将 `_simulate_llm_response` 方法替换为真实的LLM API调用：

```python
def _call_real_llm(self, prompt: str) -> str:
    """调用真实LLM API"""
    # 例如调用OpenAI API
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
```

## ReAct vs 传统Prompt

### 传统Prompt
- 一次性生成答案
- 无法获取外部信息
- 缺乏推理过程

### ReAct Approach
- 迭代式推理和行动
- 可以调用外部工具
- 透明的思考过程
- 更可控的执行流程

## 参考资料

- [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629)
- [知乎文章: ReAct Agent详解](https://zhuanlan.zhihu.com/p/16296016085)

## 注意事项

1. 当前实现使用模拟的LLM响应，实际部署时需要接入真实的LLM服务
2. 工具执行需要适当的安全检查
3. 可以根据具体需求扩展更多工具和功能
