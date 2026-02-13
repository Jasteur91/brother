# 🚀 Déploiement Brother Barber sur Vercel

## ⚡ Guide Ultra-Rapide (5 minutes)

### Étape 1 : Générer les clés secrètes

```bash
cd "/Users/jassimelghaouti/Documents/Brother Barber site official"
python3 generate_keys.py
```

**OU** copie-colle ces commandes :

```bash
python3 -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(32))"
python3 -c "import secrets; print('JWT_SECRET_KEY=' + secrets.token_urlsafe(32))"
```

### Étape 2 : Créer le projet Vercel

1. Va sur https://vercel.com → **"Add New Project"**
2. Importe ton repository Git
3. **Root Directory** : Laisse vide ou `/` (⚠️ PAS `front-end`)
4. Framework : **Other**

### Étape 3 : Configurer les variables d'environnement

Dans **Settings → Environment Variables**, ajoute :

| Variable | Valeur | Où trouver |
|----------|--------|------------|
| `SECRET_KEY` | (Clé générée à l'étape 1) | Générée avec `generate_keys.py` |
| `JWT_SECRET_KEY` | (Clé générée à l'étape 1) | Générée avec `generate_keys.py` |
| `DATABASE_URL` | `postgresql://...` | Voir étape 4 ci-dessous |

### Étape 4 : Créer la base de données

**Option A : Vercel Postgres (Gratuit et facile)**

1. Dans ton projet Vercel → **Storage** → **Create Database**
2. Choisis **Postgres** → Donne un nom → **Create**
3. Va dans **Settings** de la base → Copie la **Connection String**
4. Colle-la dans `DATABASE_URL`

**Option B : Base externe (Supabase/Railway/Neon)**

- Crée un compte gratuit sur https://supabase.com
- Crée une nouvelle base de données
- Copie l'URL de connexion PostgreSQL
- Colle-la dans `DATABASE_URL`

### Étape 5 : Déployer

Clique sur **"Deploy"** et attends 2-3 minutes ! 🎉

---

## ✅ Vérification

Une fois déployé, teste :

- ✅ Page d'accueil : `https://ton-site.vercel.app/`
- ✅ API Services : `https://ton-site.vercel.app/api/services`
- ✅ API Barbers : `https://ton-site.vercel.app/api/barbers`

---

## 🔑 Comptes par défaut

Après le premier déploiement :

**Manager (Admin)** :
- Username : `admin`
- Password : `admin123`

**Barbers (Tests)** :
- Username : `karim`, `youssef`, `mehdi`, `omar`
- Password : `1234` (pour tous)

⚠️ **Change ces mots de passe en production !**

---

## 🐛 Problèmes courants

### 404 NOT_FOUND
→ Vérifie que **Root Directory** est `/` et pas `front-end`

### Database connection failed
→ Vérifie que `DATABASE_URL` est bien configurée et commence par `postgresql://`

### Module not found
→ Vérifie les logs de build dans Vercel

---

## 📚 Documentation complète

Pour plus de détails, consulte :
- `CONFIGURATION_VERCEL.md` - Guide détaillé
- `VERCEL_DEPLOY.md` - Documentation technique

---

**C'est tout ! Ton site sera en ligne en quelques minutes ! 🎉**
