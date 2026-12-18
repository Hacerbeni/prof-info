# Professeur Informatique

Chatbot pédagogique en français, spécialisé dans l'informatique. Il aide les apprenants à comprendre des notions, apprendre à programmer et résoudre des problèmes techniques. Le bot répond brièvement et avec courtoisie aux questions hors sujet en invitant à poser une question informatique.

Le projet utilise un modèle conversationnel accessible par API. Pour les essais et démonstrations, la configuration par défaut utilise le routeur de modèles gratuits d'OpenRouter (`openrouter/free`). Après financement, le même code peut appeler un modèle payant Hugging Face en changeant les variables d'environnement.

## Fonctionnalités

- Interface de discussion web avec réponses progressives.
- API HTTP avec FastAPI et endpoint de vérification `/health`.
- Modèle choisi par configuration : OpenRouter gratuit pour les démos, Hugging Face ou autre endpoint compatible pour la suite.
- Rôle de professeur d'informatique défini par instruction système.
- `connaissances.txt` : fiches pédagogiques courtes et références documentaires, ajoutées au contexte selon la question.
- Jetons d'API conservés dans les variables d'environnement, jamais dans le code.

Le modèle gratuit est soumis aux limites et à la disponibilité des fournisseurs. Le routeur gratuit choisit un modèle parmi ceux disponibles ; le modèle exact et ses performances peuvent varier. Consultez la [documentation OpenRouter sur les modèles gratuits](https://openrouter.ai/docs/guides/routing/routers/free-router) et sa [liste de modèles gratuits](https://openrouter.ai/models?max_price=0).

## Technologies et outils

| Élément | Utilisation |
| --- | --- |
| Python 3.11 | Langage de l'application |
| FastAPI | Serveur web et API |
| Pydantic | Validation des questions reçues |
| HTTPX | Appels asynchrones au fournisseur de modèles |
| Server-Sent Events (SSE) | Envoi progressif de la réponse au navigateur |
| HTML, CSS, JavaScript | Interface de discussion, sans framework front-end |
| OpenRouter / Hugging Face | Fournisseurs d'inférence configurables |
| Docker et Docker Compose | Construction et lancement reproductibles |
| Render | Option de déploiement web, configurée dans `render.yaml` |
| Git et GitHub | Versionnement et hébergement du dépôt |

Outils conseillés pour contribuer : Visual Studio Code, Python 3.11+, Git, et Docker Desktop si vous utilisez Docker.

## Structure du projet

```text
.
├── main.py              # API FastAPI, interface et appel au modèle
├── connaissances.txt    # Fiches informatiques et références
├── test_main.py         # Tests de sélection des fiches
├── requirements.txt     # Dépendances Python
├── .env.example         # Exemple de configuration locale
├── Dockerfile           # Image de l'application
├── docker-compose.yml   # Lancement local avec Docker
├── render.yaml          # Configuration de déploiement Render
└── README.md            # Documentation du projet
```

## Démarrage rapide avec Python

### 1. Prérequis

- Python 3.11 ou plus récent
- Une clé API OpenRouter pour les modèles gratuits
- Une connexion Internet

Créez une clé depuis [OpenRouter](https://openrouter.ai/keys). Le routeur `openrouter/free` ne facture pas les requêtes vers les modèles gratuits, mais ces modèles peuvent être limités ou momentanément indisponibles. Les conditions d'inscription et les limites sont fixées par le fournisseur.

En mode hébergé, les questions et les fiches documentaires pertinentes sont envoyées au fournisseur choisi pour générer la réponse. N'envoyez pas de mots de passe, de clés API ni de données personnelles ou confidentielles d'apprenants.

### 2. Installer le projet

Depuis le dossier du dépôt, sous Windows PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Sous macOS ou Linux :

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
```

Ouvrez `.env` et renseignez la clé :

```dotenv
LLM_API_KEY=votre_cle_openrouter
LLM_BASE_URL=https://openrouter.ai/api/v1/chat/completions
LLM_MODEL=openrouter/free
```

Ne publiez jamais `.env` ni votre clé. Le fichier est ignoré par Git.

### 3. Lancer

```sh
python -m uvicorn main:app --reload
```

Ouvrez <http://localhost:8000>. L'API est disponible sur `/stream` et son état sur `/health`.

## Démarrage avec Docker

1. Copiez `.env.example` vers `.env` et renseignez `LLM_API_KEY`.
2. À la racine du dépôt, lancez :

```sh
docker compose up --build
```

L'interface sera disponible sur <http://localhost:8000>. Pour arrêter le conteneur, faites `Ctrl+C`, puis lancez `docker compose down`.

## Passer du modèle gratuit au modèle payant Hugging Face

Le code utilise une API de conversation compatible avec le format OpenAI. Pour utiliser Hugging Face Inference Providers, créez un jeton Hugging Face autorisé à appeler les Inference Providers, puis remplacez les valeurs dans `.env` ou dans les variables du service de déploiement :

```dotenv
LLM_API_KEY=votre_jeton_hugging_face
LLM_BASE_URL=https://router.huggingface.co/v1/chat/completions
LLM_MODEL=meta-llama/Llama-3.1-8B-Instruct
```

Vérifiez que le modèle choisi est disponible auprès d'un fournisseur pour votre compte. Hugging Face peut exiger des crédits prépayés ou un abonnement selon le compte et le fournisseur ; changer de clé ne contourne pas cette facturation.

Pour revenir aux démos gratuites, remettez l'URL OpenRouter, `openrouter/free` et une clé OpenRouter.

## Déployer sur Render

Le dépôt contient `render.yaml` pour créer un service web Docker avec contrôle de santé sur `/health`.

1. Importez le dépôt dans Render et créez un Blueprint à partir de `render.yaml`.
2. Dans les variables d'environnement du service, ajoutez `LLM_API_KEY` avec votre clé OpenRouter. Render marque cette variable comme secrète.
3. Vérifiez que `LLM_BASE_URL` vaut `https://openrouter.ai/api/v1/chat/completions` et `LLM_MODEL` vaut `openrouter/free`.
4. Consultez les journaux Render si le fournisseur renvoie une erreur ou si son quota gratuit est atteint.

Le workflow GitHub `.github/workflows/deploy.yml` exécute les tests et construit l'image Docker pour chaque `push` ou pull request. Après un `push` réussi sur `main`, il déclenche automatiquement Render.

Pour activer ce déclenchement :

1. Dans Render, ouvrez le service `prof-info`, puis ajoutez un deploy hook depuis **Settings**.
2. Dans GitHub, ouvrez **Settings > Secrets and variables > Actions**.
3. Ajoutez un secret nommé `RENDER_DEPLOY_HOOK_URL` contenant l'URL du deploy hook.

Après chaque push sur `main`, Render déploiera uniquement si les tests et la construction Docker réussissent.

Les services gratuits d'hébergement et les quotas des fournisseurs peuvent s'endormir, être limités ou changer de conditions. Le mode gratuit convient aux tests et démonstrations, pas à une disponibilité de production garantie.

## Enrichir `connaissances.txt`

Le fichier est un petit corpus de référence, pas une encyclopédie exhaustive ni une base de données distante. Chaque ligne suit le format :

```text
SUJET|mots-clés séparés par des virgules|résumé pédagogique|références URL séparées par des points-virgules
```

Ajoutez une ligne par notion, avec des mots-clés réellement présents dans les questions courantes. Rédigez les résumés avec vos propres mots et privilégiez les documentations officielles, par exemple Python, MDN, Git, PostgreSQL, Docker, Kubernetes, OWASP et NIST. Le bot sélectionne les fiches les plus pertinentes et les transmet au modèle ; le modèle reste responsable de formuler une réponse adaptée. Les informations évolutives doivent être vérifiées dans les références.

## Modifier le projet

1. Créez une branche Git pour votre changement.
2. Installez les dépendances et configurez `.env`.
3. Modifiez le composant concerné (`main.py` pour le comportement, `connaissances.txt` pour le corpus, `README.md` pour la documentation).
4. Lancez les tests avec `python -m unittest -v`.
5. Lancez l'application et essayez au minimum une question d'informatique et une question hors sujet.
6. Vérifiez `/health`, puis construisez l'image avec `docker compose up --build` si votre changement touche au déploiement.
7. Ne commitez ni `.env`, ni clés, ni autres secrets.

## Références techniques

- [Documentation FastAPI](https://fastapi.tiangolo.com/)
- [Documentation Pydantic](https://docs.pydantic.dev/)
- [Documentation HTTPX](https://www.python-httpx.org/)
- [API de conversation OpenRouter](https://openrouter.ai/docs/api-reference/chat)
- [API Chat Completions Hugging Face](https://huggingface.co/docs/inference-providers/tasks/chat-completion)
- [Documentation Docker](https://docs.docker.com/)
- [Documentation Render](https://render.com/docs)
