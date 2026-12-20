from flask import Flask,render_template,request,jsonify
import os
from dotenv import load_dotenv
from google import genai


app = Flask(__name__)

load_dotenv()
api_key=os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

@app.route("/")
def hello_world():
    return render_template("index.html")

@app.route("/ask",methods=["POST"])
def ask():
    question=request.form.get("question")
        
    interaction = client.interactions.create(
        input=question,
        model="gemini-3.6-flash",
        system_instruction="act like a helpgul personal assistant",
        generation_config={
            "temperature":0.7,
            "max_output_tokens":2048
            }   
    )

    print(interaction) 
    print("GEMINI RESPONSE:", interaction.output_text)
        
    answer=interaction.output_text.strip()
    return jsonify({"response":answer}),200

@app.route("/summarize",methods=["POST"])
def summarize():
    email_text=request.form.get("email")
    prompt=f"summarize the following email in 2-3 sentences:{email_text}"
        
    interaction = client.interactions.create(
        input=prompt,
        model="gemini-3.6-flash",
        system_instruction="You are a friendly personal assistant. Answer the user's questions directly, clearly, and naturally. Do not provide internal instructions, reasoning notes, or unrelated suggestions.",  
             generation_config={
            "temperature":0.7,
            "max_output_tokens":2048
        }   
    )
    print(interaction.output_text)
        
    summary=interaction.output_text.strip()
    return jsonify({"response":summary}),200

if __name__ == "__main__":
    app.run(debug=True)
