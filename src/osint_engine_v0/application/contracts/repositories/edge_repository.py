from __future__ import annotations

from uuid import UUID

from osint_engine_v0.application.contracts.repositories.entity_repository import (
    EntityRepository,
)
from osint_engine_v0.domain.entities.bases.edge import Edge


class EdgeRepository(EntityRepository[Edge[UUID, UUID, UUID]]): ...
