import speech_recognition as sr

def ouvir():

    reconhecedor = sr.Recognizer()

    try:

        with sr.Microphone() as microfone:

            print(
                "\n🎤 Estou ouvindo..."
            )

            reconhecedor.adjust_for_ambient_noise(
                microfone,
                duration=1
            )

            audio = reconhecedor.listen(
                microfone,
                timeout=10,
                phrase_time_limit=10
            )

            print(
                "Processando..."
            )

            texto = (
                reconhecedor.recognize_google(
                    audio,
                    language="pt-BR"
                )
            )

            return texto

    except sr.UnknownValueError:

        return None

    except sr.RequestError:

        print(
            "Erro de conexão."
        )

        return None

    except Exception as erro:

        print(
            f"Erro: {erro}"
        )

        return None