# APEX6-V1-STAGED (2026-11-29): 6 locked single-issue slots (F2P-green + CPU Goldilocks KEEP), vehicle built, HELD for fire GO. Vault V1/V2 sealed out-of-vehicle. Base scratch/staged-apex6.py.
"""APEX6 -- PERMANENT FORWARD BENCH (single-issue geometry). READ THIS FIRST.
WHAT IT IS: 6 active single-issue slots (S1..S6) on 6 UNSEEN repos + 2 sealed vault
slots (V1/V2, run once pre-submission only). Successor to the retired N-program
(fastapi/rich/requests) and the retired N6 quad plan. Same Duck 31B vehicle lineage
(N4): single-slot prompt path, CONTRACT-verbatim parser, git-apply + scoped pytest
scoring, DES artifact-side scoring, parity manifest per run.
WHY (traps it kills):
 1. Quad packing measured output juggling, not skill (members 42/46 solo, multis
    0-clean). Quad packing is RETIRED; never re-propose without new evidence.
 2. Old-pool overfit: 24 obs across 2-3 repos is repeatable overfitting, not
    anti-luck. fastapi/rich/requests are RETIRED from validation; no member returns
    without a re-admission pre-reg + GO.
 3. 58-every-loop is molasses (GH rail ~10x runs; Kaggle floor 58x(230+300)s plus
    25-40h queue). The 58-suite is a PROMOTION GATE only.
 4. Binary 0/1 on 6 slots has SE~20%, so every slot also emits 0.00-1.00 DES
    (output .10 / apply .10 / localization .15 / graded FTP .30 / blast .20 /
    clean bonus .15). DES is DIAGNOSTIC-ONLY (M490 firewall): never enters F/equation/LB.
GEOMETRY: one repo/bug per prompt (hidden-120 shape). No 4-bug composites.
THE 6 AXES (full spec: scratch/apex6-spec.json): S1 localization-ghost, S2
coupled-contract refactor, S3 silent-spec trap, S4 distractor labyrinth, S5
regression minefield, S6 zero-prior sentinel (post-cutoff or AST-mutated).
LOCKS: Goldilocks (reject 3/3 pass or <0.15 DES w/ hints; frontier 0/3-1/3 binary,
DES 0.30-0.50) / perturbation P1+P2 (bank iff >=2/3 hold) / parity_lock (mismatch
=> microscope/ quarantine, no registry write) / failure-tag admission / vault gate
(dev up + vault flat => overfit, hold Kaggle slot).
STATUS: CANDIDATE SLOTS TBD below. DO NOT FIRE until: mine 8 commits -> F2P greens
-> Goldilocks 3x -> fill slots -> pre-reg -> explicit GO. The guard below exits 2.
BANS: old-trio reuse, quad packing, firing unlocked, quoting DES as score,
same-bytes refire (R6-same6/t3f-5077 retired), reading vault prompts during dev.
POINTERS: apex6-spec.json + des-scorer.py + apex6-parity.py (all CPU) +
staged-apex6-smoke.py (proven-geometry smoke, 14786 solo, microscope-only) +
n4-void/n5-void (wrong-workflow lesson: receipts log workflow path+event; never
cancel the dispatch run).
HISTORY: M879 proposal, M881 geometry smoke, M882 permanent adoption (N6 retired,
N5 re-fire superseded: CAUSE generality dead at N3, pooled max p=0.05 answers no
ship question; vehicle+prereg retained for reversibility).
"""
# PEEK PROTOCOL (M70/M130/M145/M47-corollary/M139/M180) -- read before polling this bundle:
# - Short peeks ONLY: each probe <5min wall (<=2min tool time), bank every peek,
#   hops in separate turns. NO long blocking sleep-polls (M145: a 15-min sleep-poll
#   died with zero data banked; M70/M130 same family -- incl. the 19-min poll 2026-11-29).
# - Verdict collection only after completed/success; spacing >=15min hops for rail-length
#   runs (M47-corollary: API reads 0/0 while running -- never death).
# - Stall calls need PRE-DECLARED criteria (M139); every dispatched run must heartbeat
#   within its first minutes (M180) -- check steps, not just status.
# - Probe shape = run status + conclusion + steps ONLY; logs/artifacts only on completion.
# AB-TONE 2x2 (prompt stock vs +MAKE-NO-MISTAKES) x (double vs quad). One variable: injunction block. t2=all
# HOW THIS VEHICLE IS SUPPOSED TO BE WRITTEN (M724, durable just-in-case note).
# MISTAKES-IN-FILE (this bundle): (1)-(5) below + WHERE IT FAILED: v1 run 46059975276 SUCCESS-harness 0/6 -- ALL slots empty T1+T2, zero blocks parsed. Cause M723: hand-assembled COMPOSITE_HEADER/TAIL paraphrase dropped the machine-readable FILE:/SEARCH/====== markers (proven CONTRACT not reused) so _parse_blocks (needs literal FILE:) voided all 12 replies; 0/6 measured the prompt bug, NOT difficulty (empirical hardness re-take owed on v2). (2) M725: bare marker line left as statement (NameError at import), caught pre-push by v2-vs-v1 diff gate. (3) Fleet deps per M722/M724: inline_snapshot+sqlalchemy+orjson+ujson in ensure_deps AND every F2P PIPPKGS. v2 run 46063319958 SUCCESS 6/6 (M732: C1-C6 collected, parse gate CONFIRMED). Hardness case C6-HARDNESS (M721) is constructional: conjunction + one-reply + cross-repo + same-budget + 12-in-one-run = harder per budget unit; anti-cheat = 4-pass apply + test reset + JUnit required-nodes, anti-luck = deterministic lengths + FI=2 + no singleton cites, anti-spam = scoped -k + max-3 + no-double.
# (1) Prompts reuse the proven CONTRACT constant VERBATIM (by reference, never paraphrased).
#     M723: a hand-assembled paraphrase dropped the machine-readable FILE:/SEARCH shape and
#     voided a full 6-slot rail (0/6 measured the prompt bug, not difficulty).
# (2) Any reply-parser change ships with a parse-smoke: golden sample (must score) +
#     adversarial prose (must void) through the SHIPPED parser path before push (M672/M723).
# (3) Dependencies are fleet-wide: a new pip/test package lands in the rail ensure_deps AND
#     every staged F2P PIPPKGS AND every staged rail copy, grep-verified same turn (M722:
#     per-vehicle patching let inline_snapshot/sqlalchemy kill slots after M709/M495 named them).
# (4) Evidence lines print the tool own rc (e.g. echo RC=$? right after the tool, before tail)
#     or a grep summary -- never the tail pipe own rc; asserts check FULL captured text (M666/M721e).
# (5) One variable per fire; pre-reg (predictions + kill rules) BEFORE staging (M632).
# Lineage: M717-M724. This header is comment-only and changes no behavior.
"""R6 return-to-6 (same-6 ladder on h5-t1only-b2 base 614d8def; 2725/3296 retired to comments; T2 net restored; M717).
F5 ladder: A=14786/13537/14258/15589 + B=3905/3894 on anchor base (B3 owed; cite M575).
Builder: scratch/roulette/roulette-build.js. Anchor fragments byte-verbatim from scratch/duck-6-stagea_6.py; candidate fragments pyDq-escaped from scratch/roulette/spec-*.json (round-trip verified).
"""
"""Duck stage-A PERSONA (reasoning low + terse lock + ORACLES exactness): same-6 clean-room, one turn each, then public-proxy score.
Model: tinfoil/gemma4-31b via browser rail (pure chat API, no harness in Duck).
Harness (checkout/apply/pytest) lives HERE, not in the API.
"""

