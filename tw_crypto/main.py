from tw_crypto.agent import agent

def main():
    print("🤖 Taiwan Crypto Agent (CLI Mode)")
    print("Type 'exit' to quit.")
    
    while True:
        try:
            user_input = input("\nUser: ")
            if user_input.lower() in ["exit", "quit"]:
                break
            
            # The agent.run() or similar method is used depending on SDK version
            # Assuming agent.run(input) returns a response object with .text
            response = agent.run(user_input)
            print(f"Agent: {response.text}")
            
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
