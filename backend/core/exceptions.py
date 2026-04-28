class ChatbotException(Exception):
    pass

class NLUException(ChatbotException):
    pass

class GeminiException(ChatbotException):
    pass

class ToolException(ChatbotException):
    pass

class RAGException(ChatbotException):
    pass

class SessionNotFoundException(ChatbotException):
    pass

class ContextException(ChatbotException):
    pass
