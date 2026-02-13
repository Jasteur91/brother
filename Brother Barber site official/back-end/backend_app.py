# =============================================
# BROTHER BARBER CREIL - BACKEND APPLICATION
# Flask API Server
# =============================================

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
from functools import wraps
from dotenv import load_dotenv
import os

# =============================================
# CHARGEMENT DES VARIABLES D'ENVIRONNEMENT
# =============================================

load_dotenv()  # Charge les variables définies dans le fichier .env (voir backend_.env.example)

# =============================================
# APP CONFIGURATION
# =============================================

app = Flask(__name__, static_folder='../static', static_url_path='')
CORS(app, origins=['*'], supports_credentials=True)

# Configuration principale de l’API
#
# 👉 POINT D’INTÉGRATION BASE DE DONNÉES :
#    - variable d’environnement : DATABASE_URL (voir backend_.env.example)
#    - exemple SQLite (dev) : sqlite:///brother_barber.db
#    - exemple PostgreSQL (prod) : postgresql://user:password@host:5432/brother_barber
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'brother-barber-secret-key-2024')
app.config['JWT_SECRET_KEY'] = os.environ.get('JWT_SECRET_KEY', 'jwt-secret-key-2024')
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=7)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///brother_barber.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# 👉 POINT D’INTÉGRATION STRIPE (CONFIGURATION GÉNÉRALE)
#    - STRIPE_PUBLIC_KEY et STRIPE_SECRET_KEY sont définis dans backend_.env.example
#    - stripe.api_key est initialisé uniquement si une clé secrète est présente
import stripe  # stripe est déclaré dans backend_requirements.txt

STRIPE_PUBLIC_KEY = os.environ.get('STRIPE_PUBLIC_KEY')
STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY')

if STRIPE_SECRET_KEY:
    stripe.api_key = STRIPE_SECRET_KEY

# Initialisation des extensions
db = SQLAlchemy(app)
jwt = JWTManager(app)

# =============================================
# DATABASE MODELS
# =============================================

class Client(db.Model):
    __tablename__ = 'clients'
    id = db.Column(db.Integer, primary_key=True)
    firstname = db.Column(db.String(100), nullable=False)
    lastname = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    visits = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    appointments = db.relationship('Appointment', backref='client', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'firstname': self.firstname,
            'lastname': self.lastname,
            'email': self.email,
            'phone': self.phone,
            'visits': self.visits,
            'createdAt': self.created_at.isoformat()
        }
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Barber(db.Model):
    __tablename__ = 'barbers'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    specialty = db.Column(db.String(100))
    rating = db.Column(db.Float, default=5.0)
    clients_count = db.Column(db.Integer, default=0)
    image = db.Column(db.String(500))
    
    appointments = db.relationship('Appointment', backref='barber', lazy=True)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'username': self.username,
            'specialty': self.specialty,
            'rating': self.rating,
            'clients': self.clients_count,
            'image': self.image
        }
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Service(db.Model):
    __tablename__ = 'services'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    duration = db.Column(db.Integer, nullable=False)  # in minutes
    description = db.Column(db.Text)
    icon = db.Column(db.String(50))
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'price': self.price,
            'duration': self.duration,
            'description': self.description,
            'icon': self.icon
        }


class Product(db.Model):
    __tablename__ = 'products'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)
    image = db.Column(db.String(500))
    category = db.Column(db.String(50))
    badge = db.Column(db.String(50))
    stock = db.Column(db.Integer, default=100)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'price': self.price,
            'description': self.description,
            'image': self.image,
            'category': self.category,
            'badge': self.badge,
            'stock': self.stock
        }