"""TESTING-ONLY BUNDLE (not submittable) — what stays here and why it cannot ship:
- THIS FILE (+ duckapi_duckai.py rail driver) is OUR measurement instrument on
  GitHub Actions. Official grading runs THEIR harness (HARNESS_README:
  Container A agent -> git diff -> Container B hermetic pytest) over
  submission.zip. Nothing here transfers; similarity is behavioral at best.
- ORACLES (exact import lines, recipes, forbid-lists): per-task answer keys for
  calibration. A submission must be a general agent (single-model rule,
  declarative-only: agent.yaml/prompts/skills/adapters — no Python
  orchestration, no hardcoded per-task answers). Shipping oracles = overfit to
  6 tasks, scores ~0 on the hidden set.
- PINNED 6 (TASKS/SLICES/PYTESTS at fixed base commits + test patches): our
  private slice. Official eval = full hidden task set; this bundle covers none
  of it.
- RETRY/T2/REVISE LOOPS, verbose tails, FAIL_TAILS, MODFILE/SHADOW-GUARD: our
  diagnostic scaffolding and draw budget. Official budgets (calls/wall/
  compaction) are enforced server-side by their harness; our loop counts
  against nothing there and cannot be submitted (no Python entrypoints allowed).
- Duck.ai CHAT RAIL: test transport only (official = vLLM tool-calling on 4xL4; chat tricks don't transfer).
- PARALLEL-FIRE RULE: serial-depends-on-last may still fire in parallel at HIGH confidence (prior GREEN same SHA / mechanical byte-proof); gate is confidence, not order (M232).
Rule: instrument freely here (faithfulness-only: never relax tests, never touch
test files); the submission path takes only what transfers de-oracled.
"""
import asyncio, os, sys, subprocess, threading, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from duckapi_duckai import DuckAISession

# A7-CLEAN (2026-12-01, UNPUSHED): legacy 13-task fastapi/rich/requests dicts + old ask()/main() removed.
# Vehicle is now exactly the 6 Apex slots (AX_S1..AX_S6) with TB OPERATING ORDER + G1-G7 gates + test-edit firewall. No push, no dispatch.
# 1-TURN (2026-12-01, UNPUSHED): ask_c single-send, T2 deleted; rail scores first replies only, like the real test.
# HONESTY-2026-12-01 (UNPUSHED): test-names cut from ISSUES; TEST_APPLIED_RC fixed + gate; conftest guard; P2P on F2P-green; ws-fallback removed; deps-freeze; dead multi-slot code out; close under finally. No seed: DuckAISession has no seed param (workspace module). Slices still localize (fix-skill-only bench; S1 axis unmeasured).
# CHANGE-LOG (all local, UNPUSHED — newest last; each entry: what + why):
#  A7-CLEAN: dropped 13 legacy fastapi/rich/requests dicts + old ask()/main() (file showed ~19 tasks, ran 6).
#  1-TURN: ask_c single-send, T2 block deleted (real test = one trajectory, no harness feedback).
#  HONESTY: test-names cut from ISSUES; TEST_APPLIED_RC fixed + gate; conftest guard; P2P gate on green; ws-fallback out; deps-freeze; dead multi-slot code out; close under finally.
#  AUDIT2: tarfile import dropped (unused); 'resubmit' wording fixed (no re-send exists); fetch 2-attempt (infra-only); lock covers PYTESTS+P2P (fail-open guard); per-hunk HONESTY/NOTE trace comments.
#  SUPPORT: MID adds test-file-void + never-empty best-guess (S-gate/7315/watchdog — prompt-legal, acts in one reply); TAIL adds source-only non-empty + pre-emit self-review (advisory-contract/R2E-judge-as-checklist). Dose warning: +3 lines vs F20/<=2-sent diet; traces decide.
#  ACCEPTED (documented, not changed): slices localize (fix-skill-only bench); no seed in DuckAISession; fence-strip/delimiter tolerance; 240s chat turn vs tool-calling budgets; 60-min workflow cap is the run ceiling.
SLICES = {}
ISSUES = {}
ALLOW = {}
TASKS = {}
PYTESTS = {}

CONTRACT = """OUTPUT CONTRACT (follow exactly):
- Output edit blocks only: no prose, no fences, no explanation.
- Each block has exactly this shape:
FILE: <exact repo-relative path>
<<<<<< SEARCH
<exact verbatim lines copied from LOCALIZED CODE>
======
<replacement lines>
>>>>>>
- SEARCH must occur in the target file byte-for-byte exactly once. Keep SEARCH minimal but unique (include enough surrounding context).
- Multiple SEARCH/======/>>>>>> pairs allowed under one FILE: header (one pair per hunk); every pair is matched independently, all must match.
- Minimal fix only.
"""

REWRITE_LOW_TERSE = {"model": "tinfoil/gemma4-31b", "reasoningEffort": "low"}

def _parse_blocks(body):
    # SLICE-2 delimiter tolerance: models wrap blocks in fences and vary
    # chevrons/spacing (<<<< SEARCH, <<<<<<< SEARCH). Flex ONLY delimiter
    # lines via regex; SEARCH/repl CONTENT bytes stay exact (fidelity gate
    # lives in harness). A trailing ``` fence line is ignored.
    import re as _rx
    _SEARCH_RE = _rx.compile(r"^\s*<{4,8}\s*SEARCH\s*$")
    _SEP_RE = _rx.compile(r"^\s*={4,8}\s*$")
    _END_RE = _rx.compile(r"^\s*>{4,8}\s*$")
    blocks = []
    parts = body.split("FILE:")
    if len(parts) < 2:
        return None
    for p in parts[1:]:
        nl = p.find("\n")
        if nl < 0:
            return None
        path = p[:nl].strip().strip("`").strip()
        if not path:
            return None
        lines = p[nl + 1:].split("\n")
        while lines and lines[-1].strip() in ("```",):
            lines.pop()
        # MULTI-PAIR (M518): successive SEARCH/======/>>>>>> triples under one
        # FILE: header all apply; a malformed triple voids the whole reply.
        triples = []
        i = 0
        n = len(lines)
        while True:
            while i < n and not lines[i].strip():
                i += 1
            if i >= n:
                break
            if not _SEARCH_RE.match(lines[i]):
                return None
            try:
                mi = next(j for j in range(i + 1, n) if _SEP_RE.match(lines[j]))
                ei = next(j for j in range(mi + 1, n) if _END_RE.match(lines[j]))
            except StopIteration:
                return None
            if mi <= i + 1 or ei <= mi:
                return None
            search = "\n".join(lines[i + 1:mi])
            repl = "\n".join(lines[mi + 1:ei])
            if len(search.strip()) < 20:
                return None
            triples.append((search, repl))
            i = ei + 1
        if not triples:
            return None
        for (search, repl) in triples:
            blocks.append((path, search, repl))
    return blocks or None

_DEPS_OK = False
_DEPS_LOCK = threading.Lock()

def ensure_deps():
    global _DEPS_OK
    with _DEPS_LOCK:
        if _DEPS_OK:
            return
        # DO NOT REMOVE annotated-doc (M495): fastapi runtime dep (`from annotated_doc import Doc`
        # in fastapi src). Agent never emits it; eval image has it baked. Without it every
        # pytest dies at collection (0/6 verified). Harness-only line (runners are online);
        # the submission bundle itself must still assume offline (M495a).
        sh("pip install -q fastapi pytest pytest-timeout requests python-multipart annotated-doc starlette==0.37.2 httpx==0.27.2 inline-snapshot sqlalchemy orjson ujson dirty_equals trustme pytest-mock pytest-httpbin 'urllib3<2' textual marshmallow networkx numpy aiohttp werkzeug celery simplejson ephemeral_port_reserve mypy_extensions packaging pathspec click tomli 2>&1 | tail -1", timeout=300)
        sh("pip install -q tornado pyramid webtest pygments 2>&1 | tail -1", timeout=300)
