# 🚗 PitStop - Assistant IA Automobile Multilingue

## 📖 Description
**PitStop** est un assistant IA automobile intelligent conçu pour aider les conducteurs à diagnostiquer des problèmes de voiture, comme des bruits, des vibrations, ou des codes de panne (DTC). Ce projet a été développé dans le cadre de **WayCare** chez XELERO, une solution d’IA pour la gestion intelligente des véhicules. PitStop utilise l’API OpenAI (GPT-4o mini) pour générer des réponses conversationnelles, avec une interface CLI et une API REST via FastAPI.

### Objectifs
- Aider les conducteurs à comprendre les bruits, vibrations, et codes DTC de leur voiture.
- Fournir des réponses multilingues (anglais, français, arabe) adaptées au niveau technique de l’utilisateur.
- Offrir une API REST pour intégrer l’assistant dans des applications (e.g., WayCare).

### Fonctionnalités
- **Multilinguisme** : Détection automatique de la langue (anglais, français, arabe) avec `langdetect`.
- **Diagnostic de bruits/vibrations** : Analyse des descriptions (e.g., "bruit de grincement") et suggestion de causes possibles avec niveau de sévérité (🟢🟠🔴).
- **Explication des codes DTC** : Décodage des codes (e.g., P0420) avec symptômes, conséquences, et étapes de dépannage.
- **Interface CLI** : Interaction via terminal pour tester le chatbot.
- **API REST** : Endpoints FastAPI pour intégrer PitStop dans des applications externes.
- **Ton amical** : Réponses empathiques et accessibles, avec des emojis (🚗🔧) pour une expérience utilisateur agréable.

## 🛠️ Prérequis
Pour exécuter ce projet, vous devez avoir :
- Python 3.8 ou supérieur
- Une clé API OpenAI (pour GPT-4o mini)
- Bibliothèques Python :
  - `openai` (pour l’API OpenAI)
  - `langdetect` (pour la détection de langue)
  - `spacy` (pour le traitement du langage naturel)
  - `fastapi` et `uvicorn` (pour l’API REST)
  - `pydantic` (pour la validation des entrées)

### Installation
1. Clonez ce dépôt GitHub :
   ```bash
   git clone <URL-du-dépôt>
   cd pitstop