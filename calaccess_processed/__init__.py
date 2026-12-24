#!/usr/bin/env python
"""
General utilities for the application.
"""

default_app_config = "calaccess_processed.apps.CalAccessProcessedConfig"


def archive_directory_path(instance, filename):
    """
    Returns a path to an archived processed data file or ZIP.
    """
    from .models import ProcessedDataZip, ProcessedDataFile

    if isinstance(instance, ProcessedDataZip):
        release_datetime = instance.version.raw_version.release_datetime
        f_name, f_ext = filename.split(".")
        return f"{f_name}_{release_datetime:%Y-%m-%d_%H-%M-%S}.{f_ext}"
    elif isinstance(instance, ProcessedDataFile):
        release_datetime = instance.version.raw_version.release_datetime
        return f"{release_datetime:%Y-%m-%d_%H-%M-%S}/{filename}"
    else:
        raise TypeError("Must be ProcessedDataVersion or ProcessedDataFile instance.")


__all__ = ("archive_directory_path",)
