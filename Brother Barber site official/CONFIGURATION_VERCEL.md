# ⚙️ Configuration Vercel - Guide Rapide

## 🚀 Étapes de déploiement

### 1️⃣ Créer le projet sur Vercel

1. Va sur https://vercel.com
2. Clique sur **"Add New Project"**
3. Importe ton repository Git (GitHub/GitLab/Bitbucket)
4. **IMPORTANT** : Laisse le **Root Directory** vide ou sur `/` (ne sélectionne PAS `front-end`)

### 2️⃣ Générer les clés secrètes

Exécute cette commande dans un terminal :

```bash
cd "/Users/jassimelghaouti/Documents/Brother Barber site official"
python3 generate_keys.py
```

Ou manuellement :

```bash
python3 -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(32))"
python3 -c "import secrets; print('JWT_SECRET_KEY=' + secrets.token_urlsafe(32))"
```

### 3️⃣ Configurer les variables d'environnement dans Vercel

Dans ton projet Vercel, va dans **Settings → Environment Variables** et ajoute :

#### ✅ OBLIGATOIRES :

**SECRET_KEY**
```
(Colle la clé générée - exemple: xK9mP2qR8vL5nT3wY7zA1bC4dE6fG8hI0jK2lM4nO6pQ8rS0tU2vW4xY6zA)
```

**JWT_SECRET_KEY**
```
(Colle la clé générée - exemple: aB3cD5eF7gH9iJ1kL3mN5oP7qR9sT1uV3wX5yZ7aB9cD1eF3gH5iJ7kL9)
```

**DATABASE_URL**
```
(URL de ta base PostgreSQL - voir étape 4 ci-dessous)
```

#### ⚙️ OPTIONNEL (pour Stripe) :

**STRIPE_PUBLIC_KEY**
```
pk_test_... (si tu veux activer les paiements Stripe)
```

**STRIPE_SECRET_KEY**
```
sk_test_... (si tu veux activer les paiements Stripe)
```

### 4️⃣ Configurer la base de données PostgreSQL

**Option A : Vercel Postgres (RECOMMANDÉ - Gratuit)**

1. Dans ton projet Vercel, va dans l'onglet **"Storage"**
2. Clique sur **"Create Database"** → Choisis **"Postgres"**
3. Donne un nom à ta base (ex: `brother-barber-db`)
4. Clique sur **"Create"**
5. Une fois créée, va dans **"Settings"** de la base
6. Copie la **"Connection String"** (elle ressemble à : `postgresql://...`)
7. Colle cette URL dans la variable `DATABASE_URL` dans **Environment Variables**

**Option B : Base de données externe**

- Utilise Supabase (gratuit) : https://supabase.com
- Ou Railway (gratuit) : https://railway.app
- Ou Neon (gratuit) : https://neon.tech
- Copie l'URL de connexion PostgreSQL et colle-la dans `DATABASE_URL`

### 5️⃣ Déployer

1. Clique sur **"Deploy"** dans Vercel
2. Attends la fin du déploiement (2-3 minutes)
3. Une fois terminé, clique sur le lien de ton site

### 6️⃣ Vérifier que ça fonctionne

✅ **Page d'accueil** : `https://ton-site.vercel.app/`
   - Devrait afficher la page Brother Barber

✅ **API Services** : `https://ton-site.vercel.app/api/services`
   - Devrait retourner du JSON avec la liste des services

✅ **API Barbers** : `https://ton-site.vercel.app/api/barbers`
   - Devrait retourner du JSON avec la liste des barbers

### 7️⃣ Compte admin par défaut

Après le premier déploiement, la base de données est automatiquement initialisée avec :

- **Manager** :
  - Username : `admin`
  - Password : `admin123`
  - ⚠️ **Change ce mot de passe en production !**

- **Barbers** (pour tests) :
  - Username : `karim`, `youssef`, `mehdi`, `omar`
  - Password : `1234` pour tous

---

## 🐛 Résolution de problèmes

### Erreur 404 NOT_FOUND

**Cause** : Le Root Directory est mal configuré

**Solution** :
1. Va dans **Settings → General**
2. Vérifie que **Root Directory** est vide ou `/`
3. Si c'est `front-end`, change-le pour `/`
4. Redéploie

### Erreur "Database connection failed"

**Cause** : `DATABASE_URL` n'est pas configurée ou incorrecte

**Solution** :
1. Vérifie que `DATABASE_URL` est bien dans **Environment Variables**
2. Vérifie que l'URL commence par `postgresql://`
3. Pour Vercel Postgres, utilise la **Connection String** depuis l'onglet Storage

### Erreur "Module not found"

**Cause** : Une dépendance manque dans `requirements.txt`

**Solution** :
1. Vérifie les logs de build dans Vercel
2. Ajoute la dépendance manquante dans `requirements.txt`
3. Redéploie

### Les fichiers CSS/JS ne se chargent pas

**Cause** : Les routes statiques ne sont pas bien configurées

**Solution** :
1. Vérifie que `vercel.json` est à la racine du projet
2. Vérifie que les fichiers existent dans `front-end/html/`
3. Redéploie

---

## 📝 Checklist avant déploiement

- [ ] Repository Git connecté à Vercel
- [ ] Root Directory configuré sur `/` (pas `front-end`)
- [ ] `SECRET_KEY` générée et ajoutée dans Vercel
- [ ] `JWT_SECRET_KEY` générée et ajoutée dans Vercel
- [ ] `DATABASE_URL` configurée (PostgreSQL)
- [ ] `vercel.json` présent à la racine
- [ ] `api/index.py` présent
- [ ] `requirements.txt` présent
- [ ] `package.json` présent

---

## 🎉 C'est prêt !

Une fois toutes ces étapes complétées, ton site Brother Barber sera en ligne sur Vercel !

**Besoin d'aide ?** Vérifie les logs de déploiement dans Vercel pour voir les erreurs exactes.
