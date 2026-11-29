# F10-V2-BASEPROOF (model-free; zero model spend). Replaces cpu/duck-rail-test/stagea_6.py
# on branch f10-v2-baseproof (branch-from-apex6-v1 133150af). Pre-reg scratch/apex-fix/F10-prereg.json.
# Single slot redis_11108: tarball-at-base + test_patch apply + BASE scoped pytest (expect FAIL),
# python SEARCH/REPLACE apply of 3 banked blocks (bytes identical to scratch/apex-fix/V2-banked.blocks
# from run 46320541106 artifact, 1560B) + PATCHED scoped pytest. Outputs to /tmp/duck6_out/.
import os
import subprocess
import urllib.request

OUT_DIR = "/tmp/duck6_out"
os.makedirs(OUT_DIR, exist_ok=True)

TEST_PATCH = """--- a/t/unit/backends/test_redis.py
+++ b/t/unit/backends/test_redis.py
@@ -683,10 +683,35 @@ def test__reconnect_pubsub_without_state_change(self):
         consumer.start('initial')
         consumer.backend._set_with_state(b'celery-task-meta-initial', json.dumps(meta), states.SUCCESS)
         consumer._reconnect_pubsub()
-        consumer.backend.client.mget.assert_called_once()
+        # read once before subscribing and once more after (#11089)
+        assert consumer.backend.client.mget.call_count == 2
         consumer._pubsub.subscribe.assert_called_once()
         consumer._pubsub.connection.register_connect_callback.assert_not_called()

+    def test__reconnect_pubsub_reads_meta_stored_during_subscribe(self):
+        # A result stored after the pre-subscribe meta read but before
+        # the subscription is live is never published to this consumer;
+        # the reconnect must read the metas once more after subscribing
+        # or the waiter times out on a stored SUCCESS (#11089).
+        meta = {'task_id': 'initial', 'status': states.SUCCESS}
+        consumer = self.get_consumer()
+        consumer.start('initial')
+        fresh = consumer.backend.client.pubsub()
+        consumer.backend.client.pubsub = Mock(return_value=fresh)
+
+        def subscribe(*args):
+            consumer.backend._set_with_state(
+                b'celery-task-meta-initial', json.dumps(meta),
+                states.SUCCESS)
+
+        fresh.subscribe = subscribe
+        consumer._reconnect_pubsub()
+        assert consumer.backend.client.mget.call_count == 2
+        # the stored SUCCESS was delivered, so the task left the wait set
+        assert consumer.subscribed_to == set()
+        fresh.unsubscribe.assert_called_once_with(
+            b'celery-task-meta-initial')
+
     def test__reconnect_pubsub_redis_py_below_5_3_compat(self):
         \"\"\"Regression test for celery#10294.
"""

SEARCH1 = "        super().on_after_fork()\n\n    def _reconnect_pubsub(self):"
REPLACE1 = "        super().on_after_fork()\n\n    def _read_subscribed_metas(self):\n        if self.subscribed_to:\n            metas = self.backend.client.mget(self.subscribed_to)\n            metas = [meta for meta in metas if meta]\n            for meta in metas:\n                self.on_state_change(self._decode_result(meta), None)\n\n    def _reconnect_pubsub(self):"

SEARCH2 = "            self.backend.client.connection_pool.reset()\n            # task state might have changed when the connection was down so we\n            # retrieve meta for all subscribed tasks before going into pubsub mode\n            if self.subscribed_to:\n                metas = self.backend.client.mget(self.subscribed_to)\n                metas = [meta for meta in metas if meta]\n                for meta in metas:\n                    self.on_state_change(self._decode_result(meta), None)\n            self._pubsub = self.backend.client.pubsub("
REPLACE2 = "            self.backend.client.connection_pool.reset()\n            self._read_subscribed_metas()\n            self._pubsub = self.backend.client.pubsub("

SEARCH3 = "            if self.subscribed_to:\n                self._pubsub.subscribe(*self.subscribed_to)\n            else:"
REPLACE3 = "            if self.subscribed_to:\n                self._pubsub.subscribe(*self.subscribed_to)\n                self._read_subscribed_metas()\n            else:"

FIX_BLOCKS = [
    ("celery/backends/redis.py", SEARCH1, REPLACE1),
    ("celery/backends/redis.py", SEARCH2, REPLACE2),
    ("celery/backends/redis.py", SEARCH3, REPLACE3),
]

SLOT = {
    "repo": "celery/celery",
    "base": "ebfd0de41a7fc1a6f7960e70a296a1efa3413524",
    "mod": "celery",
    "fmod": "celery.backends.redis",
    "pytest": "t/unit/backends/test_redis.py -k test__reconnect_pubsub_without_state_change",
    "pytest_full": "t/unit/backends/test_redis.py -k reconnect_pubsub",
}


def sh(cmd, timeout=300):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
    return p.returncode, ((p.stdout or "") + (p.stderr or ""))[-3000:]


def run_pytest(work, pyenv, node):
    cmd = ("cd " + work + " && PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 " + pyenv
           + " python -m pytest " + node
           + " -v --tb=short -W ignore::PendingDeprecationWarning -W ignore::DeprecationWarning"
           + " -p no:cacheprovider -p no:unraisableexception > pytest_out.txt 2>&1; echo PYTEST_RC=$?; tail -20 pytest_out.txt")
    return sh(cmd, timeout=300)