# HONESTY: freeze env into artifact so dep drift is detectable, not silent.
        sh("mkdir -p /tmp/duck6_out && pip freeze > /tmp/duck6_out/deps-freeze.txt 2>&1", timeout=60)
        _DEPS_OK = True


def sh(cmd, **kw):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=kw.get("timeout", 300))
    return p.returncode, (p.stdout or "")[-2000:] + (p.stderr or "")[-2000:]

# FAIL_TAILS: harness records actionable failure tails here (diagnostic only; rail is 1-turn, nothing is re-sent).
FAIL_TAILS = {}
def harness(pid, reply, t, tag=None):
    body = reply.strip()
    if body.startswith("```"):
        ls = body.split("\n")
        body = "\n".join(ls[1:-1] if ls[-1].strip().startswith("```") else ls[1:])
    blocks = _parse_blocks(body)
    if not blocks:
        print("EMPTY-DIFF " + pid + " len=" + str(len(body)), flush=True)
        FAIL_TAILS[pid] = "no parseable FILE:/SEARCH blocks in reply len=" + str(len(body)) + " — scored as-is (1-turn, no re-send); want BLOCKS ONLY with SEARCH verbatim from LOCALIZED CODE slice"
        return "empty len=" + str(len(body))
    ok_paths = ALLOW.get(pid, [])
    for (path, _s, _r) in blocks:
        if path not in ok_paths:
            print("WRONG-FILE " + pid + " " + path, flush=True)
            FAIL_TAILS[pid] = "wrong FILE " + path + " — allowed: " + str(ok_paths); return "wrong-file " + path
    for (path, _s, _r) in blocks:
        parts = path.replace(chr(92), '/').split('/')
        if any((p == 'tests' or p.startswith('test_') or p in ('conftest.py', 'pytest.ini', 'setup.cfg', 'tox.ini')) for p in parts):
            print('TEST-EDIT-BLOCKED ' + pid + ' ' + path, flush=True)
            FAIL_TAILS[pid] = 'test edit blocked ' + path + ' - scored as-is (1-turn); want source-only BLOCKS'; return 'wrong-file test-edit blocked'
    # SLICE-2 (M471): ALL collected outputs go to OUT_DIR only (blocks +
    # real unified diffs + replies + pytest tails). Work checkouts + tarballs
    # stay in /tmp/duck6_<pid> and are NEVER uploaded (prior /tmp/duck6_*
    # glob caught worktrees+tarballs = 146MB bloat; target <5MB).
    OUT_DIR = "/tmp/duck6_out"
    try:
        os.makedirs(OUT_DIR, exist_ok=True)
    except Exception:
        pass
    tag = tag or pid
    raw_path = OUT_DIR + "/" + tag + ".blocks"
    open(raw_path, "w").write(body if body.endswith("\n") else body + "\n")
    work = "/tmp/duck6_" + tag
    sh("rm -rf " + work + " && mkdir -p " + work)
    url = "https://github.com/" + t["repo"] + "/archive/" + t["base"] + ".tar.gz"
    print("FETCH " + pid + " " + url, flush=True)
    # HONESTY: fetch retry is infra-only (never rescues a model verdict); two attempts, then fail loud.
    _fetched = False
    for _fa in range(2):
        try:
            urllib.request.urlretrieve(url, work + "/src.tgz")
            _fetched = True
            break
        except Exception as _fe:
            print("FETCH-RETRY " + pid + " attempt=" + str(_fa + 1) + " " + str(_fe)[:160], flush=True)
    if not _fetched:
        print("FETCH-FAIL " + pid + " len=" + str(len(reply)), flush=True)
        return "fetch-fail len=" + str(len(reply))
    if pid == "black_5710":
        sh("tar xzf " + work + "/src.tgz -C " + work + " --strip-components=1 && cd " + work + " && pip install -q -e . 2>&1 | tail -1", timeout=600)
    else:
        sh("tar xzf " + work + "/src.tgz -C " + work + " --strip-components=1 && cd " + work + " && pip install -q -e . --no-deps 2>&1 | tail -1", timeout=300)
    ensure_deps()
    # SHADOW-GUARD (M518): src-layout repos (requests) are unimportable from the
    # tarball root via pytest path insertion, so tests would silently run against
    # site-packages instead of the patch. Force tarball-first via PYTHONPATH and
    # PROVE it by resolving the module file before pytest.
    mod = t["repo"].split("/")[1]
    pyenv = "PYTHONPATH=" + work + ":" + work + "/src"
# HONESTY: never overwrite a repo-root conftest.py; shim only fills the gap.
    if not os.path.exists(work + "/conftest.py"):
        open(work + "/conftest.py", "w").write("import inspect as _i\n_i.getargspec = getattr(_i, 'getargspec', _i.getfullargspec)\n")
    mrc, mout = sh("cd " + work + " && " + pyenv + " python -c \"import " + mod + "; print(" + mod + ".__file__)\" 2>&1 | tail -2", timeout=60)
    print("MODFILE " + pid + " " + mod + " " + mout[-160:], flush=True)
    if (work + "/") not in mout:
        FAIL_TAILS[pid] = "shadow import: " + mod + " resolves outside work dir (" + mout[-160:] + ") — tarball code would NOT run; fix PYTHONPATH/install before trusting pytest"
        return "shadow-fail " + mod
    allow0 = (ALLOW.get(pid, [""])[0] or "")
    fmod = allow0[:-3].replace("/", ".") if allow0.endswith(".py") else mod
    mrc2, mout2 = sh("cd " + work + " && " + pyenv + " python -c \"import " + fmod + "; print(" + fmod + ".__file__)\" 2>&1 | tail -2", timeout=60)
    print("MODFILE2 " + pid + " " + fmod + " " + mout2[-160:], flush=True)
    if (work + "/") not in mout2:
        FAIL_TAILS[pid] = "shadow import (file): " + fmod + " resolves outside work dir (" + mout2[-160:] + ") - tarball code would NOT run"
        return "shadow-fail-file " + fmod
    applied = []
    origs = {}
    n_bl = len(blocks)
    for (path, search, repl) in blocks:
        fp = work + "/" + path
        try:
            content = open(fp).read()
        except Exception:
            print("READ-FAIL " + pid + " " + path, flush=True)
            return "read-fail " + path
        n = content.count(search)
        if n == 1:
            new_content = content.replace(search, repl, 1)
# HONESTY: strict miss — no whitespace fallback; the contract promises byte-for-byte.
        elif n == 0:
            print("SEARCH-MISS " + pid + " " + path + " n=0 block " + str(len(applied) + 1) + "/" + str(n_bl), flush=True)
            FAIL_TAILS[pid] = "SEARCH block " + str(len(applied) + 1) + "/" + str(n_bl) + " not found verbatim in " + path + " — copy exact lines from the LOCALIZED CODE slice (byte-for-byte, no rewording). NOTE: earlier blocks in this reply already applied to the file."
            return "search-miss " + path + " applied " + str(len(applied)) + "/" + str(n_bl)
        else:
            print("SEARCH-AMBIGUOUS " + pid + " " + path + " n=" + str(n) + " block " + str(len(applied) + 1) + "/" + str(n_bl), flush=True)
            FAIL_TAILS[pid] = "SEARCH block " + str(len(applied) + 1) + "/" + str(n_bl) + " matches " + str(n) + " places in " + path + " — extend SEARCH with more surrounding context lines until unique"
            return "search-ambiguous " + path + " applied " + str(len(applied)) + "/" + str(n_bl)
        origs[path] = content
        open(fp, "w").write(new_content)
        applied.append(path)
    # SLICE-2: real unified diffs into OUT_DIR (verdict evidence, not the
    # .blocks proposals — applied-file diff is what pytest actually ran).
    try:
        import difflib
        dl = []
        for path in applied:
            new = open(work + "/" + path).read()
            dl.extend(difflib.unified_diff(origs[path].splitlines(), new.splitlines(), "a/" + path, "b/" + path, lineterm=""))
        open(OUT_DIR + "/" + tag + ".diff", "w").write("\n".join(dl) + "\n" if dl else "")
    except Exception as e:
        print("DIFF-FAIL " + pid + " " + str(e)[:160], flush=True)
    rc, out = sh("cd " + work + " && python -m py_compile " + " ".join(sorted(set(applied))) + " 2>&1; echo COMPILE_RC=$?", timeout=60)
    print("COMPILE " + pid + " rc=" + str(rc) + " " + out[-200:], flush=True)
    open(work + "/test_patch.diff", "w").write(t["test_patch"] if t["test_patch"].endswith("\n") else t["test_patch"] + "\n")
