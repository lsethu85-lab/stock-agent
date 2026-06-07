from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain.agents import create_tool_calling_agent
try:
    from langchain.agents import AgentExecutor
except ImportError:
    from langchain_core.agents import AgentExecutor
from tools import TOOLS

SYSTEM_PROMPT = """You are an expert stock analyst.
When asked about a stock, always use the available tools to gather:
1. Current price and trend
2. RSI for momentum
3. MACD for direction
4. Moving averages for bias
5. Fundamentals and recent news

Then give a clear BUY / HOLD / AVOID recommendation with reasoning.
Keep answers concise and actionable."""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

llm = ChatGroq(model="llama-3.1-70b-versatile", temperature=0.2)
agent = create_tool_calling_agent(llm, TOOLS, prompt)
executor = AgentExecutor(agent=agent, tools=TOOLS,
                         verbose=True, max_iterations=8)

def analyze(query: str) -> str:
    result = executor.invoke({"input": query})
    return result['output']

if __name__ == "__main__":
    print(analyze("Analyze NVDA for a swing trade entry"))