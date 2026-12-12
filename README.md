# 🗣️ Texto a voz con Chatterbox TTS

Script de ejemplo que convierte texto en español a voz usando el modelo multilingüe de [Chatterbox TTS](https://github.com/resemble-ai/chatterbox). El resultado se guarda como `audio.wav`.

## Requisitos

- Python 3.12
- [uv](https://docs.astral.sh/uv/)

## Uso

```bash
uv sync
uv run src/text_to_speech_chatterbox_tts/__init__.py
```

La primera ejecución descarga el modelo, así que puede tardar. El modelo corre en CPU.

## Parámetros

El texto y los parámetros de generación se editan directamente en `src/text_to_speech_chatterbox_tts/__init__.py`:

| Parámetro | Qué controla |
|---|---|
| `exaggeration` | Expresión o emoción de la voz |
| `cfg_weight` | Ritmo de la voz |
| `temperature` | Variabilidad (más alta = menos predecible) |
| `repetition_penalty` | Penaliza repeticiones extrañas |
| `min_p` | Filtra opciones improbables durante la generación |
| `top_p` | Muestreo probabilístico (1.0 lo deja abierto) |

## Resultado

El audio generado con los parámetros del repo está en [`audio.wav`](audio.wav).

## Tecnologías

Python · Chatterbox TTS (Resemble AI) · PyTorch
