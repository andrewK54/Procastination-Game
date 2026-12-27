"""Routers: receive HTTP requests, call a service, return a response.

No business rules or database queries here; those belong in services.
"""

from fastapi import APIRouter

api_router = APIRouter()

# TODO: create a router file in this folder, then register it here
# with api_router.include_router(...). Its URLs will start with /api.
