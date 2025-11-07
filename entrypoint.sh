#!/bin/bash

echo "Waiting for Redis..."
while ! nc -z redis 6379; do
  sleep 0.5
done

echo "Running command: $@"
exec "$@"
