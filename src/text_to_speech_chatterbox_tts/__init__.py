import torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS

print("Cargando Modelo:")

modelo = ChatterboxMultilingualTTS.from_pretrained(
    device="cpu"
)
texto = "Hola, bienvenidos a Inteligencia artificial generativa, vamos a crear audios, imagenes, texto, y si el pc aguanta videos"

print("Generando audio...")

audio = modelo.generate(
    texto,
    language_id="es",
    exaggeration=0.7, #Expresion o emocion
    cfg_weight=0.4, #Nos ajusta el ritmo, si la voz va demasiado rapido
    temperature=0.8, #Controla la variabilidad, Mas alta= menos predecible
    repetition_penalty=1.2, #Penaliza repeticiones extranias
    min_p=0.05, #Filtra opciones improbables dirante la generacion
    top_p=1.0 #Controla el muestreo probabilistico, 1.0 lo deja abierto    
)

ta.save(
    "audio.wav",
    audio,
    modelo.sr
)

print("Audio Guardado")
