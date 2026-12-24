#!/usr/bin/env python
"""
Custom managers for the Division model.
"""

from calaccess_processed.managers import BulkLoadSQLManager


class OCDAssemblyDivisionManager(BulkLoadSQLManager):
    """
    Custom manager for state assembly OCD Divisions.
    """

    def get_queryset(self):
        """
        Filters down to state assembly divisions.
        """
        qs = super().get_queryset()
        return qs.filter(subid1="ca", subtype2="sldl")


class OCDSenateDivisionManager(BulkLoadSQLManager):
    """
    Custom manager for state senate OCD Divisions.
    """

    def get_queryset(self):
        """
        Filters down to state senate divisions.
        """
        qs = super().get_queryset()
        return qs.filter(subid1="ca", subtype2="sldu")


class OCDCaliforniaDivisionManager(BulkLoadSQLManager):
    """
    Custom manager for OCD Divisions in California.
    """

    def get_queryset(self):
        """
        Filters down to divisions in California.
        """
        qs = super().get_queryset()
        return qs.filter(subid1="ca")

    def california(self):
        """
        Returns state of California division.
        """
        qs = super().get_queryset()
        return qs.get(id="ocd-division/country:us/state:ca")
