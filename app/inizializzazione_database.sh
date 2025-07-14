#!/bin/sh

#Controllo se il database è pronto
until pg_isready -h db -p 5432 -U flask; do
  sleep 1
done

#Faccio le migrazioni
flask db init
flask db migrate
flask db upgrade

#Faccio partire flask con host 0.0.0.0 (così è accessibile da chiunque)
exec flask run --host=0.0.0.0
