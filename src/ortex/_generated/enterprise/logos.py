"""Generated from the vendored v11 specs by tools/generate.py. Do not edit; regenerate instead."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ortex._core.resource import Resource

if TYPE_CHECKING:
    from ortex._core.client import Ortex
    from ortex._core.response import OrtexResponse


class Logos(Resource):
    """``/api/v11/enterprise/logos/``."""

    def __init__(self, client: Ortex) -> None:
        super().__init__(client, "enterprise/logos/")

    @property
    def token(self) -> LogosToken:
        """The ``token`` endpoints.

        ``/api/v11/enterprise/logos/token/``.
        """
        return LogosToken(self._client, self._path + "token/")


class LogosToken(Resource):
    """``/api/v11/enterprise/logos/token/``."""

    def create(
        self,
        *,
        ttl: int | None = None,
    ) -> OrtexResponse:
        """Logo and portrait token.

        Company logos and public-figure portraits, ready to drop into your own product. ORTEX maintains a
        curated, continuously refreshed library of logos for the companies in its universe and portraits for
        the people behind the filings - members of Congress, senior executives, judges, activist investors and
        corporate insiders - and serves them from a global edge network built for pages that render hundreds
        of them at once.

        This endpoint issues the token your pages use to load those images. Call it from your server with your
        enterprise API key, put the token on the image URLs your pages render, and every logo and portrait
        ORTEX holds is one tag away. Tokens live for up to an hour and are attributed to your account, so your
        key never leaves your server and nothing long-lived ever sits in a page.

        ``POST /api/v11/enterprise/logos/token/``. Not charged. Plans: enterprise.

        Args:
            ttl: How long the token should live, in seconds (60-3600). Defaults to 3600, the longest the logo
                service allows. Mint one per page view, or one every few minutes and share it across a
                session.

        Returns:
            An ``OrtexResponse`` whose ``data`` is one object with ``baseUrl``, ``exampleUrl``, ``expiresAt``,
            ``token``, ``ttl``.
        """
        return self._call(
            "POST",
            "",
            json={
                "ttl": ttl,
            },
            metered=False,
        )
