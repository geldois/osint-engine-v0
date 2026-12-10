from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from osint_engine_v0.application.auth.external_credential import ExternalCredential
    from osint_engine_v0.application.revision.entity_revision import EntityRevision
    from osint_engine_v0.domain.entities.graphs import CompositeGraph


class CNEPFetcher(ABC):
    @abstractmethod
    async def fetch(
        self, *, cpf_or_cnpj: str, cnep_id: int | None, credential: ExternalCredential
    ) -> EntityRevision[CompositeGraph] | None:
        raise NotImplementedError
