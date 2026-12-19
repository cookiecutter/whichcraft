##contributors:   Cupux, Hebzebba, OhenebaAduhene, amo95

import os
from datetime import date
import pytest
from whichcraft import which
import sys

@pytest.mark.skipif(sys.platform == "win32", reason= "Does not run on windows")
def test_existing_linux():
    cmd = which("date")
    assert cmd
    assert os.path.exists(cmd)
    assert os.access(cmd, os.F_OK | os.X_OK)
    assert not os.path.isdir(cmd)


def test_non_existing_command():
    assert which("stringthatisntashellcommand") is None

@pytest.mark.skipif(sys.platform != "win32", reason= "Does run on windows")
def test_existing_windows():
    cmd = which("cmd")
    assert cmd
    assert os.path.exists(cmd)
    assert os.access(cmd, os.F_OK | os.X_OK)
    assert not os.path.isdir(cmd)


@pytest.mark.skipif(sys.platform != "win32", reason="Windows PATHEXT lookup")
def test_backport_skips_empty_extensions(monkeypatch, tmpdir):
    import runpy
    import shutil

    monkeypatch.delattr(shutil, "which", raising=False)
    source = os.path.join(os.path.dirname(__file__), "whichcraft", "__init__.py")
    backport = runpy.run_path(source)["which"]
    program = tmpdir.join("example.EXE")
    program.write("")
    monkeypatch.setenv("PATHEXT", ".COM;;.EXE;")
    assert backport("example", path=str(tmpdir)) == str(program)
    assert backport("example.EXE", path=str(tmpdir)) == str(program)
    monkeypatch.setenv("PATHEXT", ";;")
    assert backport("example.EXE", path=str(tmpdir)) == str(program)


if __name__ == "__main__":
    pytest.main()
