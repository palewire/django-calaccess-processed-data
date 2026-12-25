from types import SimpleNamespace

import requests_mock

from calaccess_processed_filings.models.base import FilingBaseModel

URL = "http://cal-access.sos.ca.gov/PDFGen/pdfgen.prg?filingid=1&amendid=0"


def test_has_pdf_sets_a_timeout(monkeypatch):
    """has_pdf must not wait forever on the CAL-ACCESS site."""
    monkeypatch.setattr("calaccess_processed_filings.models.base.sleep", lambda s: None)
    filing = SimpleNamespace(pdf_url=URL)
    with requests_mock.Mocker() as m:
        m.head(URL, status_code=200)
        assert FilingBaseModel.has_pdf.fget(filing) is True
        assert m.last_request.timeout is not None
