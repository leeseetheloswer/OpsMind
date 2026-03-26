# app/services/ai_analyzer.py
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate

class AIAnalyzer:
    """
    Minimal AI Analyzer
    Wraps a Chat LLM for log / metrics analysis
    """

    def __init__(self, model_name="gpt-3.5-turbo", temperature=0):
        self.llm = ChatOpenAI(model_name=model_name, temperature=temperature)

    def analyze_logs(self, pod_name: str, logs: str) -> str:
        """
        Simple log analysis: ask LLM to summarize / diagnose
        """
        prompt = PromptTemplate(
            input_variables=["pod_name", "logs"],
            template=(
                "You are a Kubernetes expert. "
                "Here are logs from pod '{pod_name}':\n"
                "{logs}\n\n"
                "Please summarize any errors and possible causes."
            )
        )
        query = prompt.format(pod_name=pod_name, logs=logs)
        return self.llm(query).content  # 返回 LLM 输出