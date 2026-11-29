# REGRADE-S2S5 (model-free; zero model spend). Replaces cpu/duck-rail-test/stagea_6.py
# on branch regrade-s2s5 (branch-from-main 6c7eaa4a). Pre-reg scratch/apex6-regrade-prereg.json.
# For S2/S5: tarball-at-base + install + missing dep, BASE scoped pytest (expect FAIL),
# git apply BANKED model diff (bytes from duck6-slice2 run 46315235536), PATCHED scoped pytest.
# Outputs to /tmp/duck6_out/ (artifact duck6-slice2). No model calls, no network beyond GH tarballs/pip.
import os
import subprocess
import urllib.request

OUT_DIR = "/tmp/duck6_out"
os.makedirs(OUT_DIR, exist_ok=True)

S2_DIFF = """--- a/src/marshmallow/fields.py
+++ b/src/marshmallow/fields.py
@@ -710,7 +710,7 @@
     @property
     def _field_data_key(self) -> str:
         only_field = self.schema.fields[self.field_name]
-        return only_field.data_key or self.field_name
+        return only_field.data_key if only_field.data_key is not None else self.field_name
 
     def _serialize(self, nested_obj, attr, obj, **kwargs):
         ret = super()._serialize(nested_obj, attr, obj, **kwargs)
"""

S5_DIFF = """--- a/src/werkzeug/routing/map.py
+++ b/src/werkzeug/routing/map.py
@@ -970,5 +970,8 @@
         ):
             return f"{self.script_name.rstrip('/')}/{path.lstrip('/')}"
 
+        if self.map.host_matching:
+            host = self.server_name
+
         scheme = f"{url_scheme}:" if url_scheme else ""
         return f"{scheme}//{host}{self.script_name[:-1]}/{path.lstrip('/')}"
"""

TEST_PATCH_S2 = "--- a/tests/test_fields.py\n+++ b/tests/test_fields.py\n@@ -349,6 +349,22 @@ class MySchema(Schema):\n         }\n \n \n+class TestPluckFiekd:\n+    @pytest.mark.parametrize(\"many\", [False, True])\n+    def test_pluck_empty_data_key(self, many):\n+        class ChildSchema(Schema):\n+            value = fields.Integer(data_key=\"\")\n+\n+        class ParentSchema(Schema):\n+            child = fields.Pluck(ChildSchema, \"value\", many=many)\n+\n+        schema = ParentSchema()\n+        serialized = {\"child\": [2, 3] if many else 2}\n+        deserialized = {\"child\": [{\"value\": 2}, {\"value\": 3}] if many else {\"value\": 2}}\n+        assert schema.load(serialized) == deserialized\n+        assert schema.dump(deserialized) == serialized\n+\n+\n class TestListNested:\n     @pytest.mark.parametrize(\"param\", (\"only\", \"exclude\", \"dump_only\", \"load_only\"))\n     def test_list_nested_only_exclude_dump_only_load_only_propagated_to_nested(\n"
TEST_PATCH_S5 = "--- a/tests/test_routing.py\n+++ b/tests/test_routing.py\n@@ -1433,6 +1433,16 @@ def test_match_index(self) -> None:\n     def test_match_ignore_subdomain(self) -> None:\n         assert self._match(base_url=\"static.app.test\") == (\"index\", {})\n \n+    def test_build_relative(self) -> None:\n+        assert self._build(\"index\") == \"/\"\n+\n+    def test_build_external(self) -> None:\n+        \"\"\"server_name is used over host\"\"\"\n+        assert (\n+            self._build(\"index\", base_url=\"untrusted.test\", external=True)\n+            == \"http://app.test/\"\n+        )\n+\n \n def test_server_name_casing():\n     m = r.Map([r.Rule(\"/\", endpoint=\"index\", subdomain=\"foo\")])\n"
SLOTS = {
    "AX_S2__marshmallow_3082": {
        "repo": "marshmallow-code/marshmallow",
        "base": "d08471b17880c62b789971ada638707a11d3f8d4",
        "mod": "marshmallow",
        "dep": "simplejson",
        "pytest": "tests/test_fields.py::TestPluckFiekd::test_pluck_empty_data_key",
        "diff": S2_DIFF,
        "test_patch": TEST_PATCH_S2,
    },
    "AX_S5__werkzeug_3215": {
        "repo": "pallets/werkzeug",
        "base": "1b00618e787f40dfb21eba29caf8f8be7c8e1d93",
        "mod": "werkzeug",
        "dep": "ephemeral_port_reserve",
        "pytest": "tests/test_routing.py -k \"test_build_external or test_build_relative\"",
        "diff": S5_DIFF,
        "test_patch": TEST_PATCH_S5,
    },
}


