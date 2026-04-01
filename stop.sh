# bash script to automate shutting tearing down the containers
docker compose down -v

sleep 5

cd airbyte

docker compose down 