import os
import sys

from scspell._portable import get_data_dir


def test_get_data_dir_win32_without_appdata(monkeypatch):
    monkeypatch.setattr(sys, 'platform', 'win32')
    monkeypatch.delenv('APPDATA', raising=False)
    data_dir = get_data_dir('scspell')
    assert data_dir.endswith('scspell')
    assert os.path.isabs(data_dir)