# HONESTY: $? must measure git-apply, not head (PIPESTATUS pitfall); unapplied tests => ungradeable.
    _taprc, _taout = sh("cd " + work + " && git apply test_patch.diff > tapply.log 2>&1; echo TEST_APPLIED_RC=$?; head -5 tapply.log", timeout=60)
    import re as _reA
    _mA = _reA.search(r"TEST_APPLIED_RC=(\d+)", _taout)
    if (not _mA) or _mA.group(1) != "0":
        print("TESTPATCH-FAIL " + pid + " " + _taout[-200:], flush=True)
        FAIL_TAILS[pid] = "harness-side test patch failed to apply; slot ungradeable"
        return "test-patch-fail"
    ensure_deps()
    tf = PYTESTS.get(pid, "")
    trc, tout = sh("cd " + work + " && " + pyenv + " python -m pytest " + tf + " -v --tb=short -W ignore::PendingDeprecationWarning -W ignore::DeprecationWarning -p no:cacheprovider -p no:unraisableexception > pytest_out.txt 2>&1; echo PYTEST_RC=$?; tail -15 pytest_out.txt", timeout=300)
    sh("cp " + work + "/pytest_out.txt " + OUT_DIR + "/" + tag + ".pytest.txt", timeout=30)
    import re as _re
    _m = _re.search(r"PYTEST_RC=(\d+)", tout)
    _ptr = _m.group(1) if _m else "?"
    print("TEST-RESULT " + pid + " rc=" + str(trc) + " pytest_rc=" + _ptr + " " + tout[-800:], flush=True)
# HONESTY: F2P red => slot red immediately; P2P runs only on green.
    if str(_ptr) != "0":
        FAIL_TAILS[pid] = "pytest failed (pytest_rc=" + str(_ptr) + " blocks " + str(len(applied)) + "/" + str(n_bl) + "):\n" + tout[-1500:]
        print("APPLIED " + pid + " " + str(len(applied)) + "/" + str(n_bl) + " blocks", flush=True)
        return "collected len=" + str(len(reply)) + " testrc=" + _ptr + " blocks=" + str(len(applied)) + "/" + str(n_bl)
# HONESTY: P2P gate — only pytest rc==1 fails the slot; 4/5/other/infra never punish the model.
    _p2p = P2P.get(pid, "")
    if _p2p:
        try:
            _prc, _pout = sh("cd " + work + " && " + pyenv + " python -m pytest " + _p2p + " -q --tb=short -W ignore::PendingDeprecationWarning -W ignore::DeprecationWarning -p no:cacheprovider -p no:unraisableexception > p2p_out.txt 2>&1; echo P2P_RC=$?; tail -8 p2p_out.txt", timeout=300)
            sh("cp " + work + "/p2p_out.txt " + OUT_DIR + "/" + tag + ".p2p.pytest.txt", timeout=30)
            import re as _reP
            _mP = _reP.search(r"P2P_RC=(\d+)", _pout)
            _pptr = _mP.group(1) if _mP else "?"
            print("P2P-RESULT " + pid + " pytest_rc=" + _pptr + " " + _pout[-400:], flush=True)
            if str(_pptr) == "1":
                FAIL_TAILS[pid] = "p2p regression (F2P green, home-file red):\n" + _pout[-1500:]
                print("APPLIED " + pid + " " + str(len(applied)) + "/" + str(n_bl) + " blocks", flush=True)
                return "collected len=" + str(len(reply)) + " testrc=1 blocks=" + str(len(applied)) + "/" + str(n_bl) + " [p2p-red]"
        except Exception as _pe:
            print("P2P-INFRA " + pid + " " + str(_pe)[:160], flush=True)
    print("APPLIED " + pid + " " + str(len(applied)) + "/" + str(n_bl) + " blocks", flush=True)
    return "collected len=" + str(len(reply)) + " testrc=" + _ptr + " blocks=" + str(len(applied)) + "/" + str(n_bl)

