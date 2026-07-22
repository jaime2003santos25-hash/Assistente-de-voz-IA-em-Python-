# 🎙️ Assistente de Voz com Gemini

Projeto desenvolvido durante as aulas de Python para criação de um assistente de voz utilizando reconhecimento de fala, Inteligência Artificial Gemini e síntese de voz.

## 📸 Demonstração

![Assistente de Voz](screenshots/Assistente_de_voz.png)

## 🚀 Funcionalidades

- 🎤 Captura de voz
- 📝 Conversão de voz para texto
- 🤖 Integração com Google Gemini
- 🔊 Conversão de texto para voz
- 🧠 Memória de conversa
- 📋 Registro de logs

## 📂 Estrutura

```text
app.py                         → Arquivo principal

services/
├── speech_to_text.py          → Reconhecimento de voz
├── ia.py                      → Integração com Gemini
├── text_to_speech.py          → Conversão texto → voz
├── memoria.py                 → Memória da conversa
└── logger.py                  → Logs