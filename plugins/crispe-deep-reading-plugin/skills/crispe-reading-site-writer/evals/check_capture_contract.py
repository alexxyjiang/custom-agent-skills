import importlib.util
from pathlib import Path
import unittest

path=Path(__file__).resolve().parents[1]/"scripts/reading_capture_policy.py"
spec=importlib.util.spec_from_file_location("capture",path)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)


class CaptureChecks(unittest.TestCase):
    def test_inherent_motion_excluded(self):
        for kind in ("animation","gif","video"):
            self.assertFalse(module.decide(kind,True,1,True)["capture"])

    def test_static_manual_or_unchanged_excluded(self):
        for kind,auto,changes in (("static",True,True),("quasi-static",False,True),("quasi-static",True,False)):
            self.assertFalse(module.decide(kind,auto,1,True,changes)["capture"])

    def test_strict_eight_second_boundary(self):
        for seconds in (3.4,5.2,7.999):
            self.assertTrue(module.decide("quasi-static",True,seconds,True)["capture"])
        for seconds in (8,8.001,20):
            self.assertFalse(module.decide("quasi-static",True,seconds,True)["capture"])

    def test_not_mechanical_and_unknown_not_guessed(self):
        self.assertFalse(module.decide("quasi-static",True,3.4,False)["capture"])
        self.assertIn("unknown",module.decide("quasi-static",True,None,True)["reason"])

    def test_invalid_timing_rejected(self):
        for seconds in (-1,float("nan"),float("inf"),True,"3"):
            with self.assertRaises(ValueError):module.decide("quasi-static",True,seconds,True)


if __name__=="__main__":unittest.main()
