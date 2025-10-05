@echo off
echo 🚀 Starting Alumni Connect Frontend Server...
echo 📍 Server will be available at: http://localhost:5173
echo 🔗 API requests will be proxied to: http://localhost:5000
echo 💡 Press Ctrl+C to stop the server
echo ----------------------------------------

REM Install dependencies if node_modules doesn't exist
if not exist "node_modules" (
    echo 📦 Installing dependencies...
    npm install
)

REM Start the development server
npm run dev

