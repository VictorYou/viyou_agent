class Agent:
    def __init__(self):
        self.running = False

    def start(self):
        self.running = True
        print("Agent started.")

    def stop(self):
        self.running = False
        print("Agent stopped.")

    def process_request(self, request):
        if not self.running:
            return "Agent is not running."
        # Implement request processing logic here
        return f"Processing request: {request}"