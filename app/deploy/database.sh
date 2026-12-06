#!/bin/bash

echo "Borrando base de datos actual"
sudo rm -r /home/jair/pegasus/app/db/pegasus.sqlite3

echo "Restaurando base de datos nueva"
sudo cp /home/jair/pegasus/app/deploy/pegasus.sqlite3 /home/jair/pegasus/app/db/pegasus.sqlite3

sudo chmod 7777 /home/jair/pegasus/app/db/pegasus.sqlite3

sudo supervisorctl restart pegasus

echo "Terminado proceso"
