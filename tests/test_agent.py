import unittest
from src.agent import ChatbotAgent

class TestChatbotAgent(unittest.TestCase):
    def test_handle_request(self):
        agent = ChatbotAgent()
        response = agent.handle_request("Hello")
        self.assertIsNotNone(response)
