# airflow-dbt

Apache Airflow and dbt running on Docker with PostgreSQL. A small base to build and schedule ELT pipelines locally.

## Stack
- Apache Airflow 2.10 (LocalExecutor)
- dbt (dbt-postgres), installed in its own virtual environment inside the Airflow image
- PostgreSQL 16: one database for Airflow's metadata, one (`dwh`) for the warehouse

## Requirements
- Docker Desktop (WSL2 backend)
- Ports 8080 and 5432 free
- About 2 to 3 GB of RAM

## Setup

```bash
git clone git@github.com:Zain-Ahmed-Refaat/airflow-dbt.git
cd airflow-dbt
cp .env.example .env
```

Open `.env` and set `AIRFLOW_UID` to the output of `id -u` (usually `1000`).

## Run

```bash
make up       # build and start
make down     # stop (data is kept)
make logs     # follow the logs
make reset    # stop and delete all data
```

The first build takes a few minutes.

## Use it

- Airflow UI: http://localhost:8080 (user `admin`, password `admin`)
- Postgres: `localhost:5432`, database `dwh`, user and password from `.env`

Check that dbt works through Airflow: open the `hello` DAG, unpause it and trigger it. It runs `dbt --version`, and the task should turn green.

Or run dbt directly:

```bash
docker compose exec airflow-scheduler /home/airflow/dbt_venv/bin/dbt --version
```

## Project layout

```
airflow-dbt/
├── dags/             # Airflow DAGs (hello.py is a smoke test)
├── dbt/              # dbt projects go here
├── init/init.sql     # creates the airflow and dwh databases
├── plugins/
├── Dockerfile        # Airflow image + dbt in its own venv
├── docker-compose.yml
└── Makefile
```

## Notes
- dbt lives in a separate virtual environment (`/home/airflow/dbt_venv`) because its dependencies conflict with Airflow's. Call it with the full path from a `BashOperator`.
- Credentials are for local practice only.
- No dbt models yet. This repo is the working environment, and models are next.