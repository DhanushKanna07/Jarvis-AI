from core.llm import LLM
from core.memory import ConversationMemory


class Assistant:

    def __init__(self):
        self.llm = LLM()
        self.memory = ConversationMemory()

    def chat(self):

        print("Jarvis is online.")
        print("Type 'exit' to quit.\n")

        while True:

            user_input = input("You: ")

            if user_input.lower() == "exit":
                print("Jarvis: Goodbye!")
                break

            # Store user message
            self.memory.add_user_message(user_input)

            # Send full conversation
            reply = self.llm.generate_response(
                self.memory.get_history()
            )

            # Store assistant reply
            self.memory.add_assistant_message(reply)

            print(f"\nJarvis: {reply}\n")