def baseproof(tag, s):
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
    sh("pip install -q pytest pytest-timeout redis fakeredis case pytest-asyncio 2>&1 | tail -1", timeout=300)
    sh("pip install -q fastapi starlette==0.37.2 httpx==0.27.2 pytest-mock 2>&1 | tail -1", timeout=300)
    open(work + "/test_patch.diff", "w").write(TEST_PATCH if TEST_PATCH.endswith("\n") else TEST_PATCH + "\n")
    _, tout = sh("cd " + work + " && git apply test_patch.diff 2>&1; echo TEST_APPLIED_RC=$?", timeout=60)
    print("TEST-APPLY " + tag + " " + tout[-300:], flush=True)
    if "TEST_APPLIED_RC=0" not in tout:
        print("TESTPATCH-FAIL " + tag, flush=True)
        return "testpatch-fail"
    pyenv = "PYTHONPATH=" + work + ":" + work + "/src"
    open(work + "/conftest.py", "w").write("import inspect as _i\n_i.getargspec = getattr(_i, 'getargspec', _i.getfullargspec)\n")
    _, mout = sh("cd " + work + " && " + pyenv + " python -c \"import " + s["mod"] + "; print(" + s["mod"] + ".__file__)\" 2>&1 | tail -2", timeout=60)
    print("MODFILE " + tag + " " + mout[-200:], flush=True)
    if (work + "/") not in mout:
        print("SHADOW-FAIL " + tag, flush=True)
        return "shadow-fail"
    _, mout2 = sh("cd " + work + " && " + pyenv + " python -c \"import " + s["fmod"] + "; print(" + s["fmod"] + ".__file__)\" 2>&1 | tail -2", timeout=60)
    print("MODFILE2 " + tag + " " + mout2[-200:], flush=True)
    if (work + "/") not in mout2:
        print("SHADOW-FAIL-FILE " + tag, flush=True)
        return "shadow-fail-file"
    _, bout = run_pytest(work, pyenv, SLOT["pytest_full"])
    import re as _re
    m = _re.search(r"PYTEST_RC=(\d+)", bout)
    base_rc = m.group(1) if m else "?"
    print("BASE-RESULT " + tag + " pytest_rc=" + base_rc + " " + bout[-800:], flush=True)
    applied = 0
    for (path, search, repl) in FIX_BLOCKS:
        fp = work + "/" + path
        try:
            content = open(fp).read()
        except Exception:
            print("READ-FAIL " + tag + " " + path, flush=True)
            return "read-fail"
        n = content.count(search)
        if n != 1:
            print("SEARCH-MISS " + tag + " " + path + " n=" + str(n) + " block " + str(applied + 1) + "/3", flush=True)
            return "search-miss n=" + str(n)
        open(fp, "w").write(content.replace(search, repl, 1))
        applied += 1
    print("APPLY " + tag + " APPLY_RC=0 3/3 blocks applied", flush=True)
    _, pout = run_pytest(work, pyenv, SLOT["pytest_full"])
    m2 = _re.search(r"PYTEST_RC=(\d+)", pout)
    patched_rc = m2.group(1) if m2 else "?"
    print("PATCHED-RESULT " + tag + " pytest_rc=" + patched_rc + " " + pout[-800:], flush=True)
    open(OUT_DIR + "/" + tag + ".blocks", "w").write(
        "FILE: celery/backends/redis.py\n<<<< SEARCH\n" + SEARCH1 + "\n======\n" + REPLACE1 + "\n>>>>>>\n"
        + "FILE: celery/backends/redis.py\n<<<< SEARCH\n" + SEARCH2 + "\n======\n" + REPLACE2 + "\n>>>>>>\n"
        + "FILE: celery/backends/redis.py\n<<<< SEARCH\n" + SEARCH3 + "\n======\n" + REPLACE3 + "\n>>>>>>\n")
    open(OUT_DIR + "/" + tag + ".reply.txt", "w").write("BANKED-V2-BASEPROOF (model-free; 3 blocks identical to run 46320541106 AX_V2__redis_11108.blocks 1560B; no model call)\n")
    open(OUT_DIR + "/" + tag + ".pytest.txt", "w").write(
        "=== BASE (test_patch applied, unpatched) pytest_rc=" + base_rc + " ===\n" + bout
        + "\n\n=== PATCHED (banked 3-block fix) pytest_rc=" + patched_rc + " ===\n" + pout + "\n")
    verdict = "base_rc=" + base_rc + " patched_rc=" + patched_rc + " applied=3/3"
    print("FIXFWD-RESULT " + tag + " " + verdict, flush=True)
    return verdict


results = {}
try:
    results["AX_V2__redis_11108"] = baseproof("AX_V2__redis_11108", SLOT)
except Exception as e:
    print("FIXFWD-FAIL AX_V2__redis_11108 " + str(e)[:300], flush=True)
    results["AX_V2__redis_11108"] = "error"
print("STAGEA-RESULTS " + str(results), flush=True)
