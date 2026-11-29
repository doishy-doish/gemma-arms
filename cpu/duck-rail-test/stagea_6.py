# F9-FIXFWD-S1S4S5 (model-free; zero model spend). Replaces cpu/duck-rail-test/stagea_6.py
# on branch fix145-s1s4s5 (branch-from-main). Pre-reg scratch/apex-fix/F9-prereg.json.
# For S1/S4/S5: tarball-at-base + test_patch apply + BASE scoped pytest (expect FAIL),
# git apply NEW gold-shape fix diff (genuinely new bytes, never fired), PATCHED scoped pytest.
# Outputs to /tmp/duck6_out/ (artifact duck6-slice2). No model calls.
import os
import subprocess
import urllib.request

OUT_DIR = "/tmp/duck6_out"
os.makedirs(OUT_DIR, exist_ok=True)

S1_FIX = r'''--- a/src/textual/_xterm_parser.py
+++ b/src/textual/_xterm_parser.py
@@ -39,7 +39,7 @@
 """Set of special sequences."""
 
 _re_extended_key: Final[re.Pattern[str]] = re.compile(
-    r"\x1b\[((?:\d*;?){2,3})([u~ABCDEFHPQRS])"
+    r"\x1b\[((?:[\d:]*;?){2,3})([u~ABCDEFHPQRS])"
 )
 _re_in_band_window_resize: Final[re.Pattern[str]] = re.compile(
     r"\x1b\[48;(\d+(?:\:.*?)?);(\d+(?:\:.*?)?);(\d+(?:\:.*?)?);(\d+(?:\:.*?)?)t"
@@ -334,8 +334,26 @@ def send_sequence(process_alt: bool = True) -> None:
             self._debug_log_file.close()
             self._debug_log_file = None
 
+    @classmethod
+    def _parse_colon_codepoints(cls, text_str: str) -> list[str | None]:
+        """Convert codepoints split on colons in to a list of characters.
+
+        Args:
+            text_str: String with groups of digits, separated by one or more colons.
+
+        Returns:
+            A list of characters.
+        """
+        if not text_str:
+            return [None]
+        characters: list[str | None] = [
+            chr(int(part)) if part.isdecimal() else chr(1)
+            for part in text_str.split(":")
+        ]
+        return characters
+
     @lru_cache(maxsize=1024)
-    def _parse_extended_key(self, sequence: str) -> events.Key | None:
+    def _parse_extended_key(self, sequence: str) -> list[events.Key] | None:
         """Parse a Kitty sequence.
 
         Args:
@@ -348,38 +366,47 @@ def _parse_extended_key(self, sequence: str) -> events.Key | None:
         if (match := _re_extended_key.fullmatch(sequence)) is None:
             return None
 
+        key_events: list[events.Key] = []
+
         codes, end = match.groups(default="")
         codepoint_str, modifiers_str, text_str, *_ = codes.split(";") + ["", "", ""]
-
         codepoint = int(codepoint_str or "1")
         modifiers = int(modifiers_str or "0")
-        text = chr(int(text_str)) if text_str else None
-
-        if not (key := FUNCTIONAL_KEYS.get(f"{codepoint}{end}", "")):
-            key = _character_to_key(text if text else chr(codepoint))
-
-        key_tokens: list[str] = []
-        # The modifier is redundant on a modifier key
-        if modifiers and key not in MODIFIER_FUNCTIONAL_KEYS and text_str is not None:
-            modifier_bits = int(modifiers) - 1
-            # Not convinced of the utility in reporting caps_lock and num_lock
-            MODIFIERS = ("alt", "ctrl", "super", "hyper", "meta")
-            # Ignore caps_lock and num_lock modifiers
-            if modifier_bits & 1 and (text is None or text.isspace()):
-                key_tokens.append("shift")
-            for bit, modifier in enumerate(MODIFIERS, 1):
-                if modifier == "alt" and text is not None:
-                    continue
-                if modifier_bits & (1 << bit):
-                    key_tokens.append(modifier)
 
-        key_tokens.sort()
-        if key is not None:
-            key_tokens.append(key)
-        return events.Key(
-            "+".join(key_tokens),
-            text or (None if modifiers else SPECIAL_KEY_TO_CHARACTER.get(key, None)),
-        )
+        for text in self._parse_colon_codepoints(text_str):
+            if not (key := FUNCTIONAL_KEYS.get(f"{codepoint}{end}", "")):
+                key = _character_to_key(text if text else chr(codepoint))
+
+            key_tokens: list[str] = []
+            # The modifier is redundant on a modifier key
+            if (
+                modifiers
+                and key not in MODIFIER_FUNCTIONAL_KEYS
+                and text_str is not None
+            ):
+                modifier_bits = int(modifiers) - 1
+                # Not convinced of the utility in reporting caps_lock and num_lock
+                MODIFIERS = ("alt", "ctrl", "super", "hyper", "meta")
+                # Ignore caps_lock and num_lock modifiers
+                if modifier_bits & 1 and (text is None or text.isspace()):
+                    key_tokens.append("shift")
+                for bit, modifier in enumerate(MODIFIERS, 1):
+                    if modifier == "alt" and text is not None:
+                        continue
+                    if modifier_bits & (1 << bit):
+                        key_tokens.append(modifier)
+
+            key_tokens.sort()
+            if key is not None:
+                key_tokens.append(key)
+            key_events.append(
+                events.Key(
+                    "+".join(key_tokens),
+                    text
+                    or (None if modifiers else SPECIAL_KEY_TO_CHARACTER.get(key, None)),
+                )
+            )
+        return key_events
 
     def _sequence_to_key_events(
         self, sequence: str, alt: bool = False
@@ -395,9 +422,10 @@ def _sequence_to_key_events(
 
         if (
             not constants.DISABLE_KITTY_KEY
-            and (key := self._parse_extended_key(sequence)) is not None
+            and (keys := self._parse_extended_key(sequence)) is not None
         ):
-            yield key.copy()
+            for key in keys:
+                yield key.copy()
             return
 
         keys = ANSI_SEQUENCES_KEYS.get(sequence)
'''
S1_TESTPATCH = r'''--- a/tests/test_xterm_parser.py
+++ b/tests/test_xterm_parser.py
@@ -211,6 +211,26 @@ def test_keys(parser, sequence: str, key: str) -> None:
     assert event.key == key
 
 
+@pytest.mark.parametrize(
+    "sequence,keys",
+    [
+        ("a", "a"),  # Sanity check
+        (
+            "\x1b[58;2;126:47u",
+            "~/",
+        ),  # press option+n folloed by forwards slash, emits ~/ on international keyboards
+    ],
+)
+def test_extended_keys(parser, sequence: str, keys: str) -> None:
+    """Test kitty key sequences that produce multiple keys."""
+    events = []
+    for event in parser.feed(sequence):
+        assert isinstance(event, Key)
+        events.append(event)
+    parsed_keys = "".join([event.character for event in events])
+    assert parsed_keys == keys
+
+
 @pytest.mark.parametrize(
     "sequence, event_type, shift, meta",
     [
'''
S5_FIX = r'''
--- a/src/werkzeug/routing/map.py
+++ b/src/werkzeug/routing/map.py
@@ -960,13 +960,10 @@ def build(
 
         # Return a plain path if neither host or subdomain matching is enabled,
         # or if they are enabled and the current host matches.
-        if (
-            not force_external
-            and (self.map.subdomain_matching or self.map.host_matching)
-            and (
-                (self.map.subdomain_matching and domain_part == self.subdomain)
-                or (self.map.host_matching and host == self.server_name)
-            )
+        if not force_external and (
+            not (self.map.subdomain_matching or self.map.host_matching)
+            or (self.map.subdomain_matching and domain_part == self.subdomain)
+            or (self.map.host_matching and host == self.server_name)
         ):
             return f"{self.script_name.rstrip('/')}/{path.lstrip('/')}"
 '''
