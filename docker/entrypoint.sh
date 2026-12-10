#!/bin/sh
set -e

osint-engine-v0 wait-db
osint-engine-v0 migrate up
exec osint-engine-v0 serve
