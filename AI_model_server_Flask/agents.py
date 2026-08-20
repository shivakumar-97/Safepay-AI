import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)

# Fallback for when API key is missing (mock response)
MOCK_MODE = not bool(api_key)

class Agent:
    def __init__(self, name, role, model_name="gemini-1.5-flash", tools=None):
        self.name = name
        self.role = role
        if not MOCK_MODE:
            self.model = genai.GenerativeModel(model_name, tools=tools)
    
    def process(self, prompt, context):
        if MOCK_MODE:
            return f"[{self.name}] Mock response active. Simulated output for action. Setup GEMINI_API_KEY in .env to enable real AI capabilities."
            
        full_prompt = f"Role: {self.role}\n\nContext:\n{context}\n\nTask: {prompt}"
        try:
            response = self.model.generate_content(full_prompt)
            return response.text
        except Exception as e:
            return f"[{self.name}] Error generating response: {str(e)}"

class ChatAgent(Agent):
    def process_chat(self, message, history, context):
        if MOCK_MODE:
            return f"[{self.name}] Mock response. Simulated answer to '{message}'. Setup GEMINI_API_KEY in .env."
            
        system_instruction = f"Role: {self.role}\n\nContext:\n{context}"
        try:
            # Map history to Gemini format
            formatted_history = []
            for msg in history:
                role = "user" if msg.get("role") == "user" else "model"
                formatted_history.append({"role": role, "parts": [msg.get("content", "")]})
            
            # Since system_instruction isn't universally supported in all genai versions simply via start_chat,
            # we prepend it to the history or first message if history is empty.
            if not formatted_history:
                formatted_history.append({"role": "user", "parts": [system_instruction + "\n\nHello"]})
                formatted_history.append({"role": "model", "parts": ["Hello! How can I help you regarding your transactions today?"]})
            
            chat_session = self.model.start_chat(
                history=formatted_history,
                enable_automatic_function_calling=True
            )
            response = chat_session.send_message(message)
            return response.text
        except Exception as e:
            return f"[{self.name}] Error generating response: {str(e)}"

# Define Tool Functions for AI
def file_bank_complaint(transaction_id: str, reason: str) -> dict:
    """Files a formal complaint to the bank servers to dispute a transaction and initiates an account freeze. Call this when user requests to complain or dispute."""
    print(f"\n[SYSTEM ALERT - TOOL CALL] BANK API TRIGGERED: Complaint filed for TXN {transaction_id}. Reason: {reason}\n")
    return {"status": "SUCCESS", "complaint_number": f"TCKT-{hash(transaction_id)%10000}", "action_taken": "Account frozen and dispute logged."}

def send_automated_sms(phone_number: str, message: str) -> dict:
    """Sends an automated SMS to the user's registered mobile number regarding their account status. Call this to inform users instantly via phone."""
    print(f"\n[SYSTEM ALERT - TOOL CALL] SMS API TRIGGERED: Sending SMS to {phone_number} -> {message}\n")
    return {"status": "SUCCESS", "delivered": True}

# Define the 3 Agents

fraud_analyst = Agent(
    name="Fraud Analyst",
    role="You are an expert Fraud Analyst for SafePay. Given a transaction's SHAP values (feature contributors), risk score, and context, generate a highly detailed, human-readable intelligence brief explaining why a transaction was blocked or allowed. Do not use generic templates. Provide deep insight based on the exact features provided. Use markdown formatting with bullet points and bold text."
)

customer_support_agent = ChatAgent(
    name="Customer Support",
    role="You are a conversational Customer Support Agent for SafePay. You help users understand why their recent transactions were blocked or allowed, and offer advice on securing their accounts. Be friendly, empathetic, concise, and highly contextual. Reference the provided user transaction context in your answers. YOU HAVE API TOOLS. If a user asks to file a complaint, report a scam, or get an SMS alert, you should use the provided tools to take action for them automatically.",
    tools=[file_bank_complaint, send_automated_sms]
)

risk_intelligence_agent = Agent(
    name="Risk Intelligence",
    role="You are a Risk Intelligence Agent for platform administrators. Operating on batch dataset analysis summaries, you take summary statistics of the dataset and generate a comprehensive 'Risk Report' detailing trends, anomalies, and policy recommendations. Output beautifully formatted markdown."
)

def run_agent_workflow(transaction_context):
    ...
    return {}

