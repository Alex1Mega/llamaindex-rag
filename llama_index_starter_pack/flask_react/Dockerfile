
FROM nikolaik/python-nodejs:python3.11-nodejs16-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN cd react_frontend && npm install && npm install -g serve

EXPOSE 5601 3000

CMD ["sh", "launch_app.sh"]
