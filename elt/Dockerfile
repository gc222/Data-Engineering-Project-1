FROM python:3.8-slim

# update and install postgres client and cron (for scheduling)
RUN apt-get update && apt-get install -y postgresql-client cron

# copy bash script to container
COPY start.sh /app/start.sh

# copy the source code (elt_script.py)
COPY elt_script.py .

# set working directory
WORKDIR /app

# schedule elt_script for 3am every day
RUN echo "0 3 * * * python /app/elt_script.py" | crontab -

# run the script
CMD [ "python", "elt_script.py" ]

