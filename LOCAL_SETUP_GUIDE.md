# 🚀 Local Development Setup Guide

## Prerequisites
- Python 3.8+ installed
- Node.js 16+ installed  
- MySQL server running locally (or Docker MySQL container)

## 🗄️ Database Setup

### Option 1: Local MySQL
1. Install MySQL locally
2. Create database: `CREATE DATABASE alumni_connect;`
3. Create user: `CREATE USER 'alumni_user'@'localhost' IDENTIFIED BY 'alumni_pass';`
4. Grant permissions: `GRANT ALL PRIVILEGES ON alumni_connect.* TO 'alumni_user'@'localhost';`
5. Import schema: `mysql -u alumni_user -p alumni_connect < ../db/init.sql`

### Option 2: Docker MySQL (Recommended)
```bash
# Start only the database container
docker run --name alumni_mysql -e MYSQL_ROOT_PASSWORD=rootpass -e MYSQL_DATABASE=alumni_connect -e MYSQL_USER=alumni_user -e MYSQL_PASSWORD=alumni_pass -p 3306:3306 -v ./db/init.sql:/docker-entrypoint-initdb.d/init.sql:ro -d mysql:8.0
```

## 🔧 Backend Setup

### Terminal 1 - Backend Server
```bash
cd local-backend

# Install Python dependencies
python -m pip install -r requirements.txt

# Start the backend server
python run_local.py
```

**Expected Output:**
```
🚀 Starting Alumni Connect Backend Server...
📍 Server will be available at: http://localhost:5000
🔗 API endpoints available at: http://localhost:5000/api/
💡 Press Ctrl+C to stop the server
--------------------------------------------------
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://[::1]:5000
```

## 🎨 Frontend Setup

### Terminal 2 - Frontend Server
```bash
cd local-frontend

# Install Node.js dependencies
npm install

# Start the frontend server
npm run dev
```

**Expected Output:**
```
🚀 Starting Alumni Connect Frontend Server...
📍 Server will be available at: http://localhost:5173
🔗 API requests will be proxied to: http://localhost:5000
💡 Press Ctrl+C to stop the server
----------------------------------------

  VITE v5.0.0  ready in 500 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: http://192.168.1.100:5173/
  ➜  press h to show help
```

## 🧪 Testing the Setup

1. **Backend Health Check:**
   - Open: http://localhost:5000/api/health
   - Should return: `{"status":"ok","db":"ok","timestamp":"..."}`

2. **Frontend Proxy Test:**
   - Open: http://localhost:5173/api/health
   - Should return the same JSON as above

3. **Frontend Application:**
   - Open: http://localhost:5173
   - Should show the Alumni Connect login page

## 🔍 Troubleshooting

### Backend Issues
- **Database Connection Error**: Check MySQL is running and credentials are correct
- **Port 5000 in use**: Change port in `run_local.py` or kill the process using port 5000
- **Import Errors**: Make sure you're in the `local-backend` directory

### Frontend Issues  
- **Port 5173 in use**: Change port in `vite.config.js` or kill the process using port 5173
- **API Connection Error**: Check backend is running on port 5000
- **Module Not Found**: Run `npm install` in the `local-frontend` directory

### Common Commands
```bash
# Check what's running on ports
netstat -ano | findstr :5000
netstat -ano | findstr :5173

# Kill process on port (Windows)
taskkill /PID <PID_NUMBER> /F

# Check MySQL status
mysql -u alumni_user -p -e "SELECT 1;"
```

## 📝 Environment Variables

Create a `.env` file in `local-backend/` if you need custom settings:
```
DB_HOST=localhost
DB_PORT=3306
DB_USER=alumni_user
DB_PASSWORD=alumni_pass
DB_NAME=alumni_connect
SECRET_KEY=your-secret-key
JWT_SECRET_KEY=your-jwt-secret
```

## 🎯 Next Steps

1. Start both servers (backend first, then frontend)
2. Open http://localhost:5173 in your browser
3. Test creating scholarships, stories, and opportunities
4. Check browser console for any errors
5. Verify API calls are working through the Network tab

