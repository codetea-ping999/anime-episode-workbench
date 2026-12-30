import copy
import contextlib
import io
import json
import unittest
from unittest.mock import patch
import workbench as w
class WorkbenchTests(unittest.TestCase):
    def setUp(self):self.data=w.load()
    def test_count(self):self.assertEqual(len(self.data["items"]),9)
    def test_roles(self):self.assertEqual({x["role"] for x in self.data["items"]},w.ROLES)
    def corrupt(self,k,v,i=0):
        d=copy.deepcopy(self.data);d["items"][i][k]=v
        with self.assertRaises(w.InvalidCatalog):w.validate(d)
    def test_duplicate(self):self.corrupt("id","flux")
    def test_bad_sha(self):self.corrupt("commit","main")
    def test_url(self):self.corrupt("url","https://outside.invalid")
    def test_path(self):self.corrupt("readme","../secret")
    def test_license_path(self):self.corrupt("license_path","/etc/passwd")
    def test_scope(self):self.corrupt("verification","runtime-tested")
    def test_archived(self):self.corrupt("archived","false")
    def test_release(self):
        d=copy.deepcopy(self.data);d["items"][0]["latest_stable_release"]["commit"]="main"
        with self.assertRaises(w.InvalidCatalog):w.validate(d)
    def test_animeinbet_no_license(self):self.corrupt("license","MIT",4)
    def test_animeinbet_terms(self):self.corrupt("rights_en","MIT",4)
    def test_flux_terms(self):self.corrupt("rights_en","Apache",1)
    def test_hunyuan_license(self):self.corrupt("license","MIT",2)
    def test_profiles(self):
        for profile in w.PROFILES:
            p=w.plan(self.data,profile)
            self.assertEqual(p["mode"],"review-only-no-execution")
            self.assertTrue(all(c["runtime"]=="not-tested" for c in p["components"]))
    def test_animeinbet_commercial(self):
        p=w.plan(self.data,"research-inbetween","commercial")
        self.assertEqual(p["components"][0]["review_state"],"link-reference-only")
    def test_flux_commercial(self):
        p=w.plan(self.data,"key-art","commercial")
        self.assertEqual(p["components"][1]["review_state"],"choose-exact-checkpoint-and-license")
    def test_hunyuan_gate(self):
        p=w.plan(self.data,"generated-motion")
        self.assertEqual(p["components"][1]["review_state"],"territory-license-and-vram-gate")
    def test_unknown(self):
        with self.assertRaises(w.InvalidCatalog):w.plan(self.data,"key-art",additions=["foreign"])
    def test_dedup(self):self.assertEqual(len(w.plan(self.data,"key-art",additions=["flux"])["components"]),2)
    def test_offline(self):
        with patch("socket.socket",side_effect=AssertionError("network")),patch("subprocess.Popen",side_effect=AssertionError("process")),contextlib.redirect_stdout(io.StringIO()) as b:
            self.assertEqual(w.main(["plan","--profile","controlled-2d"]),0)
        self.assertEqual(json.loads(b.getvalue())["mode"],"review-only-no-execution")