def sh(cmd, timeout=300):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
    return p.returncode, ((p.stdout or "") + (p.stderr or ""))[-2000:]


def run_pytest(work, pyenv, node):
    cmd = ("cd " + work + " && " + pyenv + " python -m pytest " + node
           + " -v --tb=short -W ignore::PendingDeprecationWarning -W ignore::DeprecationWarning"
           + " -p no:cacheprovider -p no:unraisableexception > pytest_out.txt 2>&1; echo PYTEST_RC=$?; tail -15 pytest_out.txt")
    return sh(cmd, timeout=300)


def regrade(tag, s):
    work = "/tmp/duck6_" + tag
    sh("rm -rf " + work + " && mkdir -p " + work)
    url = "https://github.com/" + s["repo"] + "/archive/" + s["base"] + ".tar.gz"
    print("FETCH " + tag + " " + url, flush=True)
    try:
        urllib.request.urlretrieve(url, work + "/src.tgz")
    except Exception as e:
        print("FETCH-FAIL " + tag + " " + str(e)[:200], flush=True)
        return "fetch-fail"
    sh("tar xzf " + work + "/src.tgz -C " + work + " --strip-components=1", timeout=120)
    sh("cd " + work + " && pip install -q -e . --no-deps 2>&1 | tail -1", timeout=300)
    sh("pip install -q pytest pytest-timeout " + s["dep"] + " 2>&1 | tail -1", timeout=300)
    open(work + "/test_patch.diff", "w").write(s["test_patch"] if s["test_patch"].endswith("\n") else s["test_patch"] + "\n")
    trc, tout = sh("cd " + work + " && git apply test_patch.diff 2>&1; echo TEST_APPLIED_RC=$?", timeout=60)
    print("TEST-APPLY " + tag + " " + tout[-200:], flush=True)
    if "TEST_APPLIED_RC=0" not in tout:
        print("TESTPATCH-FAIL " + tag, flush=True)
        return "testpatch-fail"
    pyenv = "PYTHONPATH=" + work + ":" + work + "/src"
    mrc, mout = sh("cd " + work + " && " + pyenv + " python -c \"import " + s["mod"] + "; print(" + s["mod"] + ".__file__)\" 2>&1 | tail -2", timeout=60)
    print("MODFILE " + tag + " " + mout[-160:], flush=True)
    if (work + "/") not in mout:
        print("SHADOW-FAIL " + tag, flush=True)
        return "shadow-fail"
    brc, bout = run_pytest(work, pyenv, s["pytest"])
    import re as _re
    m = _re.search(r"PYTEST_RC=(\d+)", bout)
    base_rc = m.group(1) if m else "?"
    print("BASE-RESULT " + tag + " pytest_rc=" + base_rc + " " + bout[-500:], flush=True)
    with open(work + "/fix.diff", "w") as f:
        f.write(s["diff"] if s["diff"].endswith("\n") else s["diff"] + "\n")
    arc, aout = sh("cd " + work + " && git apply fix.diff 2>&1; echo APPLY_RC=$?", timeout=60)
    print("APPLY " + tag + " " + aout[-300:], flush=True)
    prc, pout = run_pytest(work, pyenv, s["pytest"])
    m2 = _re.search(r"PYTEST_RC=(\d+)", pout)
    patched_rc = m2.group(1) if m2 else "?"
    print("PATCHED-RESULT " + tag + " pytest_rc=" + patched_rc + " " + pout[-500:], flush=True)
    open(OUT_DIR + "/" + tag + ".blocks", "w").write(s["diff"])
    open(OUT_DIR + "/" + tag + ".diff", "w").write(s["diff"])
    open(OUT_DIR + "/" + tag + ".reply.txt", "w").write("BANKED-DIFF-REGRADE (model-free; bytes from duck6-slice2 run 46315235536, no model call)\n")
    open(OUT_DIR + "/" + tag + ".pytest.txt", "w").write(
        "=== BASE (unpatched) pytest_rc=" + base_rc + " ===\n" + bout
        + "\n\n=== PATCHED (banked model diff) pytest_rc=" + patched_rc + " ===\n" + pout + "\n")
    verdict = "base_rc=" + base_rc + " patched_rc=" + patched_rc
    print("REGRADE-RESULT " + tag + " " + verdict, flush=True)
    return verdict


results = {}
for _tag, _s in SLOTS.items():
    try:
        results[_tag] = regrade(_tag, _s)
    except Exception as e:
        print("REGRADE-FAIL " + _tag + " " + str(e)[:300], flush=True)
        results[_tag] = "error"
print("STAGEA-RESULTS " + str(results), flush=True)
