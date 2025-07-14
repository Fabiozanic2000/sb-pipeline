FROM python:3.10

WORKDIR /app
COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

ENV FLASK_APP=app.py
COPY inizializzazione_database.sh /inizializzazione_database.sh
RUN chmod +x /inizializzazione_database.sh
RUN apt-get update && apt-get install -y postgresql-client


ENTRYPOINT ["/inizializzazione_database.sh"]

