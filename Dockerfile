# base image airflow
# FROM apache/airflow:2.10.5

# USER airflow

# use pip to install airflow integration with docker
# RUN pip install apache-airflow-providers-docker 
# \ 
#     && pip install apache-airflow-providers-http \
#     && pip install apache-airflow-providers-airbyte

# USER root


FROM apache/airflow:2.10.5

USER root

RUN apt-get update && apt-get install -y docker.io \
    && groupadd -f docker \
    && usermod -aG docker airflow

USER airflow

RUN pip install apache-airflow-providers-docker


