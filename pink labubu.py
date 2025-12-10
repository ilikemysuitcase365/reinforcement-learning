import os
from google import generativeai as g
from google.generativeai import types
client = g.configure(api_key="AIzaSyAfQFi3TK_-JbRXkr6OIuJQ6q33bosuWMk")
def generate_response(prompt, temperature=0.3):
  """Generate a response from Gemini API."""
  try:
    contents = [types.Content(role="user", parts=[types.Part.from_text(text=prompt)])]
    config_params = types.GenerateContentConfig(temperature=temperature)
    response = client.generate_content(model="gemini-2.0-flash", ontents=contents, config=config_params)
    return response.text
  except Exception as e:
    return f"Error: {str(e)}"
def reinforcement_learning_activity():
  """Conduct a reinforcement learning activity"""
  print("\nReinforcement Learning Activity\n")
  prompt = input("Enter a prompt for the ai: ")
  initial_response = generate_response(prompt)
  print(f"Initial Response: {initial_response}")
  rating = int(input("Rate the response (1-5): "))
  feedback = input("Provide feedback: ")
  improved_response = f"{initial_response} (Improved with your feedback: {feedback})"
  print(f"Improved Response: {improved_response}")
  print("\nreflection")
  print("1. How did the feedback improve the response?")
  print("2. What aspects of the response could be further improved?")
def role_based_prompt_activity():
  """Conducts the role based prompts activity"""
  print("\nRole Based Prompts Activity\n")
  category = input("Enter a category (e.g., 'science', 'history', 'technology'): ")
  item = input(f"Enter a specific topic{category}")
  teacher_prompt = f"You are a teacher. Explain {item} in simple terms"
  expert_prompt = f"You are an expert in {category}. Provide a detailed explanation of {item}"
  print(f"Teacher's Explanation: generate_response(teacher_prompt)")
  print(f"Expert's Explanation: generate_response(expert_prompt)")
  print("\nReflection")
  print("1. How did the different roles affect the explanations?")
  print("2. Which explanation was more helpful? Why?")
def run_activity():
   """Runs the selected activity"""
   print("\nChoose an activity:")
   print("1. Reinforcement Learning")
   print("2. Role Based Prompts")
   choice = input("Enter your choice (1 or 2): ")
   if choice == "1":
     reinforcement_learning_activity()
   elif choice == "2":
     role_based_prompt_activity()
   else:
     print("Invalid choice. Please try again.")
if __name__ == "__main__":
  run_activity()