class Appointment(db.Model):
    __tablename__ = 'appointments'
    id = db.Column(db.Integer, primary_key=True)
    client_id = db.Column(db.Integer, db.ForeignKey('clients.id'), nullable=True)
    barber_id = db.Column(db.Integer, db.ForeignKey('barbers.id'), nullable=False)
    service_id = db.Column(db.Integer, db.ForeignKey('services.id'), nullable=False)
    
    # Guest info (for non-registered clients)
    guest_name = db.Column(db.String(200))
    guest_email = db.Column(db.String(120))
    guest_phone = db.Column(db.String(20))
    
    date = db.Column(db.Date, nullable=False)
    time = db.Column(db.String(10), nullable=False)
    
    status = db.Column(db.String(20), default='confirmed')  # confirmed, completed, cancelled, refused
    payment_method = db.Column(db.String(20), default='onsite')  # online, onsite
    payment_status = db.Column(db.String(20), default='pending')  # pending, paid
    payment_validated_by = db.Column(db.String(100))
    payment_validated_at = db.Column(db.DateTime)
    
    products = db.Column(db.Text)  # JSON string of products
    
    cancelled_by = db.Column(db.String(50))
    cancelled_by_name = db.Column(db.String(100))
    cancelled_at = db.Column(db.DateTime)
    
    refund_pending = db.Column(db.Boolean, default=False)
    refund_completed = db.Column(db.Boolean, default=False)
    refund_completed_at = db.Column(db.DateTime)
    
    completed_at = db.Column(db.DateTime)
    completed_by = db.Column(db.String(100))
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    service = db.relationship('Service', backref='appointments')
    
    def to_dict(self):
        import json
        
        # Get client name
        client_name = self.guest_name
        client_email = self.guest_email
        client_phone = self.guest_phone
        
        if self.client_id and self.client:
            client_name = f"{self.client.firstname} {self.client.lastname}"
            client_email = self.client.email
            client_phone = self.client.phone
        
        return {
            'id': self.id,
            'clientId': self.client_id,
            'clientName': client_name,
            'clientEmail': client_email,
            'clientPhone': client_phone,
            'barberId': self.barber_id,
            'barberName': self.barber.name if self.barber else None,
            'serviceId': self.service_id,
            'serviceName': self.service.name if self.service else None,
            'servicePrice': self.service.price if self.service else 0,
            'date': self.date.isoformat() if self.date else None,
            'time': self.time,
            'status': self.status,
            'paymentMethod': self.payment_method,
            'paymentStatus': self.payment_status,
            'paymentValidatedBy': self.payment_validated_by,
            'products': json.loads(self.products) if self.products else [],
            'cancelledBy': self.cancelled_by,
            'cancelledByName': self.cancelled_by_name,
            'cancelledAt': self.cancelled_at.isoformat() if self.cancelled_at else None,
            'refundPending': self.refund_pending,
            'refundCompleted': self.refund_completed,
            'completedAt': self.completed_at.isoformat() if self.completed_at else None,
            'completedBy': self.completed_by,
            'createdAt': self.created_at.isoformat()
        }


class Manager(db.Model):
    __tablename__ = 'managers'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


# =============================================
# INITIALIZE DATABASE
# =============================================

