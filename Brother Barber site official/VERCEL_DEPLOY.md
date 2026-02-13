# 🚀 Déploiement sur Vercel - Brother Barber Creil

Ce guide vous explique comment déployer le site Brother Barber sur Vercel.

## 📋 Prérequis

1. Un compte Vercel (gratuit) : https://vercel.com
2. Git installé sur votre machine
3. Vercel CLI (optionnel) : `npm i -g vercel`

## 🔧 Configuration

### Variables d'environnement à configurer dans Vercel

Allez dans **Settings > Environment Variables** de votre projet Vercel et ajoutez :

#### Obligatoires :
- `SECRET_KEY` : Clé secrète pour Flask (générez une chaîne aléatoire)
- `JWT_SECRET_KEY` : Clé secrète pour JWT (générez une chaîne aléatoire)
- `DATABASE_URL` : URL de votre base de données PostgreSQL

#### Optionnelles (pour Stripe) :
- `STRIPE_PUBLIC_KEY` : Clé publique Stripe
- `STRIPE_SECRET_KEY` : Clé secrète Stripe

#### Exemple de génération de clés secrètes :
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### Base de données

**IMPORTANT** : Vercel ne supporte pas SQLite. Vous devez utiliser une base de données PostgreSQL.

#### Option 1 : Vercel Postgres (recommandé)
1. Dans votre projet Vercel, allez dans **Storage**
2. Créez une nouvelle base de données Postgres
3. Copiez l'URL de connexion dans `DATABASE_URL`

#### Option 2 : Base de données externe
- Utilisez un service comme Supabase, Railway, ou Neon
- Ajoutez l'URL de connexion dans `DATABASE_URL`

Format de l'URL : `postgresql://user:password@host:5432/database_name`

## 📦 Déploiement

### Méthode 1 : Via l'interface Vercel (recommandé)

1. **Connectez votre repository Git**
   - Allez sur https://vercel.com
   - Cliquez sur "Add New Project"
   - Importez votre repository GitHub/GitLab/Bitbucket

2. **Configurez le projet**
   - Framework Preset : **Other**
   - Root Directory : `/` (racine)
   - Build Command : (laissez vide)
   - Output Directory : (laissez vide)

3. **Ajoutez les variables d'environnement**
   - Configurez toutes les variables listées ci-dessus

4. **Déployez**
   - Cliquez sur "Deploy"
   - Attendez la fin du déploiement

### Méthode 2 : Via Vercel CLI

```bash
# Installer Vercel CLI (si pas déjà fait)
npm i -g vercel

# Se connecter à Vercel
vercel login

# Déployer
vercel

# Pour déployer en production
vercel --prod
```

## 🔍 Vérification

Après le déploiement :

1. **Vérifiez que l'API fonctionne** :
   - `https://votre-domaine.vercel.app/api/services`
   - Devrait retourner la liste des services

2. **Vérifiez le front-end** :
   - `https://votre-domaine.vercel.app/`
   - Devrait afficher la page d'accueil

3. **Vérifiez les logs** :
   - Dans le dashboard Vercel, allez dans **Deployments > [votre déploiement] > Logs**
   - Vérifiez qu'il n'y a pas d'erreurs

## 🐛 Résolution de problèmes

### Erreur : "Database connection failed"
- Vérifiez que `DATABASE_URL` est correctement configurée
- Vérifiez que votre base de données accepte les connexions depuis Vercel
- Pour Vercel Postgres, les connexions sont automatiquement autorisées

### Erreur : "Module not found"
- Vérifiez que `requirements.txt` contient toutes les dépendances
- Vérifiez les logs de build dans Vercel

### Erreur : "404 Not Found" sur les routes API
- Vérifiez que `vercel.json` est correctement configuré
- Vérifiez que les routes dans `vercel.json` correspondent aux routes de votre API

### Les fichiers statiques ne se chargent pas
- Vérifiez que les chemins dans `vercel.json` sont corrects
- Vérifiez que les fichiers existent dans `front-end/html/`

## 📝 Structure du projet

```
.
├── api/
│   └── index.py          # Application Flask pour Vercel
├── back-end/             # Code source du backend (non utilisé par Vercel)
├── front-end/
│   ├── html/             # Fichiers HTML statiques
│   ├── css/              # Fichiers CSS
│   └── main js/          # Fichiers JavaScript
├── vercel.json           # Configuration Vercel
├── requirements.txt      # Dépendances Python
├── package.json          # Configuration Node.js (pour Vercel)
└── .vercelignore         # Fichiers à ignorer lors du déploiement
```

## 🔄 Mises à jour

Pour mettre à jour votre site :

1. **Via Git** (recommandé) :
   - Faites vos modifications
   - Committez et poussez vers votre repository
   - Vercel déploiera automatiquement

2. **Via Vercel CLI** :
   ```bash
   vercel --prod
   ```

## 📚 Ressources

- [Documentation Vercel](https://vercel.com/docs)
- [Flask sur Vercel](https://vercel.com/docs/frameworks/backend/flask)
- [Vercel Postgres](https://vercel.com/docs/storage/vercel-postgres)

## ⚠️ Notes importantes

1. **Base de données** : SQLite ne fonctionne pas sur Vercel. Utilisez PostgreSQL.

2. **Fichiers statiques** : Les fichiers dans `front-end/html/` sont servis comme fichiers statiques.

3. **Variables d'environnement** : Ne commitez jamais vos variables d'environnement dans Git. Utilisez les variables d'environnement Vercel.

4. **Limites Vercel** :
   - Fonctions serverless : 10 secondes timeout (gratuit)
   - Taille maximale : 250MB (non compressé)
   - Bandwidth : Illimité sur le plan gratuit

5. **Initialisation de la base de données** : La base de données est initialisée automatiquement au premier démarrage avec des données par défaut (barbers, services, produits, manager admin).

## 🎉 C'est prêt !

Votre site Brother Barber est maintenant prêt à être déployé sur Vercel !