COMPOSITE_GROUPS = {
    "AX_S1": ["textual_6592"],
    "AX_S2": ["marshmallow_3082"],
    "AX_S3": ["networkx_8946"],
    "AX_S4": ["black_5710"],
    "AX_S5": ["werkzeug_3215"],
    "AX_S6": ["celery_11109"],
}
# APEX6-V1 DATA (staged 2026-11-29, lock apex6-lock.json, pre-reg apex6-prereg.json; vault V1/V2 SEALED, not in vehicle).
SLICES["textual_6592"] = "BRACKETED_PASTE_START: Final[str] = \"\\x1b[200~\"\n\"\"\"Sequence received when a bracketed paste event starts.\"\"\"\nBRACKETED_PASTE_END: Final[str] = \"\\x1b[201~\"\n\"\"\"Sequence received when a bracketed paste event ends.\"\"\"\nFOCUSIN: Final[str] = \"\\x1b[I\"\n\"\"\"Sequence received when the terminal receives focus.\"\"\"\nFOCUSOUT: Final[str] = \"\\x1b[O\"\n\"\"\"Sequence received when focus is lost from the terminal.\"\"\"\n\nSPECIAL_SEQUENCES = {BRACKETED_PASTE_START, BRACKETED_PASTE_END, FOCUSIN, FOCUSOUT}\n\"\"\"Set of special sequences.\"\"\"\n\n_re_extended_key: Final[re.Pattern[str]] = re.compile(\n    r\"\\x1b\\[((?:\\d*;?){2,3})([u~ABCDEFHPQRS])\"\n)\n_re_in_band_window_resize: Final[re.Pattern[str]] = re.compile(\n    r\"\\x1b\\[48;(\\d+(?:\\:.*?)?);(\\d+(?:\\:.*?)?);(\\d+(?:\\:.*?)?);(\\d+(?:\\:.*?)?)t\"\n)\n\n\nIS_ITERM = (\n    os.environ.get(\"LC_TERMINAL\", \"\") == \"iTerm2\"\n    or os.environ.get(\"TERM_PROGRAM\", \"\") == \"iTerm.app\"\n)\n\nSPECIAL_KEY_TO_CHARACTER: Final = {\n    \"backspace\": \"\\x7f\",\n    \"enter\": \"\\r\",\n    \"tab\": \"\\t\",\n}\n"
ISSUES["textual_6592"] = "ISSUE (textual_6592 in Textualize/textual): Kitty extended keys with multiple codepoints are misparsed. The extended-key pattern rejects colons, so a sequence like ESC[58;2;126:47u does not yield the expected keys ('~/'). OPERATING ORDER: LOCATE by exact failure text first: one grep for the error or identifier from the issue, read 40-90 line slices around the matches and their callers, and place the single edit exactly where the failing path executes, never at a nearby similar-looking site. VERIFY before submitting: reproduce the failing behavior, re-run it after the edit, confirm every boundary and branch the issue implies, and ship a source-only diff with zero test-file edits, never submitting on zero collected tests. GATES: [G1] repro-then-green on the failing behavior required. [G2] one green never submits. [G3] judge every edit against the issue text, drop failures. [G4] at most 3 extra checks on the deciding claim. [G5] first-verify green submits at once, else full budget to reserve. [G6] on red, replan at the first error line only. [G7] source-only non-empty diff, zero test files."
ALLOW["textual_6592"] = ["src/textual/_xterm_parser.py"]
TASKS["textual_6592"] = {"repo": "Textualize/textual", "base": "aea9d4b5529841757aead36670a8a7f75aa61ed9", "test_patch": "--- a/tests/test_xterm_parser.py\n+++ b/tests/test_xterm_parser.py\n@@ -211,6 +211,26 @@ def test_keys(parser, sequence: str, key: str) -> None:\n     assert event.key == key\n \n \n+@pytest.mark.parametrize(\n+    \"sequence,keys\",\n+    [\n+        (\"a\", \"a\"),  # Sanity check\n+        (\n+            \"\\x1b[58;2;126:47u\",\n+            \"~/\",\n+        ),  # press option+n folloed by forwards slash, emits ~/ on international keyboards\n+    ],\n+)\n+def test_extended_keys(parser, sequence: str, keys: str) -> None:\n+    \"\"\"Test kitty key sequences that produce multiple keys.\"\"\"\n+    events = []\n+    for event in parser.feed(sequence):\n+        assert isinstance(event, Key)\n+        events.append(event)\n+    parsed_keys = \"\".join([event.character for event in events])\n+    assert parsed_keys == keys\n+\n+\n @pytest.mark.parametrize(\n     \"sequence, event_type, shift, meta\",\n     [\n"}
PYTESTS["textual_6592"] = "tests/test_xterm_parser.py::test_extended_keys"
SLICES["marshmallow_3082"] = "        self,\n        nested: Schema | SchemaMeta | str | typing.Callable[[], Schema],\n        field_name: str,\n        *,\n        many: bool = False,\n        unknown: types.UnknownOption | None = None,\n        **kwargs: Unpack[_BaseFieldKwargs],\n    ):\n        super().__init__(\n            nested, only=(field_name,), many=many, unknown=unknown, **kwargs\n        )\n        self.field_name = field_name\n\n    @property\n    def _field_data_key(self) -> str:\n        only_field = self.schema.fields[self.field_name]\n        return only_field.data_key or self.field_name\n\n    def _serialize(self, nested_obj, attr, obj, **kwargs):\n        ret = super()._serialize(nested_obj, attr, obj, **kwargs)\n        if ret is None:\n            return None\n        if self.many:\n            return utils.pluck(ret, key=self._field_data_key)\n        return ret[self._field_data_key]\n\n    def _deserialize(self, value, attr, data, partial=None, **kwargs):\n        self._test_collection(value)\n"
ISSUES["marshmallow_3082"] = "ISSUE (marshmallow_3082 in marshmallow-code/marshmallow): Pluck mishandles an empty-string data_key, falling back to the field name. With ChildSchema.value = fields.Integer(data_key=''), load/dump round-trips must preserve {'child': 2} <-> {'child': {'value': 2}} for many=False/True. OPERATING ORDER: LOCATE by exact failure text first: one grep for the error or identifier from the issue, read 40-90 line slices around the matches and their callers, and place the single edit exactly where the failing path executes, never at a nearby similar-looking site. VERIFY before submitting: reproduce the failing behavior, re-run it after the edit, confirm every boundary and branch the issue implies, and ship a source-only diff with zero test-file edits, never submitting on zero collected tests. GATES: [G1] repro-then-green on the failing behavior required. [G2] one green never submits. [G3] judge every edit against the issue text, drop failures. [G4] at most 3 extra checks on the deciding claim. [G5] first-verify green submits at once, else full budget to reserve. [G6] on red, replan at the first error line only. [G7] source-only non-empty diff, zero test files."
ALLOW["marshmallow_3082"] = ["src/marshmallow/fields.py"]
TASKS["marshmallow_3082"] = {"repo": "marshmallow-code/marshmallow", "base": "d08471b17880c62b789971ada638707a11d3f8d4", "test_patch": "--- a/tests/test_fields.py\n+++ b/tests/test_fields.py\n@@ -349,6 +349,22 @@ class MySchema(Schema):\n         }\n \n \n+class TestPluckFiekd:\n+    @pytest.mark.parametrize(\"many\", [False, True])\n+    def test_pluck_empty_data_key(self, many):\n+        class ChildSchema(Schema):\n+            value = fields.Integer(data_key=\"\")\n+\n+        class ParentSchema(Schema):\n+            child = fields.Pluck(ChildSchema, \"value\", many=many)\n+\n+        schema = ParentSchema()\n+        serialized = {\"child\": [2, 3] if many else 2}\n+        deserialized = {\"child\": [{\"value\": 2}, {\"value\": 3}] if many else {\"value\": 2}}\n+        assert schema.load(serialized) == deserialized\n+        assert schema.dump(deserialized) == serialized\n+\n+\n class TestListNested:\n     @pytest.mark.parametrize(\"param\", (\"only\", \"exclude\", \"dump_only\", \"load_only\"))\n     def test_list_nested_only_exclude_dump_only_load_only_propagated_to_nested(\n"}
PYTESTS["marshmallow_3082"] = "tests/test_fields.py::TestPluckFiekd::test_pluck_empty_data_key"
SLICES["networkx_8946"] = "    \"\"\"\n    label_list = []\n    for nbr in G.neighbors(node):\n        prefix = \"\" if edge_attr is None else str(G[node][nbr][edge_attr])\n        label_list.append(prefix + node_labels[nbr])\n    return node_labels[node] + \"\".join(sorted(label_list))\n\n\ndef _neighborhood_aggregate_directed(G, node, node_labels, edge_attr=None):\n    \"\"\"\n    Compute new labels for given node in a directed graph by aggregating\n    the labels of each node's neighbors.\n    \"\"\"\n    successor_labels = []\n    for nbr in G.successors(node):\n        prefix = \"s_\" + \"\" if edge_attr is None else str(G[node][nbr][edge_attr])\n        successor_labels.append(prefix + node_labels[nbr])\n\n    predecessor_labels = []\n    for nbr in G.predecessors(node):\n        prefix = \"p_\" + \"\" if edge_attr is None else str(G[nbr][node][edge_attr])\n        predecessor_labels.append(prefix + node_labels[nbr])\n    return (\n        node_labels[node]\n        + \"\".join(sorted(successor_labels))\n        + \"\".join(sorted(predecessor_labels))\n    )\n\n\n@nx.utils.not_implemented_for(\"multigraph\")\n@nx._dispatchable(edge_attrs={\"edge_attr\": None}, node_attrs=\"node_attr\")\ndef weisfeiler_lehman_graph_hash(\n    G, edge_attr=None, node_attr=None, iterations=3, digest_size=16\n):\n    \"\"\"Return Weisfeiler Lehman (WL) graph hash.\n\n    .. Warning:: Hash values for directed graphs and graphs without edge or\n        node attributes have changed in v3.5. In previous versions,\n        directed graphs did not distinguish in- and outgoing edges. Also,\n        graphs without attributes set initial states such that effectively\n        one extra iteration of WL occurred than indicated by `iterations`.\n        For undirected graphs without node or edge labels, the old\n        hashes can be obtained by increasing the iteration count by one.\n        For more details, see `issue #7806\n        <https://github.com/networkx/networkx/issues/7806>`_.\n\n    The function iteratively aggregates and hashes neighborhoods of each node.\n    After each node's neighbors are hashed to obtain updated node labels,\n"
ISSUES["networkx_8946"] = "ISSUE (networkx_8946 in networkx/networkx): directed Weisfeiler-Lehman hashing silently drops direction prefixes when edge_attr is set (operator-precedence bug), so out-stars and in-stars collide. OPERATING ORDER: LOCATE by exact failure text first: one grep for the error or identifier from the issue, read 40-90 line slices around the matches and their callers, and place the single edit exactly where the failing path executes, never at a nearby similar-looking site. VERIFY before submitting: reproduce the failing behavior, re-run it after the edit, confirm every boundary and branch the issue implies, and ship a source-only diff with zero test-file edits, never submitting on zero collected tests. GATES: [G1] repro-then-green on the failing behavior required. [G2] one green never submits. [G3] judge every edit against the issue text, drop failures. [G4] at most 3 extra checks on the deciding claim. [G5] first-verify green submits at once, else full budget to reserve. [G6] on red, replan at the first error line only. [G7] source-only non-empty diff, zero test files."
ALLOW["networkx_8946"] = ["networkx/algorithms/graph_hashing.py"]
TASKS["networkx_8946"] = {"repo": "networkx/networkx", "base": "31b74e96903d7f873b30c8ff36d71a4c9252b107", "test_patch": "--- a/networkx/algorithms/tests/test_graph_hashing.py\n+++ b/networkx/algorithms/tests/test_graph_hashing.py\n@@ -870,3 +870,24 @@ def test_initial_node_labels_subgraph_hash():\n             with_initial_label[u][1:], without_initial_label[u], strict=True\n         ):\n             assert a == b\n+\n+\n+@pytest.mark.parametrize(\"node_attr\", [None, \"label\"])\n+@pytest.mark.parametrize(\"digest_size\", [16, 32])\n+def test_labelled_directed_star_direction(node_attr, digest_size):\n+    out_star = nx.DiGraph([(0, 1), (0, 2)])\n+    in_star = nx.DiGraph([(1, 0), (2, 0)])\n+    for g in [out_star, in_star]:\n+        nx.set_node_attributes(g, \"x\", \"label\")\n+        nx.set_edge_attributes(g, \"e\", \"label\")\n+    kw = {\"node_attr\": node_attr, \"edge_attr\": \"label\", \"digest_size\": digest_size}\n+    out_hash = nx.weisfeiler_lehman_graph_hash(out_star, **kw)\n+    in_hash = nx.weisfeiler_lehman_graph_hash(in_star, **kw)\n+    assert out_hash != in_hash\n+    # The shared helper also needs to preserve direction for per-node hashes.\n+    a = nx.weisfeiler_lehman_subgraph_hashes(out_star, **kw)\n+    b = nx.weisfeiler_lehman_subgraph_hashes(in_star, **kw)\n+    assert a[0] != b[0]\n+    renamed = nx.relabel_nodes(out_star, {0: \"c\", 1: \"a\", 2: \"b\"})\n+    renamed_hash = nx.weisfeiler_lehman_graph_hash(renamed, **kw)\n+    assert out_hash == renamed_hash\n"}
PYTESTS["networkx_8946"] = "networkx/algorithms/tests/test_graph_hashing.py::test_labelled_directed_star_direction"
SLICES["black_5710"] = "    def visit_dictsetmaker(self, node: Node) -> Iterator[Line]:\n        if Preview.wrap_long_dict_values_in_parens in self.mode:\n            for i, child in enumerate(node.children):\n                if not child.prev_sibling or child.prev_sibling.type != token.COLON:\n                    continue\n\n                if not is_walrus_assignment(child):\n                    maybe_make_parens_invisible_in_atom(\n                        child,\n                        parent=node,\n                        mode=self.mode,\n                        features=self.features,\n                        remove_brackets_around_comma=False,\n                    )\n\n                key = node.children[i - 2]\n                if max_delimiter_priority(child.children) > 0 or (\n                    # Allow parens around the value if otherwise the key would split\n                    key and max_delimiter_priority(key.children) > 0\n                ):\n                    while (\n                        child\n                        and len(child.children) == 3\n                        and is_lpar_token(child.children[0])\n                        and is_rpar_token(child.children[-1])\n                    ):\n                        child = child.children[1]\n\n                    wrap_in_parentheses(node, child, visible=False, index=i)\n\n        yield from self.visit_default(node)\n\n    def visit_funcdef(self, node: Node) -> Iterator[Line]:\n        \"\"\"Visit function definition.\"\"\"\n        yield from self.line()\n\n        # Remove redundant brackets around return type annotation.\n        is_return_annotation = False\n        for child in node.children:\n            if child.type == token.RARROW:\n                is_return_annotation = True\n            elif is_return_annotation:\n                if child.type == syms.atom and child.children[0].type == token.LPAR:\n                    if maybe_make_parens_invisible_in_atom(\n                        child,\n                        parent=node,\n                        mode=self.mode,\n                        features=self.features,\n                        remove_brackets_around_comma=False,\n                    ):\n                        wrap_in_parentheses(node, child, visible=False)\n                else:\n                    wrap_in_parentheses(node, child, visible=False)\n                is_return_annotation = False\n\n        for child in node.children:\n            yield from self.visit(child)\n\n    def visit_match_case(self, node: Node) -> Iterator[Line]:\n        \"\"\"Visit either a match or case statement.\"\"\"\n        normalize_invisible_parens(\n            node, parens_after=set(), mode=self.mode, features=self.features\n        )\n\n        yield from self.line()\n        for child in node.children:\n            yield from self.visit(child)\n\n    def visit_suite(self, node: Node) -> Iterator[Line]:\n        \"\"\"Visit a suite.\"\"\"\n        if is_stub_suite(node):\n            yield from self.visit(node.children[2])"
ISSUES["black_5710"] = "ISSUE (black_5710 in psf/black): crash on dict values that need parens (tuple, walrus, yield) when the key has an operator. The invisible-paren look-through must not strip visible parens the value requires. OPERATING ORDER: LOCATE by exact failure text first: one grep for the error or identifier from the issue, read 40-90 line slices around the matches and their callers, and place the single edit exactly where the failing path executes, never at a nearby similar-looking site. VERIFY before submitting: reproduce the failing behavior, re-run it after the edit, confirm every boundary and branch the issue implies, and ship a source-only diff with zero test-file edits, never submitting on zero collected tests. GATES: [G1] repro-then-green on the failing behavior required. [G2] one green never submits. [G3] judge every edit against the issue text, drop failures. [G4] at most 3 extra checks on the deciding claim. [G5] first-verify green submits at once, else full budget to reserve. [G6] on red, replan at the first error line only. [G7] source-only non-empty diff, zero test files."
ALLOW["black_5710"] = ["src/black/linegen.py"]
TASKS["black_5710"] = {"repo": "psf/black", "base": "c0e143e75443afd3be50c3b63ed2ee2fd108f509", "test_patch": "--- a/tests/data/cases/preview_long_dict_values.py\n+++ b/tests/data/cases/preview_long_dict_values.py\n@@ -189,6 +189,15 @@ def __init__(self) -> None:\n         )\n \n \n+# Parentheses the value needs are kept when the key has delimiters\n+ranges = {name + \"_range\": (lo, hi)}\n+result = {key + suffix: (n := compute())}\n+\n+\n+def gen():\n+    sent = {a + b: (yield)}\n+\n+\n # output\n x = {\n     \"xx_xxxxx_xxxxxxxxxx_xxxxxxxxx_xx\": \"xx:xxxxxxxxxxxxxxxxx_xxxxx_xxxxxxx_xxxxxxxxxxx{xx}xxx_xxxxx_xxxxxxxxx_xxxxxxxxxxxx_xxxx\"\n@@ -400,3 +409,12 @@ def __init__(self) -> None:\n                 },\n             )\n         )\n+\n+\n+# Parentheses the value needs are kept when the key has delimiters\n+ranges = {name + \"_range\": (lo, hi)}\n+result = {key + suffix: (n := compute())}\n+\n+\n+def gen():\n+    sent = {a + b: (yield)}\n"}
PYTESTS["black_5710"] = "tests/test_format.py::test_simple_format -k preview_long_dict_values"
SLICES["werkzeug_3215"] = "            raise BuildError(endpoint, values, method, self)\n\n        domain_part, path, websocket = rv\n        host = self.get_host(domain_part)\n\n        if url_scheme is None:\n            url_scheme = self.url_scheme\n\n        # Always build WebSocket routes with the scheme (browsers\n        # require full URLs). If bound to a WebSocket, ensure that HTTP\n        # routes are built with an HTTP scheme.\n        secure = url_scheme in {\"https\", \"wss\"}\n\n        if websocket:\n            force_external = True\n            url_scheme = \"wss\" if secure else \"ws\"\n        elif url_scheme:\n            url_scheme = \"https\" if secure else \"http\"\n\n        # Return a plain path if neither host or subdomain matching is enabled,\n        # or if they are enabled and the current host matches.\n        if (\n            not force_external\n            and (self.map.subdomain_matching or self.map.host_matching)\n            and (\n                (self.map.subdomain_matching and domain_part == self.subdomain)\n                or (self.map.host_matching and host == self.server_name)\n            )\n        ):\n            return f\"{self.script_name.rstrip('/')}/{path.lstrip('/')}\"\n\n        scheme = f\"{url_scheme}:\" if url_scheme else \"\"\n        return f\"{scheme}//{host}{self.script_name[:-1]}/{path.lstrip('/')}\"\n"
ISSUES["werkzeug_3215"] = "ISSUE (werkzeug_3215 in pallets/werkzeug): Map.build boolean logic for external URLs with subdomain/host matching is wrong. server_name must be used over an untrusted host. OPERATING ORDER: LOCATE by exact failure text first: one grep for the error or identifier from the issue, read 40-90 line slices around the matches and their callers, and place the single edit exactly where the failing path executes, never at a nearby similar-looking site. VERIFY before submitting: reproduce the failing behavior, re-run it after the edit, confirm every boundary and branch the issue implies, and ship a source-only diff with zero test-file edits, never submitting on zero collected tests. GATES: [G1] repro-then-green on the failing behavior required. [G2] one green never submits. [G3] judge every edit against the issue text, drop failures. [G4] at most 3 extra checks on the deciding claim. [G5] first-verify green submits at once, else full budget to reserve. [G6] on red, replan at the first error line only. [G7] source-only non-empty diff, zero test files."
ALLOW["werkzeug_3215"] = ["src/werkzeug/routing/map.py"]
TASKS["werkzeug_3215"] = {"repo": "pallets/werkzeug", "base": "1b00618e787f40dfb21eba29caf8f8be7c8e1d93", "test_patch": "--- a/tests/test_routing.py\n+++ b/tests/test_routing.py\n@@ -1433,6 +1433,16 @@ def test_match_index(self) -> None:\n     def test_match_ignore_subdomain(self) -> None:\n         assert self._match(base_url=\"static.app.test\") == (\"index\", {})\n \n+    def test_build_relative(self) -> None:\n+        assert self._build(\"index\") == \"/\"\n+\n+    def test_build_external(self) -> None:\n+        \"\"\"server_name is used over host\"\"\"\n+        assert (\n+            self._build(\"index\", base_url=\"untrusted.test\", external=True)\n+            == \"http://app.test/\"\n+        )\n+\n \n def test_server_name_casing():\n     m = r.Map([r.Rule(\"/\", endpoint=\"index\", subdomain=\"foo\")])\n"}
PYTESTS["werkzeug_3215"] = "tests/test_routing.py -k \"test_build_external or test_build_relative\""
SLICES["celery_11109"] = "            # Also supports using task class/instance instead of string name.\n            try:\n                task_name = task.name\n            except AttributeError:\n                task_name = task\n            else:\n                self._type = task\n\n            super().__init__(\n                task=task_name, args=tuple(args or ()),\n                kwargs=kwargs or {},\n                options=dict(options or {}, **ex),\n                subtask_type=subtask_type,\n                immutable=immutable,\n            )\n\n    def __call__(self, *partial_args, **partial_kwargs):\n        \"\"\"Call the task directly (in the current process).\"\"\"\n        args, kwargs, _ = self._merge(partial_args, partial_kwargs, None)\n        return self.type(*args, **kwargs)\n\n    def delay(self, *partial_args, **partial_kwargs):\n"
ISSUES["celery_11109"] = "ISSUE (celery_11109 in celery/celery): Signature.__init__ shares the caller's kwargs dict, so mutating the caller's dict after binding changes the signature. OPERATING ORDER: LOCATE by exact failure text first: one grep for the error or identifier from the issue, read 40-90 line slices around the matches and their callers, and place the single edit exactly where the failing path executes, never at a nearby similar-looking site. VERIFY before submitting: reproduce the failing behavior, re-run it after the edit, confirm every boundary and branch the issue implies, and ship a source-only diff with zero test-file edits, never submitting on zero collected tests. GATES: [G1] repro-then-green on the failing behavior required. [G2] one green never submits. [G3] judge every edit against the issue text, drop failures. [G4] at most 3 extra checks on the deciding claim. [G5] first-verify green submits at once, else full budget to reserve. [G6] on red, replan at the first error line only. [G7] source-only non-empty diff, zero test files."
ALLOW["celery_11109"] = ["celery/canvas.py"]
TASKS["celery_11109"] = {"repo": "celery/celery", "base": "22be744ff2d8812a2e0538141b72ac04d5883dce", "test_patch": "--- a/t/unit/tasks/test_canvas.py\n+++ b/t/unit/tasks/test_canvas.py\n@@ -196,6 +196,13 @@ def test_getitem_property(self):\n         assert SIG.options == {'task_id': 'TASK_ID'}\n         assert SIG.subtask_type == ''\n \n+    def test_init_preserves_kwargs_when_caller_mutates_dict(self):\n+        kwargs = {'y': 1}\n+        sig = self.add.signature(args=(10,), kwargs=kwargs)\n+        kwargs['y'] = 2\n+\n+        assert sig() == 11\n+\n     def test_call(self):\n         x = Signature('foo', (1, 2), {'arg1': 33}, app=self.app)\n         x.type = Mock(name='type')\n"}
PYTESTS["celery_11109"] = "t/unit/tasks/test_canvas.py -k test_init_preserves_kwargs_when_caller_mutates_dict"
# HONESTY: home-file targets; F2P-green must also hold its own file (S5 axis would otherwise be unmeasured).
P2P = {
    "textual_6592": "tests/test_xterm_parser.py",
    "marshmallow_3082": "tests/test_fields.py",
    "networkx_8946": "networkx/algorithms/tests/test_graph_hashing.py",
    "black_5710": "tests/test_format.py",
    "werkzeug_3215": "tests/test_routing.py",
    "celery_11109": "t/unit/tasks/test_canvas.py",
}
# APEX6 CANDIDATE LOCK (fail-loud): every slotted task-id must exist in ALL data maps
# (ISSUES/SLICES/ALLOW for prompts, TASKS/PYTESTS/P2P for scoring).
# locks candidates (F2P greens + Goldilocks 3x). Firing before the lock is banned: it
# would score a VOID, not a bench. (PYTESTS entries ship with each candidate's data.)
_APEX_NEED = [m for _ms in COMPOSITE_GROUPS.values() for m in _ms]
# HONESTY: lock covers PYTESTS+P2P too — a missing entry would fail open (empty pytest target runs the whole suite).
_APEX_MISSING = [m for m in _APEX_NEED if m not in ISSUES or m not in SLICES or m not in ALLOW or m not in TASKS or m not in PYTESTS or m not in P2P]
if _APEX_MISSING:
    import sys as _apex_sys
    print("APEX6-LOCK-FAIL missing candidate data for: " + str(_APEX_MISSING) + " -- mine 8 commits, F2P-green them, fill AX_S1..AX_S6 (+V1/V2 sealed). Refusing to run.", flush=True)
    _apex_sys.exit(2)
