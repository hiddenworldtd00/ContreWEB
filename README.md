# CONTRE_WEB - Cloneur Complet de Sites Web

> **Développé par les hacker_tchadien** - Outil de clonage et d'archivage de sites web

## Description

CONTRE_WEB est un outil Python puissant qui permet de télécharger et d'archiver **l'intégralité** d'un site web : HTML, CSS, JavaScript, images, vidéos, polices et tous les autres ressources. Il affiche un **globe terrestre ASCII animé** dans le logo au démarrage.

## Fonctionnalités

- **Clone complet** — Télécharge tout le contenu d'un site web
- **Globe terrestre animé** — Logo ASCII avec rotation du globe
- **Récursion intelligente** — Suit les liens internes jusqu'à une profondeur configurable
- **Préservation des liens** — Convertit les URLs pour fonctionner en local
- **Multithreading** — Téléchargement rapide et parallèle
- **Barre de progression** — Visualisation en temps réel
- **Export structuré** — Organisation des fichiers par type
- **Journal détaillé** — Log de toutes les opérations

## Installation

```bash
pip install -r requirements.txt
```

## Utilisation

```bash
python contre_web.py
```

Puis entrez l'URL du site à cloner, exemple :
```
https://example.com
```

## Options disponibles

| Option | Description |
|--------|-------------|
| Profondeur | Niveau de récursion (1-10) |
| Threads | Nombre de téléchargements parallèles |
| User-Agent | Personnalisation du navigateur |
| Timeout | Délai maximum par requête |
| Domaine strict | Limiter au domaine principal |

## Structure des fichiers téléchargés

```
site_web/
├── index.html
├── css/
│   └── style.css
├── js/
│   └── script.js
├── images/
│   └── logo.png
├── fonts/
└── autres/
```

## Avertissement

**Usage éducatif uniquement.** Respectez les droits d'auteur et les conditions d'utilisation des sites web.

## Auteur

**les hacker_tchadien**
