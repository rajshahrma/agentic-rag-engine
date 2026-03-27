from src.agents.retriever_agent import RetrieverAgent
from src.agents.answer_agent import AnswerAgent
from src.agents.evaluator_agent import EvaluatorAgent

class Orchestrator:
    def __init__(self):
        self.retriever = RetrieverAgent()
        self.answer = AnswerAgent()
        self.evaluator = EvaluatorAgent()

    def handle(self, query):
        context = self.retriever.retrieve(query)
        answer = self.answer.generate(query, context)
        score = self.evaluator.evaluate(answer)

        if score < 0.6:
            return "Low confidence response"

        return answer
