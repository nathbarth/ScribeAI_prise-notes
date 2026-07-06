"""
Module de configuration centralisée pour Scribe.

Charge la clé API Groq et les noms de modèles depuis le fichier .env,
et échoue clairement si une variable essentielle est absente.
"""

import os
from dotenv import load_dotenv

# Charge les variables définies dans le fichier .env vers l'environnement
load_dotenv()

# Récupération de la clé API
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise RuntimeError(
        "GROQ_API_KEY est absente. "
        "Copiez .env.example vers .env et renseignez votre clé API Groq "
        "(voir console.groq.com/keys)."
    )

# Noms des modèles utilisés — seul endroit du projet où ils apparaissent
STT_MODEL = os.getenv("STT_MODEL", "whisper-large-v3-turbo")
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.3-70b-versatile")
