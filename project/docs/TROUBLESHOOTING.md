# Troubleshooting Guide

Common issues encountered when deploying the IoT Blockchain Dashboard with NBF Lite and their quick solutions.

---

### 1. Docker Compose API Version Error
**Symptom**: `ERROR: client version 1.25 is too old. Minimum supported API version is 1.40`  
**Cause**: Legacy `docker-compose` v1.23 binary installed in `/usr/local/bin/docker-compose`.  
**Fix**:
```bash
sudo ln -sf /usr/libexec/docker/cli-plugins/docker-compose /usr/local/bin/docker-compose
```

---

### 2. Backend Port 5000 Already in Use
**Symptom**: `OSError: [Errno 98] Address already in use`  
**Cause**: An existing Flask process or service is binding port 5000.  
**Fix**:
```bash
fuser -k 5000/tcp
```

---

### 3. Dashboard WebSockets Disconnected
**Symptom**: Status badge shows `Disconnected` in red.  
**Cause**: Flask backend server is not running on `http://localhost:5000`.  
**Fix**: Verify backend is running by running `curl http://localhost:5000/health`.

---

### 4. NBF Lite Services Stopped
**Symptom**: PM2 services missing or inactive.  
**Fix**:
```bash
export NVM_DIR="$HOME/.nvm"
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
pm2 list
pm2 restart all
```
