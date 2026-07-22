from core.llm import LLM


class Assistant:

    def __init__(self):
        self.llm = LLM()

    def chat(self):

        print("Jarvis is online.")
        print("Type 'exit' to quit.\n")

        while True:

            user_input = input("You: ")

            if user_input.lower() == "exit":
                print("Jarvis: Goodbye!")
                break

            reply = self.llm.generate_response(user_input)

            print(f"\nJarvis: {reply}\n")