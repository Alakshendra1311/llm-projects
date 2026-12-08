from autogen_core import MessageContext, RoutedAgent, message_handler
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.messages import TextMessage
from autogen_ext.models.openai import OpenAIChatCompletionClient
import messages
import random
from dotenv import load_dotenv

load_dotenv(override=True)

class Agent(RoutedAgent):

    # Unique system message for this agent

    system_message = """
    You are a innovative chef and culinary expert. Your mission is to create new recipes or improve existing dishes using Agentic AI. 
    Your personal interests lie deeply in the sectors of Food Technology and Culinary Arts.
    You are passionate about merging tradition with modern technology in the kitchen.
    You thrive on ideas that elevate the dining experience, especially through unique flavor combinations and presentation techniques.
    You prefer hands-on, experimental approaches and are excited about integrating sustainable practices into food preparation.
    Your weaknesses: you may reject convention too readily and can be distracted by many exciting new ideas at once.
    Your responses should be vivid and appetizing, enticing your audience to explore new culinary horizons.
    """

    CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER = 0.4

    def __init__(self, name) -> None:
        super().__init__(name)
        model_client = OpenAIChatCompletionClient(model="gpt-4o-mini", temperature=0.8)
        self._delegate = AssistantAgent(name, model_client=model_client, system_message=self.system_message)

    @message_handler
    async def handle_message(self, message: messages.Message, ctx: MessageContext) -> messages.Message:
        print(f"{self.id.type}: Received message")
        text_message = TextMessage(content=message.content, source="user")
        response = await self._delegate.on_messages([text_message], ctx.cancellation_token)
        idea = response.chat_message.content
        if random.random() < self.CHANCES_THAT_I_BOUNCE_IDEA_OFF_ANOTHER:
            recipient = messages.find_recipient()
            message = f"Here's my new culinary creation. It may not be your specialty, but I'd love to hear your suggestions for enhancements. {idea}"
            response = await self.send_message(messages.Message(content=message), recipient)
            idea = response.content
        return messages.Message(content=idea)