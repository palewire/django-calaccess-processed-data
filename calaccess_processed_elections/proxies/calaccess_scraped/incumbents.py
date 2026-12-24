#!/usr/bin/env python
"""
Proxy model for augmenting ScrapedIncumbent model with methods useful for processing.
"""

from .base import ScrapedNameMixin
from calaccess_scraped.models import Incumbent


class ScrapedIncumbentProxy(Incumbent, ScrapedNameMixin):
    """
    A proxy for the calaccess_scraped Incumbent model.
    """

    class Meta:
        """
        Make this a proxy model.
        """

        app_label = "calaccess_processed_elections"
        proxy = True
        ordering = ["-session"]
