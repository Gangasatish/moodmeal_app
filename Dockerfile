# 🧰 Base OS + Runtime
FROM python:3.10-slim

# 🧩 Add system tools
RUN apt-get update && apt-get install -y bash curl && rm -rf /var/lib/apt/lists/*

# ⚙️ Set working directory
WORKDIR /app

# 📦 Copy dependencies
COPY requirements.txt requirements.txt
RUN pip install -r requirements.txt

# 🧠 Copy your app files
COPY . .

# ⚙️ Load environment variables
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0
ENV FLASK_ENV=production

# 🧩 Expose port
EXPOSE 5000

# 🚀 Start the Flask app
CMD ["flask", "run"]
