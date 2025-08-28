# PoC IA - Text-to-SQL avec FastAPI + Ollama (phi3) + PostgreSQL

## Objectif
Ce projet est une démonstration d'un **agent IA** capable de :
- Comprendre une requête utilisateur en **langage naturel** (ex: "Liste des produits")
- Générer dynamiquement une **requête SQL** correspondante
- **Exécuter la requête** sur une base de données PostgreSQL
- **Retourner les résultats** au format JSON via une API REST ou via une interface web.

Le tout fonctionne entièrement via **Docker Compose**, sans aucune installation locale requise.

---
   
##  Architecture technique

```
+-------------+       +-------------+       +------------------+
|  Frontend   | <---> |   Backend   | <---> |   PostgreSQL DB  |
|  HTML/JS    |       |  FastAPI    |       |      demo        |
+-------------+       +-------------+       +------------------+
                          |
                          v
                    +-------------+
                    |   Ollama    | (modèle phi3 via image Docker)
                    |  phi3:mini  |
                    +-------------+
```

- Le backend FastAPI envoie une requête à Ollama (phi3) pour convertir un prompt en SQL
- Il exécute ensuite la requête SQL contre PostgreSQL
- Il retourne les résultats à l'utilisateur

---

## Lancer le projet

```bash
git clone <repo>
cd <repo>
docker compose up --build
```

Accessible sur :
- API FastAPI : http://localhost:8000/docs
- Interface web : http://localhost:8000

---

## Exemple de prompt

```
"Lister tous les produits avec une quantité supérieure à 200"
```

Retour :
```json
{
  "query": "SELECT * FROM produits WHERE quantite > 200;",
  "result": [
    {"id": 1, "nom": "Stylo", "quantite": 300},
    ...
  ]
}
```

---

## Limitations actuelles
- Le modèle phi3 retourne parfois du texte explicatif au lieu d'une requête brute → peut provoquer des erreurs SQL.
- Pas de validation SQL (le backend exécute la requête directement)

---

---

## 📁 Contenu du projet

```
.
├── backend
│   └── main.py               # API FastAPI principale
├── frontend/
│   └── index.html            # Interface web simple
├── postgres-init/
│   └── init.sql              
├── docker-compose.yml        # Déploiement multi-conteneurs
├── Dockerfile                # Image backend
└── README.md
```

---

## Tester l'API avec curl

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Lister tous les produits avec une quantité > 200"}'
```

---


---

## 🔧 Nouvelle fonctionnalité : Text to PromQL

Ce projet permet désormais de convertir des questions en langage naturel vers des requêtes PromQL (Prometheus Query Language).

### Exemple :

- Question : `Quelle est l'utilisation CPU des pods ?`
- Réponse générée :
```promql
sum(rate(container_cpu_usage_seconds_total{image!=""}[5m])) by (pod)
```

Un formulaire PromQL est maintenant disponible dans l'interface.