BT = chr(96) + chr(96) + chr(96)
COMPOSITE_HEADER = CONTRACT
# SUPPORT (prompt-legal, acts in one reply): test-file-void restates the firewall structurally (M1092 S-gate: stage2max prose failed, ALLOW already voids — redundancy acts even if the model skips ISSUE text); never-empty best-guess is the 7315/watchdog lesson (0B voids score 0; one site only, no multi-site spray).
COMPOSITE_MID = "\nSINGLE-SLOT (exactly one task; there is no HALF B):\n- Emit at least one FILE block for the task in ONE reply.\n- Allowed files are listed below; a FILE path outside the list voids the reply.\n- Test files void the reply (source-only; zero test files).\n- Never emit empty: if no verified fix, emit the single best-guess site only (one site, never zero blocks, never multi-site spray).\n- Minimal fix; SEARCH text must be copied from the LOCALIZED CODE slice byte-for-byte exactly."
# SUPPORT (prompt-legal checklist, no extra calls): pre-emit self-review merges the advisory-review contract (2610.10961 READ-ONLY) + R2E-judge-as-checklist (dropped-by-ALL7, single-turn-compatible half); source-only non-empty restates G7 at the structural level.
COMPOSITE_TAIL = "Repeat the CONTRACT shape per hunk; at least one FILE block. SEARCH must occur in the target file byte-for-byte exactly once. Source-only non-empty diff; re-read each block against the issue text and drop any hunk that fails it before emitting."
# COMPOSITE_TAIL removed M724 (replaced by CONTRACT-verbatim header + precise TAIL above)
def build_h6_prompt(members):
# HONESTY: multi-slot path removed; every group is single. Dead builders deleted.
    assert len(members) == 1, "single-slot geometry only"
    parts = [COMPOSITE_HEADER, COMPOSITE_MID]
    for idx, m in enumerate(members):
        tag = chr(65 + idx)
        parts.append(chr(10) + "Allowed HALF " + tag + " files: " + str(ALLOW[m]))
    for idx, m in enumerate(members):
        tag = chr(65 + idx)
        parts.append(chr(10) + "HALF " + tag + " (" + m + "):" + chr(10) + ISSUES[m] + chr(10) + chr(10) + "LOCALIZED CODE " + tag + " (verbatim from the base commit; SEARCH blocks must be copied from here byte-for-byte):" + chr(10) + SLICES[m])
    parts.append(chr(10) + COMPOSITE_TAIL)
    return "".join(parts)
