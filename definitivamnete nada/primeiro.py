import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from openai import AzureOpenAI
import azure.cognitiveservices.speech as speech_sdk

# Inicializa o Flask
app = Flask(__name__)
CORS(app)

# Carrega as variáveis do .env
load_dotenv()

# Configura o Azure Speech
speech_key = os.getenv("AZURE_SPEECH_KEY")
speech_region = os.getenv("AZURE_SPEECH_REGION")
speech_config = speech_sdk.SpeechConfig(subscription=speech_key, region=speech_region)
speech_config.speech_synthesis_voice_name = "pt-BR-FranciscaNeural"

# Configura o Azure OpenAI
azure_oai_endpoint = os.getenv("AZURE_OAI_ENDPOINT")
azure_oai_key = os.getenv("AZURE_OAI_KEY")
azure_oai_deployment = os.getenv("AZURE_OAI_DEPLOYMENT")

client = AzureOpenAI(
    azure_endpoint=azure_oai_endpoint,
    api_key=azure_oai_key,
    api_version="2024-02-15-preview"
)

# Histórico de conversa
messages_array = [{"role": "system", "content": "Você é um assistente de IA prestativo e conciso."}]

def falar_texto(texto):
    """Faz a IA falar a resposta usando o serviço de fala do Azure."""
    audio_config = speech_sdk.audio.AudioOutputConfig(use_default_speaker=True)
    synthesizer = speech_sdk.SpeechSynthesizer(speech_config, audio_config)
    result = synthesizer.speak_text_async(texto).get()
    if result.reason != speech_sdk.ResultReason.SynthesizingAudioCompleted:
        print("Erro ao sintetizar fala:", result.reason)

@app.route("/chat", methods=["POST"])
def chat():
    """Recebe a mensagem do usuário, responde e fala a resposta."""
    user_message = request.json.get("message", "")
    if not user_message:
        return jsonify({"error": "Mensagem vazia"}), 400

    messages_array.append({"role": "user", "content": user_message})

    # Chama a IA
    response = client.chat.completions.create(
        model=azure_oai_deployment,
        messages=messages_array
    )

    ai_text = response.choices[0].message.content
    messages_array.append({"role": "assistant", "content": ai_text})

    print(f"Usuário: {user_message}\nIA: {ai_text}\n")

    # Fala a resposta
    falar_texto(ai_text)

    return jsonify({"response": ai_text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
