#!/bin/sh
set -eu

# Values come exclusively from the environment exported by load_env.sh.
docker compose up -d --build --remove-orphans
docker compose ps
