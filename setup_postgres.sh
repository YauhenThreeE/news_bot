#!/bin/bash

# PostgreSQL Setup Script for News Bot
# This script sets up PostgreSQL database and user for the news bot project

set -e  # Exit on any error

echo "�️  Setting up PostgreSQL for News Bot..."

# Check if PostgreSQL is installed
if ! command -v psql &> /dev/null; then
    echo "❌ PostgreSQL is not installed. Install it with: brew install postgresql"
    exit 1
fi

# Start PostgreSQL service
echo "🚀 Starting PostgreSQL service..."
brew services start postgresql@14 || echo "PostgreSQL service might already be running"

# Wait a moment for service to start
sleep 2

# Database configuration
DB_NAME="newsbot"
DB_USER="newsbot_user"
DB_PASSWORD="newsbot123"

echo "👤 Creating database user..."
psql postgres -U postgres -c "CREATE USER $DB_USER WITH PASSWORD '$DB_PASSWORD';" || echo "User might already exist"

echo "🗄️  Creating database..."
psql postgres -U postgres -c "CREATE DATABASE $DB_NAME OWNER $DB_USER;" || echo "Database might already exist"

echo "🔐 Granting privileges..."
psql postgres -U postgres -c "GRANT ALL PRIVILEGES ON DATABASE $DB_NAME TO $DB_USER;"

echo "✅ PostgreSQL setup completed!"
echo ""
echo "📝 Database connection details:"
echo "   Host: localhost"
echo "   Port: 5432"
echo "   Database: $DB_NAME"
echo "   User: $DB_USER"
echo "   Password: $DB_PASSWORD"
echo ""
echo "🔗 Connection URL:"
echo "   postgresql://$DB_USER:$DB_PASSWORD@localhost:5432/$DB_NAME"
echo ""
echo "🎯 PostgreSQL is ready for the News Bot!"
