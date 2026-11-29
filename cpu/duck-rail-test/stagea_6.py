# F11d-V1GOLD-V2 (model-free; zero model spend). Replaces cpu/duck-rail-test/stagea_6.py
# on branch f11d-v1gold-v2 (branch-from-apex6-v1 133150af). Pre-reg scratch/apex-fix/F11-prereg.json.
# Vault re-open #2 post-filing, microscope-only. Single slot blackd_5732: tarball-at-base
# a12e95913f5181f357f210207ea2c37f6b970174 + test_patch apply (new no-newline test) + BASE
# scoped pytest (expect FAIL) + git apply blackd partition fix + PATCHED scoped pytest.
import os, subprocess, urllib.request
OUT_DIR = "/tmp/duck6_out"
os.makedirs(OUT_DIR, exist_ok=True)
TEST_PATCH = """diff --git a/tests/test_blackd.py b/tests/test_blackd.py
index 53c1e6fa26a..b99620819bb 100644
--- a/tests/test_blackd.py
+++ b/tests/test_blackd.py
@@ -253,6 +253,17 @@ async def test_blackd_skip_first_source_line(self) -> None:
         self.assertEqual(response.status, 200)
         self.assertEqual(await response.read(), expected_result)
 
+    async def test_blackd_skip_first_source_line_without_newline(self) -> None:
+        for source in (b"Header will be skipped", b"x=1", b""):
+            with self.subTest(source=source):
+                response = await self.client.post(
+                    "/",
+                    data=source,
+                    headers={blackd.SKIP_SOURCE_FIRST_LINE: "true"},
+                )
+                self.assertEqual(response.status, 204)
+                self.assertEqual(await response.read(), b"")
+
     async def test_blackd_skip_first_source_line_with_diff(self) -> None:
"""
FIX_DIFF = """diff --git a/src/blackd/__init__.py b/src/blackd/__init__.py
index a60cd6776ef..1e6935cb2a4 100644
--- a/src/blackd/__init__.py
+++ b/src/blackd/__init__.py
@@ -180,9 +180,8 @@ async def handle(
 
         header = ""
         if mode.skip_source_first_line:
-            first_newline_position: int = req_str.find("\\n") + 1
-            header = req_str[:first_newline_position]
-            req_str = req_str[first_newline_position:]
+            first_line, newline, req_str = req_str.partition("\\n")
+            header = first_line + newline
 
         only_diff = bool(request.headers.get(DIFF_HEADER, False))
         formatted_str = await format_code(
"""
SLOT = {"repo": "psf/black", "base": "a12e95913f5181f357f210207ea2c37f6b970174", "mod": "blackd", "pytest": "tests/test_blackd.py -k test_blackd_skip_first_source_line_without_newline"}
def sh(cmd, timeout=300):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
    return p.returncode, ((p.stdout or "") + (p.stderr or ""))[-3000:]
def run_pytest(work, pyenv, node):
    cmd = ("cd " + work + " && " + pyenv + " python -m pytest " + node + " -v --tb=short -W ignore -p no:cacheprovider > pytest_out.txt 2>&1; echo PYTEST_RC=$?; tail -20 pytest_out.txt")
    return sh(cmd, timeout=300)
def fixfwd(tag, s):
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
    sh("cd " + work + " && pip install -q -e . 2>&1 | tail -1", timeout=600)
    sh("pip install -q pytest pytest-timeout aiohttp 2>&1 | tail -1", timeout=300)
    tpath = work + "/tests/test_blackd.py"
    try:
        tcontent = open(tpath).read()
    except Exception:
        print("READ-FAIL " + tag + " test file", flush=True)
        return "read-fail-test"
    anchor = "    async def test_blackd_skip_first_source_line_with_diff"
    if tcontent.count(anchor) != 1:
        print("TEST-ANCHOR-MISS " + tag + " n=" + str(tcontent.count(anchor)), flush=True)
        return "test-anchor-miss"
    new_test = """    async def test_blackd_skip_first_source_line_without_newline(self) -> None:
        for source in (b"Header will be skipped", b"x=1", b""):
            with self.subTest(source=source):
                response = await self.client.post(
                    "/",
                    data=source,
                    headers={blackd.SKIP_SOURCE_FIRST_LINE: "true"},
                )
                self.assertEqual(response.status, 204)
                self.assertEqual(await response.read(), b"")

"""
    open(tpath, "w").write(tcontent.replace(anchor, new_test + anchor, 1))
    print("TEST-APPLY " + tag + " TEST_APPLIED_RC=0 (python insert)", flush=True)
    pyenv = "PYTHONPATH=" + work + ":" + work + "/src"
    _, mout = sh("cd " + work + " && " + pyenv + " python -c \"import " + s["mod"] + "; print(" + s["mod"] + ".__file__)\" 2>&1 | tail -2", timeout=60)
    print("MODFILE " + tag + " " + mout[-200:], flush=True)
    if (work + "/") not in mout:
        print("SHADOW-FAIL " + tag, flush=True)
        return "shadow-fail"
    _, bout = run_pytest(work, pyenv, SLOT["pytest"])
    import re as _re
    m = _re.search(r"PYTEST_RC=(\d+)", bout)
    base_rc = m.group(1) if m else "?"
    print("BASE-RESULT " + tag + " pytest_rc=" + base_rc + " " + bout[-800:], flush=True)
    open(work + "/fix.diff", "w").write(FIX_DIFF if FIX_DIFF.endswith("\n") else FIX_DIFF + "\n")
    _, aout = sh("cd " + work + " && git apply fix.diff 2>&1; echo APPLY_RC=$?", timeout=60)
    print("APPLY " + tag + " " + aout[-300:], flush=True)
    if "APPLY_RC=0" not in aout:
        print("APPLY-FAIL " + tag, flush=True)
        return "apply-fail"
    _, pout = run_pytest(work, pyenv, SLOT["pytest"])
    m2 = _re.search(r"PYTEST_RC=(\d+)", pout)
    patched_rc = m2.group(1) if m2 else "?"
    print("PATCHED-RESULT " + tag + " pytest_rc=" + patched_rc + " " + pout[-800:], flush=True)
    open(OUT_DIR + "/" + tag + ".diff", "w").write(FIX_DIFF)
    open(OUT_DIR + "/" + tag + ".reply.txt", "w").write("V1-GOLD (model-free; blackd partition fix from PR #5732; vault re-open post-filing microscope-only)\n")
    open(OUT_DIR + "/" + tag + ".pytest.txt", "w").write("=== BASE ===\n" + bout + "\n\n=== PATCHED ===\n" + pout + "\n")
    verdict = "base_rc=" + base_rc + " patched_rc=" + patched_rc
    print("FIXFWD-RESULT " + tag + " " + verdict, flush=True)
    return verdict
results = {}
try:
    results["AX_V1__blackd_5732"] = fixfwd("AX_V1__blackd_5732", SLOT)
except Exception as e:
    print("FIXFWD-FAIL AX_V1__blackd_5732 " + str(e)[:300], flush=True)
    results["AX_V1__blackd_5732"] = "error"
print("STAGEA-RESULTS " + str(results), flush=True)
