import runpy
from pathlib import Path
from unittest.mock import Mock, patch

import pytest


@pytest.mark.parametrize("failed", ["real", "virtual"])
def test_reset_disconnect_retries(failed):
    virtual, real = Mock(), Mock()
    ports = {"real": real, "virtual": virtual}
    ports[failed].reset_input_buffer.side_effect = OSError("disconnected")
    with patch("sys.argv", ["bridge", "--real", "COM1"]), \
            patch("serial.Serial", side_effect=[virtual, real, KeyboardInterrupt]), \
            patch("time.sleep"), pytest.raises(KeyboardInterrupt):
        runpy.run_path(str(Path(__file__).with_name("cps_bridge.py")))
    real.close.assert_called_once()
