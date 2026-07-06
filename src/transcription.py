"""
Module de transcription audio via l'API Speech-to-Text de Groq.
"""

import os
from groq import Groq, GroqError
from config import GROQ_API_KEY, STT_MODEL

client = Groq(api_key=GROQ_API_KEY)


def transcrire_audio(chemin_fichier: str) -> str:
    """
    Transcrit un fichier audio en texte via le modèle STT de Groq.

    :param chemin_fichier: chemin vers le fichier audio à transcrire
    :return: le texte transcrit
    :raises FileNotFoundError: si le fichier audio n'existe pas
    :raises RuntimeError: si l'appel à l'API échoue
    """
    if not os.path.isfile(chemin_fichier):
        raise FileNotFoundError(f"Fichier audio introuvable : {chemin_fichier}")

    try:
        with open(chemin_fichier, "rb") as fichier_audio:
            transcription = client.audio.transcriptions.create(
                file=fichier_audio,
                model=STT_MODEL,
                response_format="verbose_json",
                temperature=0.0,
            )
    except GroqError as erreur:
        raise RuntimeError(f"Erreur lors de l'appel à l'API Groq : {erreur}")

    return transcription.text
