#!/usr/bin/env python3
# =============================================
# GÉNÉRATEUR DE CLÉS SECRÈTES
# =============================================
# Ce script génère des clés secrètes sécurisées pour Vercel
# Utilisation: python3 generate_keys.py

import secrets

print("\n" + "="*60)
print("🔐 GÉNÉRATION DES CLÉS SECRÈTES POUR VERCEL")
print("="*60 + "\n")

# Générer SECRET_KEY
secret_key = secrets.token_urlsafe(32)
print("✅ SECRET_KEY:")
print(f"   {secret_key}\n")

# Générer JWT_SECRET_KEY
jwt_secret_key = secrets.token_urlsafe(32)
print("✅ JWT_SECRET_KEY:")
print(f"   {jwt_secret_key}\n")

print("="*60)
print("📋 INSTRUCTIONS:")
print("="*60)
print("\n1. Copie ces valeurs dans Vercel:")
print("   - Va dans ton projet Vercel → Settings → Environment Variables")
print("   - Ajoute chaque variable avec sa valeur correspondante\n")
print("2. Variables à ajouter:")
print(f"   SECRET_KEY = {secret_key}")
print(f"   JWT_SECRET_KEY = {jwt_secret_key}\n")
print("3. N'oublie pas d'ajouter aussi:")
print("   DATABASE_URL = (URL de ta base PostgreSQL)\n")
print("="*60 + "\n")
