from adk.agent import Agent
from adk.prompt import Prompt
from adk.model import Model

class ChatbotAgent(Agent):
    def __init__(self):
        super().__init__()
        self.prompt = Prompt("You are a helpful chatbot for CrossFit Felix.")
        self.model = Model("gemini-1.0-pro")

    def handle_request(self, request):
        response = self.model.generate(self.prompt, request)
        return response
