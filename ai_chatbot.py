import time
def sanitize_input(raw_text):
    """
    Phase 1: Input & Sanitization
    Normalizes the raw feed by converting to lowercase and stripping whitespace.
    """
    return raw_text.lower().strip()

def start_chatbot():
    """
    Initializes the Logic Engine and runs the infinite heartbeat cycle.
    """
    print("=====================================================")
    print(" 🦾 SYSTEM INITIALIZED: CALISTHENICS COACH (V1.0) ")
    print(" Type 'exit' to end the training session.")
    print("=====================================================\n")
    # The Knowledge Base (Dictionary / Hash Map)
    # Operating at O(1) constant time lookup for instant coaching feedback.
    responses={
        'hello':"Coach bot active. Ready to build some raw strength today?",
        'who are you':"I am your deterministic AI Strength Coach. I operate on strict logic, just like strict form.",
        'status':"All systems nominal. Logic engine pumping at O(1) efficiency. No rest days for the algorithm.",
        'help': "Available commands: 'hello', 'pull-ups', 'sit-ups', 'body fat', 'status', 'exit'.",
        'pull-ups': "To hit a solid 25 reps, focus on strict form: full dead hang to chin over the bar. Engage your lats and avoid kipping!",
        'sit-ups': "Grinding out 100 sit-ups requires pacing and core endurance. Break them down into manageable sets of 20 or 25 and breathe rhythmically.",
        'body fat': "Standard body fat estimation uses the US Navy method (neck and waist measurements) or calipers. Consistency in your diet is the real variable here.",
        'exit': "Session complete. Great work today. Rest up, prioritize recovery, and I'll see you for the next workout."
    }
    print(f"System: Type 'help' to see my full list of commands, or try asking about 'pullups', 'routine', or 'diet'.")
    print("-" * 50)

    # The Infinite Cycle: Keeps the program alive until the exit command
    while True:
        # 1. Data Inflow
        raw_input = input("You:")
        # 2. Sanitization & Normalization
        clean_input = sanitize_input(raw_input)
        if clean_input in['exit','quit','bye']:
            print(f"Coach:{responses.get('exit')}")
            break
        # 4. Process & Response Generation
        # Atomic lookup and fallback in one step.
        fallback_message="Command unrecognized. My guardrails keep me focused on the workout plan. Type 'help' for valid inputs."
        reply=responses.get(clean_input,fallback_message)
        #Output Feedback Loop
        print(f"Output:-{reply}")

if __name__=="__main__":
    start_chatbot()