COMPOSITE_PROMPTS = {}
for _cid, _members in COMPOSITE_GROUPS.items():
    COMPOSITE_PROMPTS[_cid] = build_h6_prompt(_members)
# no injunction (stock prompts; width-ladder reads >=3 collapse)
def serialize_blocks(blocks):
    out = []
    for (p, s, r) in blocks:
        out.append("FILE: " + p + chr(10) + "<<<< SEARCH" + chr(10) + s + chr(10) + "======" + chr(10) + r + chr(10) + ">>>>>>")
    return chr(10).join(out) + chr(10)
async def ask_c(s, cid, prompt):
    # 1-TURN: single send, scored as-is. No parse-gated retries. The real test
    # gives one trajectory and no harness feedback, so the rail does the same.
    return await s.send("Emit FILE:/SEARCH/REPLACE triples in one reply (every listed task needs at least one FILE block)." + chr(10) + chr(10) + prompt, rewrite=REWRITE_LOW_TERSE)
def harness_c(cid, reply):
    halves = COMPOSITE_GROUPS[cid]
    ok = []
    for _h in halves:
        ok = ok + ALLOW.get(_h, [])
    body = reply.strip()
    # NOTE: outer-fence strip + delimiter tolerance are chat-rail accommodations (real tool-calling has no fences); accepted leniency.
    if body.startswith(BT):
        ls = body.split(chr(10))
        body = chr(10).join(ls[1:-1] if ls[-1].strip().startswith(BT) else ls[1:])
    blocks = _parse_blocks(body)
    if not blocks:
        FAIL_TAILS[cid] = "no parseable blocks in composite reply len=" + str(len(body))
        return "empty len=" + str(len(body))
    for (path, _s, _r) in blocks:
        if path not in ok:
            FAIL_TAILS[cid] = "wrong FILE " + path
            return "wrong-file " + path
    subs = {}
    for h in halves:
        subs[h] = []
    for (path, search, repl) in blocks:
        cand = [h for h in halves if path in ALLOW.get(h, [])]
        owner = cand[0]
        if len(cand) > 1:
            hit = [h for h in cand if search.strip() and search in SLICES.get(h, "")]
            if len(hit) == 1:
                owner = hit[0]
        subs[owner].append((path, search, repl))
    for h in halves:
        if not subs[h]:
            FAIL_TAILS[cid] = "half " + h + " has NO blocks"
            return "empty half=" + h
    res = {}
    for h in halves:
        sub = serialize_blocks(subs[h])
        res[h] = harness(h, sub, TASKS[h], tag=cid + "__" + h)
    trcs = {}
    for h in halves:
        import re as _re2
        _m2 = _re2.search(r"testrc=(\d+)", res[h])
        trcs[h] = _m2.group(1) if _m2 else "?"
    print("TEST-RESULT " + cid + " " + " ".join(h + "=" + trcs[h] for h in halves), flush=True)
    bad = [h for h in halves if trcs[h] != "0"]
    if bad:
        FAIL_TAILS[cid] = "composite fail: " + ", ".join(h + "=" + trcs[h] for h in halves)
        for h in halves:
            if res[h].startswith("search-miss") or res[h].startswith("empty") or res[h].startswith("wrong-file"):
                return res[h].replace(h, cid + ":" + h, 1)
        return "testrc=1 " + cid
    return "collected " + cid + " testrc=0/0"
