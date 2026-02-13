# 🚀 Pousser le code sur GitHub - Guide Rapide

## ⚡ Étapes pour mettre ton code sur GitHub

### ✅ ÉTAPE 1 : Créer un repository sur GitHub

1. Va sur **https://github.com**
2. Clique sur le **"+"** en haut à droite → **"New repository"**
3. Donne un nom (ex: `brother-barber-site`)
4. **Laisse tout vide** (pas de README, pas de .gitignore, pas de licence)
5. Clique sur **"Create repository"**

---

### ✅ ÉTAPE 2 : Copier les commandes

GitHub va te donner des commandes. **IGNORE-les** et utilise celles-ci à la place :

```bash
cd "/Users/jassimelghaouti/Documents/Brother Barber site official"

git branch -M main

git remote add origin https://github.com/TON-USERNAME/TON-REPO.git

git push -u origin main
```

⚠️ **Remplace** :
- `TON-USERNAME` → Ton nom d'utilisateur GitHub
- `TON-REPO` → Le nom du repository que tu viens de créer

---

### ✅ ÉTAPE 3 : Exécuter les commandes

**Option A - Via Terminal (Mac) :**

1. Ouvre **Terminal** (Applications → Utilitaires → Terminal)
2. Copie-colle ces commandes une par une :

```bash
cd "/Users/jassimelghaouti/Documents/Brother Barber site official"
git branch -M main
git remote add origin https://github.com/TON-USERNAME/TON-REPO.git
git push -u origin main
```

3. GitHub va te demander ton **username** et **password**
   - ⚠️ **Attention** : Si tu as activé 2FA, utilise un **Personal Access Token** au lieu du mot de passe
   - Pour créer un token : GitHub → Settings → Developer settings → Personal access tokens → Generate new token

**Option B - Via GitHub Desktop (Plus facile) :**

1. Télécharge **GitHub Desktop** : https://desktop.github.com
2. Installe-le et connecte-toi
3. File → Add Local Repository
4. Sélectionne le dossier `Brother Barber site official`
5. Clique sur **"Publish repository"**
6. Donne un nom et clique sur **"Publish"**

---

### ✅ ÉTAPE 4 : Vérifier

1. Va sur ton repository GitHub
2. Tu devrais voir tous tes fichiers
3. Vérifie que ces fichiers sont présents :
   - ✅ `vercel.json`
   - ✅ `api/index.py`
   - ✅ `requirements.txt`
   - ✅ `package.json`

---

### ✅ ÉTAPE 5 : Connecter à Vercel

1. Va sur **https://vercel.com**
2. Clique sur **"Add New Project"**
3. Clique sur **"Import Git Repository"**
4. Trouve ton repository `brother-barber-site`
5. Clique sur **"Import"**
6. **Root Directory** : Laisse vide ou `/`
7. **Framework Preset** : Other
8. Clique sur **"Deploy"**

---

## 🎉 C'est fait !

Une fois le code sur GitHub, tu pourras le connecter à Vercel !

---

## 🐛 Si tu as des erreurs

### "Repository not found"
→ Vérifie que le nom du repository est correct

### "Authentication failed"
→ Utilise un Personal Access Token au lieu du mot de passe

### "Permission denied"
→ Vérifie que tu es bien connecté à GitHub

---

**Besoin d'aide ? Dis-moi où tu bloques !**
