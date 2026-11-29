# F10-V2-BASEPROOF-V4 (model-free; zero model spend). Replaces cpu/duck-rail-test/stagea_6.py
# on branch f10-v2-baseproof-v4 (branch-from-apex6-v1 133150af). Pre-reg scratch/apex-fix/F10-prereg.json
# (same theory; v1 VOID banked scratch/apex-fix/F10-verdict.json: my truncated unified test_patch).
# Fix-forward: test change applied via python single-line SEARCH/REPLACE (no unified-diff fragility);
# then BASE scoped pytest (expect FAIL), python apply of 3 banked blocks (bytes identical to
# run 46320541106 AX_V2__redis_11108.blocks 1560B) + PATCHED scoped pytest. Outputs to /tmp/duck6_out/.
import os
import subprocess
import urllib.request

OUT_DIR = "/tmp/duck6_out"
os.makedirs(OUT_DIR, exist_ok=True)

TEST_SEARCH = "        consumer.backend.client.mget.assert_called_once()\n        consumer._pubsub.subscribe.assert_called_once()\n        consumer._pubsub.connection.register_connect_callback.assert_not_called()"
TEST_REPLACE = "        # read once before subscribing and once more after (#11089)\n        assert consumer.backend.client.mget.call_count == 2\n        consumer._pubsub.subscribe.assert_called_once()\n        consumer._pubsub.connection.register_connect_callback.assert_not_called()"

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
    sh("cd " + work + " && pip install -q -e . 2>&1 | tail -1", timeout=600)
    sh("pip install -q pytest pytest-timeout redis fakeredis case pytest-asyncio 2>&1 | tail -1", timeout=300)
    sh("pip install -q fastapi starlette==0.37.2 httpx==0.27.2 pytest-mock 2>&1 | tail -1", timeout=300)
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
    tpath = work + "/t/unit/backends/test_redis.py"
    try:
        tcontent = open(tpath).read()
    except Exception:
        print("READ-FAIL " + tag + " test file", flush=True)
        return "read-fail-test"
    n0 = tcontent.count(TEST_SEARCH)
    if n0 != 1:
        print("TEST-SEARCH-MISS " + tag + " n=" + str(n0), flush=True)
        return "test-search-miss n=" + str(n0)
    open(tpath, "w").write(tcontent.replace(TEST_SEARCH, TEST_REPLACE, 1))
    print("TEST-APPLY " + tag + " TEST_APPLIED_RC=0 (python single-line replace)", flush=True)
    _, bout = run_pytest(work, pyenv, SLOT["pytest"])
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
    _, pout = run_pytest(work, pyenv, SLOT["pytest"])
    m2 = _re.search(r"PYTEST_RC=(\d+)", pout)
    patched_rc = m2.group(1) if m2 else "?"
    print("PATCHED-RESULT " + tag + " pytest_rc=" + patched_rc + " " + pout[-800:], flush=True)
    open(OUT_DIR + "/" + tag + ".blocks", "w").write(
        "FILE: celery/backends/redis.py\n<<<< SEARCH\n" + SEARCH1 + "\n======\n" + REPLACE1 + "\n>>>>>>\n"
        + "FILE: celery/backends/redis.py\n<<<< SEARCH\n" + SEARCH2 + "\n======\n" + REPLACE2 + "\n>>>>>>\n"
        + "FILE: celery/backends/redis.py\n<<<< SEARCH\n" + SEARCH3 + "\n======\n" + REPLACE3 + "\n>>>>>>\n")
    open(OUT_DIR + "/" + tag + ".reply.txt", "w").write("BANKED-V2-BASEPROOF-V2 (model-free; 3 blocks identical to run 46320541106 AX_V2__redis_11108.blocks 1560B; test via python replace; no model call)\n")
    open(OUT_DIR + "/" + tag + ".pytest.txt", "w").write(
        "=== BASE (test change applied, unpatched) pytest_rc=" + base_rc + " ===\n" + bout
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
