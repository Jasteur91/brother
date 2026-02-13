# 💈 Brother Barber Creil - Premium American Barbershop

Site web complet pour un salon de coiffure avec système de réservation, paiement en ligne, et gestion des clients/barbers.

![Brother Barber](https://images.unsplash.com/photo-1503951914875-452162b0f3f1?w=800)

---

## 🚀 Fonctionnalités

### 🌐 Site Web
- Design American Barbershop avec animations 3D (Three.js)
- Barber poles animés
- Effets de parallaxe et animations au scroll
- Responsive design (mobile/tablette/desktop)

### 📅 Système de Réservation
- Choix du barber
- Sélection du service
- Créneaux horaires (10h - 21h)
- Blocage automatique des créneaux passés
- Paiement en ligne avec formulaire carte bancaire
- Paiement sur place (validé par le barber)
- Confirmation instantanée

### 🛒 Boutique de Produits
- Durag, crème bouclante, brosse wave, etc.
- Panier persistant (localStorage)
- Filtres par catégorie
- Réservation de produits avec le RDV
- Récupération lors de la visite

### 👤 Espace Client
- Inscription / Connexion
- Réservation depuis le dashboard
- Historique des RDV
- Programme de fidélité (10 visites = 1 coupe gratuite)
- Annulation de RDV

### ✂️ Espace Barber
- Dashboard complet avec statistiques
- Liste des clients du jour
- Planning de la semaine
- Validation des paiements sur place
- Marquer les RDV comme terminés
- Annuler/refuser un client
- Graphiques de performance

### 👑 Espace Gérant
- Dashboard analytique complet
- Vue d'ensemble du CA (jour/semaine/mois)
- Statistiques par barber
- Gestion des rendez-vous
- Suivi des remboursements
- Graphiques interactifs (Chart.js)
- Gestion des produits

---

## 📁 Structure du Projet

```
brother-barber-creil/
├── index.html              # Page d'accueil principale
├── services.html           # Page des services
├── boutique.html           # Boutique de produits
├── barbers.html            # Présentation des barbers
├── contact.html            # Page de contact
├── reservation.html        # Page de réservation
├── README.md               # Documentation
├── docker-compose.yml      # Configuration Docker
├── nginx.conf              # Configuration Nginx
│
└── backend/
    ├── app.py              # Application Flask principale
    ├── requirements.txt    # Dépendances Python
    ├── Dockerfile          # Image Docker
    └── .env.example        # Variables d'environnement
```

---

## 🛠️ Installation

### Option 1: Version Standalone (Sans Backend)

Ouvrez simplement `index.html` dans un navigateur. Toutes les données sont stockées en localStorage.

```bash
# Cloner le projet
git clone https://github.com/votre-repo/brother-barber-creil.git
cd brother-barber-creil

# Ouvrir dans le navigateur
open index.html  # macOS
xdg-open index.html  # Linux
start index.html  # Windows
```

### Option 2: Avec Backend Flask

```bash
# Cloner le projet
git clone https://github.com/votre-repo/brother-barber-creil.git
cd brother-barber-creil/backend

# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt

# Copier le fichier d'environnement
cp .env.example .env

# Lancer l'application
python app.py
```

Le serveur sera accessible sur `http://localhost:5000`

### Option 3: Avec Docker

```bash
# Cloner le projet
git clone https://github.com/votre-repo/brother-barber-creil.git
cd brother-barber-creil

# Lancer avec Docker Compose
docker-compose up -d

# Voir les logs
docker-compose logs -f

# Arrêter
docker-compose down
```

L'application sera accessible sur:
- Site web: `http://localhost`
- API: `http://localhost:5000`
- Base de données PostgreSQL: `localhost:5432`

---

## 🔐 Identifiants de Connexion

### Client
Créez un compte via le formulaire d'inscription avec:
- Email
- Mot de passe
- Prénom, Nom, Téléphone

### Barbers

| Nom | Identifiant | Mot de passe |
|-----|-------------|--------------|
| Karim | karim | 1234 |
| Youssef | youssef | 1234 |
| Mehdi | mehdi | 1234 |
| Omar | omar | 1234 |

### Gérant

| Identifiant | Mot de passe |
|-------------|--------------|
| admin | admin123 |

---

## 💳 Système de Paiement

### Paiement en Ligne
- Formulaire de carte bancaire simulé
- Validation immédiate
- Statut "PAYÉ" visible partout

### Paiement sur Place
- Client choisit "Payer sur place"
- Statut "EN ATTENTE" jusqu'à validation
- **Seul le barber** peut valider le paiement
- Le gérant ne peut PAS valider les paiements

### Remboursements
- Si annulation d'un paiement en ligne
- Demande de remboursement créée
- Le gérant marque le remboursement comme effectué

---

## 📱 Responsive Design

Le site est optimisé pour:
- 📱 Mobile (320px - 480px)
- 📱 Grand mobile (480px - 768px)
- 📱 Tablette (768px - 1024px)
- 💻 Desktop (1024px+)

---

## 🎨 Technologies Utilisées

### Frontend
- HTML5 / CSS3
- JavaScript ES6+
- Tailwind CSS (CDN)
- Three.js (animations 3D)
- Chart.js (graphiques)
- Google Fonts (Bebas Neue, Oswald, Roboto)

### Backend
- Python 3.11+
- Flask 2.3
- Flask-SQLAlchemy
- Flask-JWT-Extended
- Flask-CORS
- SQLite (dev) / PostgreSQL (prod)
- Gunicorn (production server)

### Infrastructure
- Docker & Docker Compose
- Nginx (reverse proxy)
- PostgreSQL 15

---

## 📊 API Endpoints

### Authentification
```
POST /api/auth/register          # Inscription client
POST /api/auth/login/client      # Connexion client
POST /api/auth/login/barber      # Connexion barber
POST /api/auth/login/manager     # Connexion gérant
```

### Services
```
GET  /api/services               # Liste des services
GET  /api/services/:id           # Détails d'un service
```

### Produits
```
GET  /api/products               # Liste des produits
GET  /api/products?category=xxx  # Filtrer par catégorie
GET  /api/products/:id           # Détails d'un produit
```

### Barbers
```
GET  /api/barbers                # Liste des barbers
GET  /api/barbers/:id            # Détails d'un barber
```

### Rendez-vous
```
GET  /api/appointments                    # Mes RDV (authentifié)
POST /api/appointments                    # Créer un RDV
PUT  /api/appointments/:id/cancel         # Annuler un RDV
PUT  /api/appointments/:id/complete       # Terminer un RDV (barber)
PUT  /api/appointments/:id/validate-payment   # Valider paiement (barber)
PUT  /api/appointments/:id/refund         # Marquer remboursé (gérant)
GET  /api/appointments/available-slots    # Créneaux disponibles
```

### Statistiques
```
GET  /api/stats/dashboard        # Stats gérant
GET  /api/stats/barber/:id       # Stats barber
```

---

## 🚀 Déploiement

### Heroku

```bash
# Installer Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Connexion
heroku login

# Créer l'application
heroku create brother-barber-creil

# Configurer les variables
heroku config:set SECRET_KEY=your-secret-key
heroku config:set JWT_SECRET_KEY=your-jwt-secret

# Ajouter PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Déployer
git push heroku main

# Ouvrir
heroku open
```

### Render

1. Connectez votre repo GitHub sur [render.com](https://render.com)
2. Créez un "Web Service" pour le backend
3. Créez un "Static Site" pour le frontend
4. Configurez les variables d'environnement

### VPS (DigitalOcean, AWS, etc.)

```bash
# Sur le serveur
git clone https://github.com/votre-repo/brother-barber-creil.git
cd brother-barber-creil

# Configurer les variables
cp backend/.env.example backend/.env
nano backend/.env

# Lancer avec Docker
docker-compose up -d

# Configurer SSL avec Certbot
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d brother-barber.com -d www.brother-barber.com
```

---

## 🔧 Configuration Production

### Variables d'Environnement

```env
# Flask
FLASK_ENV=production
SECRET_KEY=votre-cle-secrete-tres-longue-et-aleatoire
JWT_SECRET_KEY=votre-jwt-secret-tres-long

# Database
DATABASE_URL=postgresql://user:password@host:5432/brother_barber

# Stripe (optionnel - pour vrais paiements)
STRIPE_PUBLIC_KEY=pk_live_xxx
STRIPE_SECRET_KEY=sk_live_xxx

# Email (optionnel - pour notifications)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USERNAME=contact@brother-barber.com
MAIL_PASSWORD=app-password
```

---

## 📄 Licence

MIT License - Libre d'utilisation et modification

---

## 👨‍💻 Auteur

**Brother Barber Creil** - Premium American Barbershop

📍 123 Rue du Style, 60100 Creil, France  
📞 03 44 XX XX XX  
📧 contact@brotherbarber-creil.fr

---

<div align="center">

💈 **BROTHER BARBER CREIL** 💈

*The Art of Men's Grooming*

⭐ Si ce projet vous plaît, n'hésitez pas à lui donner une étoile! ⭐

</div>
