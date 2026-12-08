# Professeur Informatique

Chatbot pédagogique FastAPI, conteneurisé avec Docker. Les réponses IA passent par les Hugging Face Inference Providers ; sans jeton, l'application répond aux sujets disponibles dans `connaissances.txt`.

## Déploiement sur Render

Le dépôt contient `render.yaml` pour créer un service web Docker avec contrôle de santé sur `/health`. Connectez le dépôt GitHub à Render via **New → Blueprint**, puis appliquez la configuration. Les changements sur `main` sont déployés automatiquement.

Dans **Hugging Face → Settings → Access Tokens**, créez un jeton finement limité avec la permission **Make calls to Inference Providers**. Dans les variables d'environnement du service Render, définissez :

- `HF_TOKEN` : le jeton Hugging Face (à garder secret)
- `HF_MODEL` : `meta-llama/Llama-3.1-8B-Instruct` par défaut (modèle listé avec des fournisseurs d'inférence actifs)

Le modèle doit être disponible auprès d'un fournisseur d'inférence pour votre compte. La disponibilité et les crédits éventuels dépendent de Hugging Face et du fournisseur.

## Lancer avec Docker

Créez un fichier `.env` à partir de `.env.example`, puis renseignez `HF_TOKEN` si vous souhaitez activer les réponses IA :

```sh
docker compose up --build
```

L'application est accessible sur <http://localhost:8000>. Le contrôle de santé est disponible sur `/health`.
