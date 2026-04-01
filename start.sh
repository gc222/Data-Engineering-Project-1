# start the cron daemon in the background
cron &

python /app/elt_script.py

# # bash script to automate starting up the containers
# # start airflow first before webserver and scheduler
# docker compose up init-airflow

# sleep 5 

# docker compose up -d

# sleep 5

# cd airbyte

# # if the file exists within airbyte folder then start the containers
# if [ -f "docker-compose-yaml" ]; then
#     docker compose up -d
# else
#     # else, run the setup script
#     ./run-ab-platform.sh