S5_TESTPATCH = r'''--- a/tests/test_routing.py
+++ b/tests/test_routing.py
@@ -1433,6 +1433,16 @@ def test_match_index(self) -> None:
     def test_match_ignore_subdomain(self) -> None:
         assert self._match(base_url="static.app.test") == ("index", {})
 
+    def test_build_relative(self) -> None:
+        assert self._build("index") == "/"
+
+    def test_build_external(self) -> None:
+        """server_name is used over host"""
+        assert (
+            self._build("index", base_url="untrusted.test", external=True)
+            == "http://app.test/"
+        )
+
 
 def test_server_name_casing():
     m = r.Map([r.Rule("/", endpoint="index", subdomain="foo")])
'''
S4_FIX = r'''
--- a/src/black/linegen.py
+++ b/src/black/linegen.py
@@ -298,6 +298,9 @@ def visit_dictsetmaker(self, node: Node) -> Iterator[Line]:
                         and len(child.children) == 3
                         and is_lpar_token(child.children[0])
                         and is_rpar_token(child.children[-1])
+                        # Only look through invisible parens; visible ones here
+                        # are required (e.g. around a tuple, walrus or `yield`)
+                        and not child.children[0].value
                     ):
                         child = child.children[1]
 '''
S4_TESTPATCH = r'''--- a/tests/data/cases/preview_long_dict_values.py
+++ b/tests/data/cases/preview_long_dict_values.py
@@ -189,6 +189,15 @@ def __init__(self) -> None:
         )
 
 
+# Parentheses the value needs are kept when the key has delimiters
+ranges = {name + "_range": (lo, hi)}
+result = {key + suffix: (n := compute())}
+
+
+def gen():
+    sent = {a + b: (yield)}
+
+
 # output
 x = {
     "xx_xxxxx_xxxxxxxxxx_xxxxxxxxx_xx": "xx:xxxxxxxxxxxxxxxxx_xxxxx_xxxxxxx_xxxxxxxxxxx{xx}xxx_xxxxx_xxxxxxxxx_xxxxxxxxxxxx_xxxx"
@@ -400,3 +409,12 @@ def __init__(self) -> None:
                 },
             )
         )
+
+
+# Parentheses the value needs are kept when the key has delimiters
+ranges = {name + "_range": (lo, hi)}
+result = {key + suffix: (n := compute())}
+
+
+def gen():
+    sent = {a + b: (yield)}
'''
SLOTS = {
    "AX_S1__textual_6592": {
        "repo": "Textualize/textual",
        "base": "aea9d4b5529841757aead36670a8a7f75aa61ed9",
        "mod": "textual",
        "pip": "pytest pytest-timeout inline-snapshot",
        "pytest": "tests/test_xterm_parser.py -k test_extended_keys",
        "diff": S1_FIX,
        "test_patch": S1_TESTPATCH,
    },
    "AX_S5__werkzeug_3215": {
        "repo": "pallets/werkzeug",
        "base": "1b00618e787f40dfb21eba29caf8f8be7c8e1d93",
        "mod": "werkzeug",
        "pip": "pytest pytest-timeout ephemeral_port_reserve",
        "pytest": "tests/test_routing.py -k \"test_build_external or test_build_relative\"",
        "diff": S5_FIX,
        "test_patch": S5_TESTPATCH,
    },
    "AX_S4__black_5710": {
        "repo": "psf/black",
        "base": "c0e143e75443afd3be50c3b63ed2ee2fd108f509",
        "mod": "black",
        "pip": "pytest pytest-timeout",
        "pytest": "tests/test_format.py -k preview_long_dict_values",
        "pytest_fallback": "tests/test_format.py -k long_dict",
        "diff": S4_FIX,
        "test_patch": S4_TESTPATCH,
        "with_deps": True,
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

def black_functional(work, pyenv):
    script = (
        "import black\n"
        "snips = [\"ranges = {name + \\\"_range\\\": (lo, hi)}\\n\", "
        "\"result = {key + suffix: (n := compute())}\\n\"]\n"
        "m = black.Mode(preview=True)\n"
        "outs = [black.format_str(s, mode=m) for s in snips]\n"
        "assert \"(lo, hi)\" in outs[0], outs[0]\n"
        "print(\"FUNCTIONAL-OK\")\n"
    )
    return sh("cd " + work + " && cat > /tmp/fsnip.py <<'PYEOF'\n" + script + "PYEOF\n" + pyenv + " python /tmp/fsnip.py 2>&1 | tail -5", timeout=120)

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
    if s.get("with_deps"):
        sh("cd " + work + " && pip install -q -e . 2>&1 | tail -1", timeout=600)
    else:
        sh("cd " + work + " && pip install -q -e . --no-deps 2>&1 | tail -1", timeout=300)
    sh("pip install -q " + s["pip"] + " 2>&1 | tail -1", timeout=300)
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
    if tag.endswith("black_5710") and "collected 0 items" in bout and s.get("pytest_fallback"):
        brc, bout = run_pytest(work, pyenv, s["pytest_fallback"])
        m = _re.search(r"PYTEST_RC=(\d+)", bout)
        base_rc = "fallback:" + (m.group(1) if m else "?")
        print("BASE-FALLBACK " + tag + " pytest_rc=" + base_rc + " " + bout[-500:], flush=True)
    with open(work + "/fix.diff", "w") as f:
        f.write(s["diff"] if s["diff"].endswith("\n") else s["diff"] + "\n")
    arc, aout = sh("cd " + work + " && git apply fix.diff 2>&1; echo APPLY_RC=$?", timeout=60)
    print("APPLY " + tag + " " + aout[-300:], flush=True)
    prc, pout = run_pytest(work, pyenv, s["pytest"])
    m2 = _re.search(r"PYTEST_RC=(\d+)", pout)
    patched_rc = m2.group(1) if m2 else "?"
    print("PATCHED-RESULT " + tag + " pytest_rc=" + patched_rc + " " + pout[-500:], flush=True)
    extra = ""
    if tag.endswith("black_5710"):
        frc, fout = black_functional(work, pyenv)
        extra = "\n\n=== FUNCTIONAL (format_str 2 snips, preview=True) ===\n" + fout + "\n"
        print("FUNCTIONAL " + tag + " " + fout[-200:], flush=True)
    open(OUT_DIR + "/" + tag + ".blocks", "w").write(s["diff"])
    open(OUT_DIR + "/" + tag + ".diff", "w").write(s["diff"])
    open(OUT_DIR + "/" + tag + ".reply.txt", "w").write("GOLD-SHAPE-FIXFWD (model-free; human fix shape from public PR, never fired; no model call)\n")
    open(OUT_DIR + "/" + tag + ".pytest.txt", "w").write(
        "=== BASE (test_patch applied, unpatched) pytest_rc=" + base_rc + " ===\n" + bout
        + "\n\n=== PATCHED (new fix diff) pytest_rc=" + patched_rc + " ===\n" + pout + extra + "\n")
    verdict = "base_rc=" + base_rc + " patched_rc=" + patched_rc
    print("FIXFWD-RESULT " + tag + " " + verdict, flush=True)
    return verdict

results = {}
for _tag, _s in SLOTS.items():
    try:
        results[_tag] = fixfwd(_tag, _s)
    except Exception as e:
        print("FIXFWD-FAIL " + _tag + " " + str(e)[:300], flush=True)
        results[_tag] = "error"
print("STAGEA-RESULTS " + str(results), flush=True)
