#!/bin/bash
# Frontend startup script for local development

echo "🚀 Starting Alumni Connect Frontend Server..."
echo "📍 Server will be available at: http://localhost:5173"
echo "🔗 API requests will be proxied to: http://localhost:5000"
echo "💡 Press Ctrl+C to stop the server"
echo "----------------------------------------"

# Install dependencies if node_modules doesn't exist
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm install
fi

# Start the development server
npm run dev

