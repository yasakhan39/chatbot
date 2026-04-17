import random

class SimpleChatbot:
    def __init__(self):
        self.responses = {
            'hello': ['Hello! How are you?', 'Hi there!', 'Hey! How can I help?'],
            'how are you': ['I am doing great!', 'I am fine, thanks for asking!', 'Doing well!'],
            'what is your name': ['I am a chatbot!', 'I am SimplBot!', 'You can call me Bot!'],
            'bye': ['Goodbye!', 'See you later!', 'Bye! Have a great day!'],
            'help': ['I can help you with conversations!', 'What do you need help with?']
        }
    
    def get_response(self, user_input):
        user_input = user_input.lower()
        for key in self.responses:
            if key in user_input:
                return random.choice(self.responses[key])
        return "I am not sure how to respond to that. Try saying hello!"
    
    def chat(self):
        print("Chatbot: Hello! Type 'bye' to exit.")
        while True:
            user_input = input("You: ")
            if user_input.lower() == 'bye':
                print("Chatbot:", random.choice(self.responses['bye']))
                break
            response = self.get_response(user_input)
            print("Chatbot:", response)

if __name__ == '__main__':
    bot = SimpleChatbot()
    bot.chat()