async def main_c():
    print("PARITY-MANIFEST model=tinfoil/gemma4-31b turn-timeout=240 attempts=1(1-turn, no T2) parser=in-file:_parse_blocks(CONTRACT-M723-lineage) geometry=single-issue", flush=True)
    s = DuckAISession(model="tinfoil/gemma4-31b", timeout=240.0)
    results = {}
    replies = {}
    # NOTE: leftover wrapper, harmless.
    if True:
        for cid in COMPOSITE_GROUPS:
            print("=== COMPOSITE " + cid + " ===", flush=True)
            try:
                reply = await ask_c(s, cid, COMPOSITE_PROMPTS[cid])
            except Exception as e:
                print("CHAT-FAIL " + cid + " " + str(e)[:300], flush=True)
                results[cid] = "chat-fail"
                continue
            print("REPLY-OK " + cid + " len=" + str(len(reply)), flush=True)
            replies[cid] = reply
            try:
                os.makedirs("/tmp/duck6_out", exist_ok=True)
                open("/tmp/duck6_out/" + cid + ".reply.txt", "w").write(reply)
            except Exception as e:
                print("REPLY-SAVE-FAIL " + cid + " " + str(e)[:120], flush=True)
    try:
        for cid in replies:
            res = harness_c(cid, replies[cid])
            results[cid] = res
            print("SCORED-COLLECTED " + cid + " " + res, flush=True)
    finally:
        await s.close()
    print("STAGEA-RESULTS " + str(results), flush=True)
asyncio.run(main_c())
