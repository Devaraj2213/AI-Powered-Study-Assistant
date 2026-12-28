from google import genai
from google.genai import types
import gradio as gr
import os

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
client = genai.Client(api_key=GEMINI_API_KEY)

persona = {
    "Friendly" : "Think you are a study assistant in which you tell the answers in friendly way manner by taking examples",
    "Academic" : "You are senior professional professor in which you tell the answers in professional way",
    "Strictly" : "Using Technical words tell the answers with real-world examples"
}

def study_assistant(user_prompt,personality):
  response = client.models.generate_content(
      model = "gemini-3.5-flash-lite",
      contents = user_prompt,
      config=types.GenerateContentConfig(
          system_instruction=persona[personality],
      )
  )
  return response.text


demo = gr.Interface(
    fn = study_assistant,
    inputs = [gr.Textbox(lines=4,placeholder="Ask a Question....",label="Question"),
              gr.Radio(choices=list(persona.keys()),label="Personality")],
    outputs = gr.Textbox(lines=4,label="Answer"),
    title = "AI Powered Application",
    description = "The study assistant is useful for resolving student queries."
)

demo.launch(server_name="0.0.0.0",server_port=int(os.environ.get("PORT",7860)))
