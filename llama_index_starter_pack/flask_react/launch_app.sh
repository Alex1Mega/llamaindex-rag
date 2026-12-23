#!/bin/sh

echo "Starting index server..."
python -u ./index_server.py &
INDEX_PID=$!

echo "Waiting for index server on port 5602..."

until python -c "import socket; s=socket.socket(); s.settimeout(1); s.connect(('127.0.0.1',5602)); s.close()" >/dev/null 2>&1
do
    if ! kill -0 "$INDEX_PID" 2>/dev/null; then
        echo "ERROR: Index server stopped unexpectedly."
        wait "$INDEX_PID"
        exit 1
    fi
    sleep 2
done

echo "Index server is ready."

python -u ./flask_demo.py &

cd /app/react_frontend || exit 1

echo "Building React frontend..."
npm run build || exit 1

echo "Starting frontend on port 3000..."
exec serve -s build -l 3000