# controls input and output streams
import subprocess
import time

# readiness check if the source database is ready to accept connections
def wait_for_progres(host: str, max_retries: int = 5, delay_seconds: int = 5) -> bool:
    retries = 0
    
    while retries < max_retries:
        try:
            # pg_isready pings the database to check it's ready
            result = subprocess.run(
                ["pg_isready", "-h", host], check=True, capture_output=True, text=True
            )
            # ping the database to check it's ready
            if "accepting connections" in result.stdout:
                print("Successfully connected to Postgres")
                # success, break out of loop and return True
                return True
            
        # catch errors
        except subprocess.CalledProcessError as e:
            print(f"Error connecting to Postgres: {e}")
            # if failed, increment retries counter
            retries += 1
            print(
                f"Retrying in {delay_seconds} seconds... (Attempt {retries}/{max_retries})")
            time.sleep(delay_seconds)
    
    print("Max retries reached. Exiting")
    return False

# first attempt to connect to the source database
# if True the condition is False, if False then True -> exit(1) i.e., exit program
if not wait_for_progres(host="source_postgres"):
    exit(1)


# Continue running the remaining code below if connected to database successfully
print("Starting ELT script...")

# configuration for the source database
source_config = {
    # all of these attributes are defined in the docker-compose.yaml
    'dbname': 'source_db',
    'user': 'postgres',
    'password': 'secret',
    # host is the name of the service/container defined in docker_compose.yaml
    'host': 'source_postgres'
}

# configuration for the destination database
destination_config = {
    'dbname': 'destination_db',
    'user': 'postgres',
    'password': 'secret',
    'host': 'destination_postgres'
}

# use pg_dump to dump the source database to a SQL file
dump_command = [
    'pg_dump',
    # -h host flag which we get from the config dict we just defined
    '-h', source_config['host'],
    # -u user flag
    '-U', source_config['user'],
    # -d database flag 
    '-d', source_config['dbname'],
    # -f file flag, dumps source database to data_dump.sql
    '-f', 'data_dump.sql',
    # -w flag ensures we won't be prompted for a password
    '-w'
]

 

# set PGPASSWORD env var to avoid password prompt i.e., {'PGPASSWORD': 'secret'}
subprocess_env = dict(PGPASSWORD=source_config['password'])

# run dump command using the defined dump_command list and subprocess_env dict
subprocess.run(dump_command, env=subprocess_env, check=True)


# use psql to load the dumped SQL file into destination database
load_command = [
    'psql',
    '-h', destination_config['host'],
    '-U', destination_config['user'],
    '-d', destination_config['dbname'],
    '-a', '-f', 'data_dump.sql',
]

# set PGPASSSWORD env var for the destination database
subprocess_env = dict(PGPASSWORD=destination_config['password'])

# run load command
subprocess.run(load_command, env=subprocess_env, check=True)

print("Ending ELT Script...")