def init_db():
    """Initialize database with default data"""
    db.create_all()
    
    # Check if already initialized
    if Barber.query.first():
        return
    
    # Add barbers
    barbers_data = [
        {'name': 'Karim', 'username': 'karim', 'password': '1234', 'specialty': 'Dégradés', 'rating': 4.9, 'clients_count': 1250, 'image': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=300'},
        {'name': 'Youssef', 'username': 'youssef', 'password': '1234', 'specialty': 'Barbe', 'rating': 4.8, 'clients_count': 980, 'image': 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=300'},
        {'name': 'Mehdi', 'username': 'mehdi', 'password': '1234', 'specialty': 'Classique', 'rating': 4.7, 'clients_count': 850, 'image': 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=300'},
        {'name': 'Omar', 'username': 'omar', 'password': '1234', 'specialty': 'Coloration', 'rating': 4.9, 'clients_count': 1100, 'image': 'https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?w=300'}
    ]
    
    for data in barbers_data:
        barber = Barber(
            name=data['name'],
            username=data['username'],
            specialty=data['specialty'],
            rating=data['rating'],
            clients_count=data['clients_count'],
            image=data['image']
        )
        barber.set_password(data['password'])
        db.session.add(barber)
    
    # Add services
    services_data = [
        {'name': 'Coupe Classique', 'price': 15, 'duration': 30, 'description': 'Coupe traditionnelle aux ciseaux', 'icon': '✂️'},
        {'name': 'Coupe + Barbe', 'price': 25, 'duration': 45, 'description': 'Coupe complète avec taille de barbe', 'icon': '💈'},
        {'name': 'Dégradé Américain', 'price': 20, 'duration': 40, 'description': 'Fade parfait style US', 'icon': '🔥'},
        {'name': 'Taille de Barbe', 'price': 12, 'duration': 20, 'description': 'Sculpture et entretien de barbe', 'icon': '🧔'},
        {'name': 'Rasage Traditionnel', 'price': 18, 'duration': 30, 'description': 'Rasage au coupe-chou', 'icon': '🪒'},
        {'name': 'Coloration', 'price': 35, 'duration': 60, 'description': 'Coloration professionnelle', 'icon': '🎨'},
        {'name': 'Traitement Capillaire', 'price': 25, 'duration': 45, 'description': 'Soin profond et massage', 'icon': '💆'},
        {'name': 'Pack VIP', 'price': 50, 'duration': 90, 'description': 'Coupe + Barbe + Soin + Massage', 'icon': '👑'}
    ]
    
    for data in services_data:
        service = Service(**data)
        db.session.add(service)
    
    # Add products
    products_data = [
        {'name': 'Durag Satin', 'price': 12, 'category': 'accessoires', 'image': 'https://images.unsplash.com/photo-1622470953794-aa9c70b0fb9d?w=300', 'description': 'Durag premium en satin', 'badge': 'POPULAIRE'},
        {'name': 'Crème Bouclante', 'price': 18, 'category': 'cheveux', 'image': 'https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b?w=300', 'description': 'Pour des boucles définies'},
        {'name': 'Brosse Wave', 'price': 15, 'category': 'accessoires', 'image': 'https://images.unsplash.com/photo-1590159763121-7c9fd312190d?w=300', 'description': 'Brosse pour waves parfaites'},
        {'name': 'Huile à Barbe', 'price': 22, 'category': 'barbe', 'image': 'https://images.unsplash.com/photo-1626808642875-0aa545482dfb?w=300', 'description': 'Huile nourrissante premium', 'badge': 'BEST SELLER'},
        {'name': 'Cire Coiffante', 'price': 14, 'category': 'cheveux', 'image': 'https://images.unsplash.com/photo-1597854710229-e4b55c2c9f2c?w=300', 'description': 'Tenue forte, finition mate'},
        {'name': 'Shampoing Pro', 'price': 16, 'category': 'cheveux', 'image': 'https://images.unsplash.com/photo-1556227702-d1e4e7b5c232?w=300', 'description': 'Shampoing professionnel'},
        {'name': 'Après-Rasage', 'price': 20, 'category': 'barbe', 'image': 'https://images.unsplash.com/photo-1621607512214-68297480165e?w=300', 'description': 'Soin apaisant après rasage'},
        {'name': 'Peigne Carbone', 'price': 8, 'category': 'accessoires', 'image': 'https://images.unsplash.com/photo-1590159763121-7c9fd312190d?w=300', 'description': 'Peigne antistatique', 'badge': 'PROMO'}
    ]
    
    for data in products_data:
        product = Product(**data)
        db.session.add(product)
    
    # Add manager
    manager = Manager(username='admin')
    manager.set_password('admin123')
    db.session.add(manager)
    
    db.session.commit()
    print("Database initialized with default data!")


# =============================================
# API ROUTES - AUTHENTICATION
# =============================================

@app.route('/api/auth/register', methods=['POST'])
def register_client():
    """Register a new client"""
    data = request.get_json()
    
    if Client.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already registered'}), 400
    
    client = Client(
        firstname=data['firstname'],
        lastname=data['lastname'],
        email=data['email'],
        phone=data['phone']
    )
    client.set_password(data['password'])
    
    db.session.add(client)
    db.session.commit()
    
    token = create_access_token(identity={'id': client.id, 'type': 'client'})
    
    return jsonify({
        'token': token,
        'user': client.to_dict(),
        'type': 'client'
    }), 201


@app.route('/api/auth/login/client', methods=['POST'])
def login_client():
    """Login client"""
    data = request.get_json()
    
    client = Client.query.filter_by(email=data['email']).first()
    
    if not client or not client.check_password(data['password']):
        return jsonify({'error': 'Invalid email or password'}), 401
    
    token = create_access_token(identity={'id': client.id, 'type': 'client'})
    
    return jsonify({
        'token': token,
        'user': client.to_dict(),
        'type': 'client'
    })


@app.route('/api/auth/login/barber', methods=['POST'])
def login_barber():
    """Login barber"""
    data = request.get_json()
    
    barber = Barber.query.filter_by(username=data['username']).first()
    
    if not barber or not barber.check_password(data['password']):
        return jsonify({'error': 'Invalid username or password'}), 401
    
    token = create_access_token(identity={'id': barber.id, 'type': 'barber'})
    
    return jsonify({
        'token': token,
        'user': barber.to_dict(),
        'type': 'barber'
    })


@app.route('/api/auth/login/manager', methods=['POST'])
def login_manager():
    """Login manager"""
    data = request.get_json()
    
    manager = Manager.query.filter_by(username=data['username']).first()
    
    if not manager or not manager.check_password(data['password']):
        return jsonify({'error': 'Invalid username or password'}), 401
    
    token = create_access_token(identity={'id': manager.id, 'type': 'manager'})
    
    return jsonify({
        'token': token,
        'user': {'username': manager.username},
        'type': 'manager'
    })


# =============================================
# API ROUTES - SERVICES
# =============================================

@app.route('/api/services', methods=['GET'])
def get_services():
    """Get all services"""
    services = Service.query.all()
    return jsonify([s.to_dict() for s in services])


@app.route('/api/services/<int:id>', methods=['GET'])
def get_service(id):
    """Get service by ID"""
    service = Service.query.get_or_404(id)
    return jsonify(service.to_dict())


# =============================================
# API ROUTES - PRODUCTS
# =============================================

@app.route('/api/products', methods=['GET'])
def get_products():
    """Get all products"""
    category = request.args.get('category')
    
    if category and category != 'all':
        products = Product.query.filter_by(category=category).all()
    else:
        products = Product.query.all()
    
    return jsonify([p.to_dict() for p in products])


@app.route('/api/products/<int:id>', methods=['GET'])
def get_product(id):
    """Get product by ID"""
    product = Product.query.get_or_404(id)
    return jsonify(product.to_dict())


# =============================================
# API ROUTES - BARBERS
# =============================================

@app.route('/api/barbers', methods=['GET'])
def get_barbers():
    """Get all barbers"""
    barbers = Barber.query.all()
    return jsonify([b.to_dict() for b in barbers])


@app.route('/api/barbers/<int:id>', methods=['GET'])
def get_barber(id):
    """Get barber by ID"""
    barber = Barber.query.get_or_404(id)
    return jsonify(barber.to_dict())


# =============================================
# API ROUTES - APPOINTMENTS
# =============================================

@app.route('/api/appointments', methods=['GET'])
@jwt_required()
def get_appointments():
    """Get appointments based on user type"""
    import json
    identity = get_jwt_identity()
    
    if identity['type'] == 'client':
        appointments = Appointment.query.filter_by(client_id=identity['id']).order_by(Appointment.date.desc()).all()
    elif identity['type'] == 'barber':
        appointments = Appointment.query.filter_by(barber_id=identity['id']).order_by(Appointment.date.desc()).all()
    else:  # manager
        appointments = Appointment.query.order_by(Appointment.date.desc()).all()
    
    return jsonify([a.to_dict() for a in appointments])


@app.route('/api/appointments', methods=['POST'])
def create_appointment():
    """Create a new appointment"""
    import json
    data = request.get_json()
    
    # Check if slot is available
    existing = Appointment.query.filter_by(
        barber_id=data['barberId'],
        date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
        time=data['time']
    ).filter(Appointment.status.notin_(['cancelled', 'refused'])).first()
    
    if existing:
        return jsonify({'error': 'This time slot is already booked'}), 400
    
    appointment = Appointment(
        client_id=data.get('clientId'),
        barber_id=data['barberId'],
        service_id=data['serviceId'],
        guest_name=data.get('clientName'),
        guest_email=data.get('clientEmail'),
        guest_phone=data.get('clientPhone'),
        date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
        time=data['time'],
        payment_method=data.get('paymentMethod', 'onsite'),
        payment_status='paid' if data.get('paymentMethod') == 'online' else 'pending',
        payment_validated_by='online' if data.get('paymentMethod') == 'online' else None,
        products=json.dumps(data.get('products', []))
    )
    
    db.session.add(appointment)
    
    # Update client visits if logged in
    if data.get('clientId'):
        client = Client.query.get(data['clientId'])
        if client:
            client.visits += 1
    
    # Update barber clients count
    barber = Barber.query.get(data['barberId'])
    if barber:
        barber.clients_count += 1
    
    db.session.commit()
    
    return jsonify(appointment.to_dict()), 201


# =============================================
# API ROUTES - PAIEMENTS (STRIPE)
# =============================================

@app.route('/api/payments/create-checkout-session', methods=['POST'])
def create_checkout_session():
    """
    Crée une session Stripe Checkout pour un rendez-vous ou un panier produits.
    
    👉 POINT D’INTÉGRATION STRIPE :
       - Adapter la logique de montant / items à votre front-end.
       - Lier la session Stripe à un Appointment (champ payment_method='online', payment_status='paid' dans un webhook).
    """
    if not STRIPE_SECRET_KEY:
        # Stripe n’est pas configuré côté serveur : on renvoie une erreur claire
        return jsonify({'error': 'Stripe n\'est pas configuré sur le serveur (STRIPE_SECRET_KEY manquant).'}), 500

    payload = request.get_json() or {}

    # Exemple très simple : un seul "item" avec montant envoyé par le front
    # Le front peut envoyer : { "amount": 2500, "currency": "eur", "description": "Coupe + Barbe" }
    amount = payload.get('amount')          # montant en centimes
    currency = payload.get('currency', 'eur')
    description = payload.get('description', 'Paiement Brother Barber')

    if not amount:
        return jsonify({'error': 'amount (en centimes) est requis pour créer une session Stripe.'}), 400

    try:
        session = stripe.checkout.Session.create(
            mode='payment',
            line_items=[
                {
                    'price_data': {
                        'currency': currency,
                        'product_data': {'name': description},
                        'unit_amount': int(amount),
                    },
                    'quantity': 1,
                }
            ],
            # 👉 À ADAPTER avec les URLs de ton front (succès / annulation)
            success_url=payload.get('successUrl', 'https://example.com/success'),
            cancel_url=payload.get('cancelUrl', 'https://example.com/cancel'),
        )
    except Exception as e:
        return jsonify({'error': str(e)}), 500

    return jsonify({'id': session.id, 'url': session.url})


@app.route('/api/payments/webhook', methods=['POST'])
def stripe_webhook():
    """
    Webhook Stripe pour synchroniser les paiements avec la base de données.

    👉 POINT D’INTÉGRATION STRIPE AVANCÉ :
       - Récupérer l’événement Stripe (event['type'], event['data']...).
       - Quand un paiement est confirmé (ex: checkout.session.completed),
         mettre à jour l’Appointment concerné :
           * payment_method = 'online'
           * payment_status = 'paid'
           * payment_validated_by = 'stripe'
           * refund_pending / refund_completed pour les remboursements.
    """
    # NOTE : pour un vrai webhook, il faut vérifier la signature Stripe avec
    # STRIPE_WEBHOOK_SECRET (à ajouter dans backend_.env.example) et utiliser :
    # stripe.Webhook.construct_event(payload, sig_header, endpoint_secret)
    return jsonify({'status': 'ok', 'message': 'Webhook Stripe à implémenter selon vos besoins.'}), 200


@app.route('/api/appointments/<int:id>/cancel', methods=['PUT'])
@jwt_required()
def cancel_appointment(id):
    """Cancel an appointment"""
    identity = get_jwt_identity()
    appointment = Appointment.query.get_or_404(id)
    
    # Check permission
    if identity['type'] == 'client' and appointment.client_id != identity['id']:
        return jsonify({'error': 'Unauthorized'}), 403
    
    appointment.status = 'cancelled'
    appointment.cancelled_by = identity['type']
    appointment.cancelled_at = datetime.utcnow()
    
    if identity['type'] == 'barber':
        barber = Barber.query.get(identity['id'])
        appointment.cancelled_by_name = barber.name if barber else None
    
    # Mark for refund if online payment was made
    if appointment.payment_method == 'online' and appointment.payment_status == 'paid':
        appointment.refund_pending = True
    
    db.session.commit()
    
    return jsonify(appointment.to_dict())


@app.route('/api/appointments/<int:id>/complete', methods=['PUT'])
@jwt_required()
def complete_appointment(id):
    """Mark appointment as completed"""
    identity = get_jwt_identity()
    
    if identity['type'] != 'barber':
        return jsonify({'error': 'Only barbers can complete appointments'}), 403
    
    appointment = Appointment.query.get_or_404(id)
    
    if appointment.barber_id != identity['id']:
        return jsonify({'error': 'Unauthorized'}), 403
    
    if appointment.payment_status != 'paid':
        return jsonify({'error': 'Payment must be validated first'}), 400
    
    appointment.status = 'completed'
    appointment.completed_at = datetime.utcnow()
    
    barber = Barber.query.get(identity['id'])
    appointment.completed_by = barber.name if barber else None
    
    db.session.commit()
    
    return jsonify(appointment.to_dict())


@app.route('/api/appointments/<int:id>/validate-payment', methods=['PUT'])
@jwt_required()
def validate_payment(id):
    """Validate on-site payment (barber only)"""
    identity = get_jwt_identity()
    
    if identity['type'] != 'barber':
        return jsonify({'error': 'Only barbers can validate on-site payments'}), 403
    
    appointment = Appointment.query.get_or_404(id)
    
    if appointment.barber_id != identity['id']:
        return jsonify({'error': 'Unauthorized'}), 403
    
    appointment.payment_status = 'paid'
    appointment.payment_validated_at = datetime.utcnow()
    
    barber = Barber.query.get(identity['id'])
    appointment.payment_validated_by = barber.name if barber else 'barber'
    
    db.session.commit()
    
    return jsonify(appointment.to_dict())


@app.route('/api/appointments/<int:id>/refund', methods=['PUT'])
@jwt_required()
def mark_refund_complete(id):
    """Mark refund as completed (manager only)"""
    identity = get_jwt_identity()
    
    if identity['type'] != 'manager':
        return jsonify({'error': 'Only managers can mark refunds as complete'}), 403
    
    appointment = Appointment.query.get_or_404(id)
    
    appointment.refund_pending = False
    appointment.refund_completed = True
    appointment.refund_completed_at = datetime.utcnow()
    
    db.session.commit()
    
    return jsonify(appointment.to_dict())


@app.route('/api/appointments/available-slots', methods=['GET'])
def get_available_slots():
    """Get available time slots for a barber on a date"""
    barber_id = request.args.get('barberId', type=int)
    date_str = request.args.get('date')
    
    if not barber_id or not date_str:
        return jsonify({'error': 'barberId and date required'}), 400
    
    date = datetime.strptime(date_str, '%Y-%m-%d').date()
    
    # Get booked slots
    booked = Appointment.query.filter_by(
        barber_id=barber_id,
        date=date
    ).filter(Appointment.status.notin_(['cancelled', 'refused'])).all()
    
    booked_times = [a.time for a in booked]
    
    # Generate all slots
    all_slots = []
    for h in range(10, 21):
        all_slots.append(f"{h}:00")
        all_slots.append(f"{h}:30")
    
    # Check if date is today and filter past slots
    now = datetime.now()
    if date == now.date():
        available_slots = []
        for slot in all_slots:
            hours, minutes = map(int, slot.split(':'))
            if hours > now.hour or (hours == now.hour and minutes > now.minute):
                if slot not in booked_times:
                    available_slots.append(slot)
    else:
        available_slots = [s for s in all_slots if s not in booked_times]
    
    return jsonify({
        'date': date_str,
        'barberId': barber_id,
        'availableSlots': available_slots,
        'bookedSlots': booked_times
    })


# =============================================
# API ROUTES - STATISTICS
# =============================================

@app.route('/api/stats/dashboard', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    """Get dashboard statistics for manager"""
    identity = get_jwt_identity()
    
    if identity['type'] != 'manager':
        return jsonify({'error': 'Unauthorized'}), 403
    
    today = datetime.now().date()
    this_month_start = today.replace(day=1)
    
    # Get all appointments
    all_appointments = Appointment.query.all()
    
    # Today's stats
    today_appointments = [a for a in all_appointments if a.date == today and a.status not in ['cancelled', 'refused']]
    today_revenue = sum(a.service.price for a in today_appointments if a.payment_status == 'paid')
    
    # Month's stats
    month_appointments = [a for a in all_appointments if a.date and a.date >= this_month_start and a.status not in ['cancelled', 'refused']]
    month_revenue = sum(a.service.price for a in month_appointments if a.payment_status == 'paid')
    
    # Products revenue
    import json
    products_revenue = 0
    for a in month_appointments:
        if a.products and a.payment_status == 'paid':
            products = json.loads(a.products)
            products_revenue += sum(p.get('price', 0) * p.get('quantity', 1) for p in products)
    
    # Clients count
    total_clients = Client.query.count()
    new_clients_month = Client.query.filter(Client.created_at >= this_month_start).count()
    
    # Barber stats
    barber_stats = []
    for barber in Barber.query.all():
        barber_apts = [a for a in month_appointments if a.barber_id == barber.id]
        barber_revenue = sum(a.service.price for a in barber_apts if a.payment_status == 'paid')
        barber_stats.append({
            'barber': barber.to_dict(),
            'appointments': len(barber_apts),
            'revenue': barber_revenue
        })
    
    # Service stats
    service_stats = {}
    for a in month_appointments:
        service_name = a.service.name if a.service else 'Unknown'
        if service_name not in service_stats:
            service_stats[service_name] = 0
        service_stats[service_name] += 1
    
    return jsonify({
        'today': {
            'appointments': len(today_appointments),
            'revenue': today_revenue,
            'pendingPayments': len([a for a in today_appointments if a.payment_status == 'pending'])
        },
        'month': {
            'appointments': len(month_appointments),
            'revenue': month_revenue,
            'productsRevenue': products_revenue,
            'totalRevenue': month_revenue + products_revenue
        },
        'clients': {
            'total': total_clients,
            'newThisMonth': new_clients_month
        },
        'barbers': barber_stats,
        'services': service_stats,
        'refundsPending': Appointment.query.filter_by(refund_pending=True).count()
    })


@app.route('/api/stats/barber/<int:id>', methods=['GET'])
@jwt_required()
def get_barber_stats(id):
    """Get statistics for a specific barber"""
    identity = get_jwt_identity()
    
    if identity['type'] == 'barber' and identity['id'] != id:
        return jsonify({'error': 'Unauthorized'}), 403
    
    barber = Barber.query.get_or_404(id)
    today = datetime.now().date()
    this_month_start = today.replace(day=1)
    
    appointments = Appointment.query.filter_by(barber_id=id).all()
    
    today_apts = [a for a in appointments if a.date == today and a.status not in ['cancelled', 'refused']]
    month_apts = [a for a in appointments if a.date and a.date >= this_month_start and a.status not in ['cancelled', 'refused']]
    
    today_revenue = sum(a.service.price for a in today_apts if a.payment_status == 'paid')
    month_revenue = sum(a.service.price for a in month_apts if a.payment_status == 'paid')
    
    return jsonify({
        'barber': barber.to_dict(),
        'today': {
            'appointments': len(today_apts),
            'revenue': today_revenue,
            'completed': len([a for a in today_apts if a.status == 'completed']),
            'pending': len([a for a in today_apts if a.payment_status == 'pending'])
        },
        'month': {
            'appointments': len(month_apts),
            'revenue': month_revenue,
            'completed': len([a for a in month_apts if a.status == 'completed'])
        }
    })


# =============================================
# STATIC FILES
# =============================================

@app.route('/')
def serve_index():
    # #region agent log
    # fetch('http://127.0.0.1:7243/ingest/56f14645-0088-411d-9213-ea258394a057', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({location:'backend_app.py:serve_index',message:'Serving index-4.html',data:{path:'index-4.html',hypothesisId:'C'},timestamp:Date.now(),sessionId:'debug-session'})}).catch(()=>{});
    # #endregion agent log
    return send_from_directory('../front-end/html', 'index-4.html')


@app.route('/index.html')
def serve_index_html():
    """Serve index.html (redirection vers index-4.html)"""
    return send_from_directory('../front-end/html', 'index.html')

@app.route('/services.html')
def serve_services_page():
    """Serve services.html (redirection vers services-2.html)"""
    return send_from_directory('../front-end/html', 'services.html')

@app.route('/services-2.html')
def serve_services_2():
    """Serve services-2.html directly"""
    return send_from_directory('../front-end/html', 'services-2.html')

@app.route('/index-4.html')
def serve_index_4():
    """Serve index-4.html directly"""
    return send_from_directory('../front-end/html', 'index-4.html')

@app.route('/<path:path>')
def serve_static(path):
    # #region agent log
    # fetch('http://127.0.0.1:7243/ingest/56f14645-0088-411d-9213-ea258394a057', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({location:'backend_app.py:serve_static',message:`Serving static file: ${path}` ,data:{path:path,hypothesisId:'C'},timestamp:Date.now(),sessionId:'debug-session'})}).catch(()=>{});
    # #endregion agent log
    if os.path.exists(os.path.join('../front-end', path)):
        return send_from_directory('../front-end', path)
    # #region agent log
    # fetch('http://127.0.0.1:7243/ingest/56f14645-0088-411d-9213-ea258394a057', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({location:'backend_app.py:serve_static',message:'Static file not found, redirecting to index-4.html',data:{path:path,hypothesisId:'C'},timestamp:Date.now(),sessionId:'debug-session'})}).catch(()=>{});
    # #endregion agent log
    return send_from_directory('../front-end/html', 'index-4.html')


# =============================================
# ERROR HANDLERS
# =============================================

@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({'error': 'Server error'}), 500


# =============================================
# RUN APPLICATION
# =============================================

if __name__ == '__main__':
    with app.app_context():
        init_db()
    
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_ENV') == 'development'
    
    print(f"""
    ╔══════════════════════════════════════════════════════════╗
    ║                                                          ║
    ║   💈 BROTHER BARBER CREIL - API SERVER                   ║
    ║                                                          ║
    ║   Server running on: http://localhost:{port}              ║
    ║                                                          ║
    ║   Endpoints:                                             ║
    ║   - GET  /api/services                                   ║
    ║   - GET  /api/products                                   ║
    ║   - GET  /api/barbers                                    ║
    ║   - POST /api/auth/register                              ║
    ║   - POST /api/auth/login/client                          ║
    ║   - POST /api/auth/login/barber                          ║
    ║   - POST /api/auth/login/manager                         ║
    ║   - GET  /api/appointments                               ║
    ║   - POST /api/appointments                               ║
    ║   - GET  /api/stats/dashboard                            ║
    ║                                                          ║
    ╚══════════════════════════════════════════════════════════╝
    """)
    
    app.run(host='0.0.0.0', port=port, debug=debug)
