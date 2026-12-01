# H26-CONTAINERB (2026-11-30): H25 + grader-only delta (full TESTFILES + junit RESOLVED, no -k). Prompts/slices/allow/turns byte-identical to veh-h25-ds11.py.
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
import asyncio, os, sys, subprocess, tarfile, threading, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from duckapi_duckai import DuckAISession

SLICES = {
    """fastapi_14786""": "from typing import Optional\n\n\ndef get_authorization_scheme_param(\n    authorization_header_value: Optional[str],\n) -> tuple[str, str]:\n    if not authorization_header_value:\n        return \"\", \"\"\n    scheme, _, param = authorization_header_value.partition(\" \")\n    return scheme, param\n",
    """fastapi_13537""": "def request_params_to_args(\n    fields: Sequence[ModelField],\n    received_params: Union[Mapping[str, Any], QueryParams, Headers],\n) -> Tuple[Dict[str, Any], List[Any]]:\n    values: Dict[str, Any] = {}\n    errors: List[Dict[str, Any]] = []\n\n    if not fields:\n        return values, errors\n\n    first_field = fields[0]\n    fields_to_extract = fields\n    single_not_embedded_field = False\n    default_convert_underscores = True\n    if len(fields) == 1 and lenient_issubclass(first_field.type_, BaseModel):\n        fields_to_extract = get_cached_model_fields(first_field.type_)\n        single_not_embedded_field = True\n        # If headers are in a Pydantic model, the way to disable convert_underscores\n        # would be with Header(convert_underscores=False) at the Pydantic model level\n        default_convert_underscores = getattr(\n            first_field.field_info, \"convert_underscores\", True\n        )\n\n    params_to_process: Dict[str, Any] = {}\n\n    processed_keys = set()\n\n    for field in fields_to_extract:\n        alias = None\n        if isinstance(received_params, Headers):\n            # Handle fields extracted from a Pydantic Model for a header, each field\n            # doesn't have a FieldInfo of type Header with the default convert_underscores=True\n            convert_underscores = getattr(\n                field.field_info, \"convert_underscores\", default_convert_underscores\n            )\n            if convert_underscores:\n                alias = (\n                    field.alias\n                    if field.alias != field.name\n                    else field.name.replace(\"_\", \"-\")\n                )\n        value = _get_multidict_value(field, received_params, alias=alias)\n        if value is not None:\n            params_to_process[field.name] = value\n        processed_keys.add(alias or field.alias)\n        processed_keys.add(field.name)\n\n    for key, value in received_params.items():\n        if key not in processed_keys:\n            params_to_process[key] = value\n\n    if single_not_embedded_field:\n        field_info = first_field.field_info\n        assert isinstance(field_info, (params.Param, temp_pydantic_v1_params.Param)), (\n            \"Params must be subclasses of Param\"\n        )\n        loc: Tuple[str, ...] = (field_info.in_.value,)\n        v_, errors_ = _validate_value_with_model_field(\n            field=first_field, value=params_to_process, values=values, loc=loc\n        )\n        return {first_field.name: v_}, errors_\n\n    for field in fields:\n        value = _get_multidict_value(field, received_params)\n        field_info = field.field_info\n        assert isinstance(field_info, (params.Param, temp_pydantic_v1_params.Param)), (\n            \"Params must be subclasses of Param\"\n        )\n        loc = (field_info.in_.value, field.alias)\n        v_, errors_ = _validate_value_with_model_field(\n            field=field, value=value, values=values, loc=loc\n        )\n        if errors_:\n            errors.extend(errors_)\n        else:\n            values[field.name] = v_\n    return values, errors\n\n\ndef is_union_of_base_models(field_type: Any) -> bool:\n    \"\"\"Check if field type is a Union where all members are BaseModel subclasses.\"\"\"\n    from fastapi.types import UnionType\n\n    origin = get_origin(field_type)\n\n    # Check if it's a Union type (covers both typing.Union and types.UnionType in Python 3.10+)\n    if origin is not Union and origin is not UnionType:\n        return False\n\n    union_args = get_args(field_type)\n\n    for arg in union_args:\n        if not _is_model_class(arg):\n            return False\n\n    return True\n\n\ndef _should_embed_body_fields(fields: List[ModelField]) -> bool:\n    if not fields:\n        return False\n    # More than one dependency could have the same field, it would show up as multiple\n    # fields but it's the same one, so count them by name\n    body_param_names_set = {field.name for field in fields}\n    # A top level field has to be a single field, not multiple\n    if len(body_param_names_set) > 1:\n        return True\n    first_field = fields[0]\n    # If it explicitly specifies it is embedded, it has to be embedded\n    if getattr(first_field.field_info, \"embed\", None):\n        return True\n    # If it's a Form (or File) field, it has to be a BaseModel (or a union of BaseModels) to be top level\n    # otherwise it has to be embedded, so that the key value pair can be extracted\n    if (\n        isinstance(first_field.field_info, (params.Form, temp_pydantic_v1_params.Form))\n        and not _is_model_class(first_field.type_)\n        and not is_union_of_base_models(first_field.type_)\n    ):\n        return True\n    return False\n\n\nasync def _extract_form_body(\n    body_fields: List[ModelField],\n    received_body: FormData,\n) -> Dict[str, Any]:\n    values = {}\n\n    for field in body_fields:\n        value = _get_multidict_value(field, received_body)\n        field_info = field.field_info\n        if (\n            isinstance(field_info, (params.File, temp_pydantic_v1_params.File))\n            and is_bytes_field(field)\n            and isinstance(value, UploadFile)\n        ):\n            value = await value.read()\n        elif (\n            is_bytes_sequence_field(field)\n            and isinstance(field_info, (params.File, temp_pydantic_v1_params.File))\n            and value_is_sequence(value)\n        ):\n            # For types\n            assert isinstance(value, sequence_types)  # type: ignore[arg-type]\n            results: List[Union[bytes, str]] = []\n\n            async def process_fn(\n                fn: Callable[[], Coroutine[Any, Any, Any]],\n            ) -> None:\n                result = await fn()\n                results.append(result)  # noqa: B023\n\n            async with anyio.create_task_group() as tg:\n                for sub_value in value:\n                    tg.start_soon(process_fn, sub_value.read)\n            value = serialize_sequence_value(field=field, value=results)\n        if value is not None:\n            values[field.alias] = value\n    for key, value in received_body.items():\n        if key not in values:\n            values[key] = value\n    return values\n\n\nasync def request_body_to_args(\n",
    """rich_3905""": "            return all(task.finished for task in self._tasks.values())\n\n    def start(self) -> None:\n        \"\"\"Start the progress display.\"\"\"\n        if not self.disable:\n            self.live.start(refresh=True)\n\n    def stop(self) -> None:\n        \"\"\"Stop the progress display.\"\"\"\n        self.live.stop()\n        if not self.console.is_interactive and not self.console.is_jupyter:\n            self.console.print()\n\n    def __enter__(self) -> Self:\n        self.start()\n        return self\n\n    def __exit__(\n        self,\n        exc_type: Optional[Type[BaseException]],\n        exc_val: Optional[BaseException],\n        exc_tb: Optional[TracebackType],\n    ) -> None:\n        self.stop()",
    """fastapi_14258""": "    ) -> None:\n        \"\"\"\n        Include another `APIRouter` in the same current `APIRouter`.\n\n        Read more about it in the\n        [FastAPI docs for Bigger Applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/).\n\n        ## Example\n\n        ```python\n        from fastapi import APIRouter, FastAPI\n\n        app = FastAPI()\n        internal_router = APIRouter()\n        users_router = APIRouter()\n\n        @users_router.get(\"/users/\")\n        def read_users():\n            return [{\"name\": \"Rick\"}, {\"name\": \"Morty\"}]\n\n        internal_router.include_router(users_router)\n        app.include_router(internal_router)\n        ```\n        \"\"\"\n        if prefix:\n            assert prefix.startswith(\"/\"), \"A path prefix must start with '/'\"\n            assert not prefix.endswith(\"/\"), (\n                \"A path prefix must not end with '/', as the routes will start with '/'\"\n            )\n        else:\n            for r in router.routes:\n                path = getattr(r, \"path\")  # noqa: B009\n                name = getattr(r, \"name\", \"unknown\")\n                if path is not None and not path:\n                    raise FastAPIError(\n                        f\"Prefix and path cannot be both empty (path operation: {name})\"\n                    )\n        if responses is None:\n            responses = {}\n        for route in router.routes:\n            if isinstance(route, APIRoute):\n                combined_responses = {**responses, **route.responses}\n                use_response_class = get_value_or_default(\n                    route.response_class,\n                    router.default_response_class,\n                    default_response_class,\n                    self.default_response_class,\n                )\n                current_tags = []\n                if tags:\n                    current_tags.extend(tags)\n                if route.tags:\n                    current_tags.extend(route.tags)\n                current_dependencies: list[params.Depends] = []\n                if dependencies:\n                    current_dependencies.extend(dependencies)\n                if route.dependencies:\n                    current_dependencies.extend(route.dependencies)\n                current_callbacks = []\n                if callbacks:\n                    current_callbacks.extend(callbacks)\n                if route.callbacks:\n                    current_callbacks.extend(route.callbacks)\n                current_generate_unique_id = get_value_or_default(\n                    route.generate_unique_id_function,\n                    router.generate_unique_id_function,\n                    generate_unique_id_function,\n                    self.generate_unique_id_function,\n                )\n                self.add_api_route(\n                    prefix + route.path,\n                    route.endpoint,\n                    response_model=route.response_model,\n                    status_code=route.status_code,\n                    tags=current_tags,\n",
    """fastapi_15589""": "def request_params_to_args(\n    fields: Sequence[ModelField],\n    received_params: Mapping[str, Any] | QueryParams | Headers,\n) -> tuple[dict[str, Any], list[Any]]:\n    values: dict[str, Any] = {}\n    errors: list[dict[str, Any]] = []\n\n    if not fields:\n        return values, errors\n\n    first_field = fields[0]\n    fields_to_extract = fields\n    single_not_embedded_field = False\n    default_convert_underscores = True\n    if len(fields) == 1 and lenient_issubclass(\n        first_field.field_info.annotation, BaseModel\n    ):\n        fields_to_extract = get_cached_model_fields(first_field.field_info.annotation)\n        single_not_embedded_field = True\n        # If headers are in a Pydantic model, the way to disable convert_underscores\n        # would be with Header(convert_underscores=False) at the Pydantic model level\n        default_convert_underscores = getattr(\n            first_field.field_info, \"convert_underscores\", True\n        )\n\n    params_to_process: dict[str, Any] = {}\n\n    processed_keys = set()\n\n    for field in fields_to_extract:\n        alias = None\n        if isinstance(received_params, Headers):\n            # Handle fields extracted from a Pydantic Model for a header, each field\n            # doesn't have a FieldInfo of type Header with the default convert_underscores=True\n            convert_underscores = getattr(\n                field.field_info, \"convert_underscores\", default_convert_underscores\n            )\n            if convert_underscores:\n                alias = get_validation_alias(field)\n                if alias == field.name:\n                    alias = alias.replace(\"_\", \"-\")\n        value = _get_multidict_value(field, received_params, alias=alias)\n        if value is not None:\n            params_to_process[get_validation_alias(field)] = value\n        processed_keys.add(alias or get_validation_alias(field))\n\n    for key in received_params.keys():\n        if key not in processed_keys:\n            if isinstance(received_params, (ImmutableMultiDict, Headers)):\n                value = received_params.getlist(key)\n                if isinstance(value, list) and (len(value) == 1):\n                    params_to_process[key] = value[0]\n                else:\n                    params_to_process[key] = value\n            else:\n                params_to_process[key] = received_params.get(key)\n\n    if single_not_embedded_field:\n        field_info = first_field.field_info\n        assert isinstance(field_info, params.Param), (\n            \"Params must be subclasses of Param\"\n        )\n        loc: tuple[str, ...] = (field_info.in_.value,)\n        v_, errors_ = _validate_value_with_model_field(\n            field=first_field, value=params_to_process, values=values, loc=loc\n        )\n        return {first_field.name: v_}, errors_\n\n    for field in fields:\n        value = _get_multidict_value(field, received_params)\n        field_info = field.field_info\n        assert isinstance(field_info, params.Param), (\n            \"Params must be subclasses of Param\"\n        )\n        loc = (field_info.in_.value, get_validation_alias(field))\n        v_, errors_ = _validate_value_with_model_field(\n            field=field, value=value, values=values, loc=loc\n        )\n        if errors_:\n            errors.extend(errors_)\n        else:\n            values[field.name] = v_\n    return values, errors\n\n\ndef is_union_of_base_models(field_type: Any) -> bool:\n",
    """rich_3894""": "    def __rich__(self) -> Panel:\n        return Panel.fit(\n            Group(*self._render()),\n            title=self.title,\n            border_style=\"scope.border\",\n            padding=(0, 1),\n        )\n\n    def _get_signature(self, name: str, obj: Any) -> Optional[Text]:\n        \"\"\"Get a signature for a callable.\"\"\"\n        try:\n            _signature = str(signature(obj)) + \":\"\n        except ValueError:\n            _signature = \"(...)\"\n        except TypeError:\n            return None\n\n        source_filename: Optional[str] = None\n        try:\n            source_filename = getfile(obj)\n        except (OSError, TypeError):\n            # OSError is raised if obj has no source file, e.g. when defined in REPL.\n            pass\n\n        callable_name = Text(name, style=\"inspect.callable\")\n        if source_filename:\n            callable_name.stylize(f\"link file://{source_filename}\")\n        signature_text = self.highlighter(_signature)\n\n        qualname = name or getattr(obj, \"__qualname__\", name)\n\n        # If obj is a module, there may be classes (which are callable) to display\n        if inspect.isclass(obj):\n            prefix = \"class\"\n        elif inspect.iscoroutinefunction(obj):\n            prefix = \"async def\"",
# R6-M717 RETIRED SLICES rich_2725 — return-to-6 (same-6 ladder); line-count preserved.
# R6-M717 RETIRED SLICES rich_3296 — return-to-6 (same-6 ladder); line-count preserved.
    """rich_2725""": "    def _render(\n        self, console: \"Console\", options: \"ConsoleOptions\", widths: List[int]\n    ) -> \"RenderResult\":\n        table_style = console.get_style(self.style or \"\")\n\n        border_style = table_style + console.get_style(self.border_style or \"\")\n        _column_cells = (\n            self._get_cells(console, column_index, column)\n            for column_index, column in enumerate(self.columns)\n        )\n        row_cells: List[Tuple[_Cell, ...]] = list(zip(*_column_cells))\n        _box = (\n            self.box.substitute(\n                options, safe=pick_bool(self.safe_box, console.safe_box)\n            )\n            if self.box\n            else None\n        )\n        _box = _box.get_plain_headed_box() if _box and not self.show_header else _box\n\n        new_line = Segment.line()\n\n        columns = self.columns\n        show_header = self.show_header\n        show_footer = self.show_footer\n        show_edge = self.show_edge\n        show_lines = self.show_lines\n        leading = self.leading\n\n        _Segment = Segment\n        if _box:\n            box_segments = [\n                (\n                    _Segment(_box.head_left, border_style),\n                    _Segment(_box.head_right, border_style),\n                    _Segment(_box.head_vertical, border_style),\n                ),\n                (\n                    _Segment(_box.foot_left, border_style),\n                    _Segment(_box.foot_right, border_style),\n                    _Segment(_box.foot_vertical, border_style),\n                ),\n                (\n                    _Segment(_box.mid_left, border_style),\n                    _Segment(_box.mid_right, border_style),\n                    _Segment(_box.mid_vertical, border_style),\n                ),\n            ]\n            if show_edge:\n                yield _Segment(_box.get_top(widths), border_style)\n                yield new_line\n        else:\n            box_segments = []",
    """rich_3296""": "        self, console: \"Console\", options: \"ConsoleOptions\"\n    ) -> \"Measurement\":\n        _, right, _, left = Padding.unpack(self.padding)\n        padding = left + right\n        if self.code_width is not None:\n            width = self.code_width + self._numbers_column_width + padding + 1\n            return Measurement(self._numbers_column_width, width)\n        lines = self.code.splitlines()\n        width = (\n            self._numbers_column_width\n            + padding\n            + (max(cell_len(line) for line in lines) if lines else 0)\n        )\n        if self.line_numbers:\n            width += 1\n        return Measurement(self._numbers_column_width, width)\n\n    def __rich_console__(\n        self, console: Console, options: ConsoleOptions\n    ) -> RenderResult:\n        segments = Segments(self._get_syntax(console, options))\n        if self.padding:\n            yield Padding(\n                segments, style=self._theme.get_background_style(), pad=self.padding\n            )\n        else:\n            yield segments\n\n    def _get_syntax(\n        self,\n        console: Console,\n        options: ConsoleOptions,\n    ) -> Iterable[Segment]:\n        \"\"\"\n        Get the Segments for the Syntax object, excluding any vertical/horizontal padding\n        \"\"\"\n        transparent_background = self._get_base_style().transparent_background\n        code_width = (\n            (\n                (options.max_width - self._numbers_column_width - 1)",
    """fastapi_14794""": """    elif lenient_issubclass(type_annotation, WebSocket):\n        dependant.websocket_param_name = param_name\n        return True\n    elif lenient_issubclass(type_annotation, HTTPConnection):\n        dependant.http_connection_param_name = param_name\n        return True\n    elif lenient_issubclass(type_annotation, Response):\n        dependant.response_param_name = param_name\n        return True\n    elif lenient_issubclass(type_annotation, StarletteBackgroundTasks):\n        dependant.background_tasks_param_name = param_name\n        return True\n    elif lenient_issubclass(type_annotation, SecurityScopes):\n        dependant.security_scopes_param_name = param_name\n        return True\n    return None\n\n\n@dataclass\nclass ParamDetails:\n    type_annotation: Any\n    depends: Optional[params.Depends]\n    field: Optional[ModelField]\n\n\ndef analyze_param(\n    *,\n    param_name: str,\n    annotation: Any,\n    value: Any,\n    is_path_param: bool,\n) -> ParamDetails:\n    field_info = None\n    depends = None\n    type_annotation: Any = Any\n    use_annotation: Any = Any\n    if annotation is not inspect.Signature.empty:\n        use_annotation = annotation\n        type_annotation = annotation\n    # Extract Annotated info\n    if get_origin(use_annotation) is Annotated:\n        annotated_args = get_args(annotation)\n        type_annotation = annotated_args[0]\n        fastapi_annotations = [\n            arg\n            for arg in annotated_args[1:]\n            if isinstance(arg, (FieldInfo, params.Depends))\n        ]\n        fastapi_specific_annotations = [\n            arg\n            for arg in fastapi_annotations\n            if isinstance(\n                arg,\n                (\n                    params.Param,\n                    params.Body,\n                    params.Depends,\n                ),\n            )\n        ]\n        if fastapi_specific_annotations:\n            fastapi_annotation: Union[FieldInfo, params.Depends, None] = (\n                fastapi_specific_annotations[-1]\n            )\n        else:\n            fastapi_annotation = None\n        # Set default for Annotated FieldInfo\n        if isinstance(fastapi_annotation, FieldInfo):\n            # Copy `field_info` because we mutate `field_info.default` below.\n            field_info = copy_field_info(\n                field_info=fastapi_annotation,\n                annotation=use_annotation,\n            )\n            assert (\n                field_info.default == Undefined or field_info.default == RequiredParam\n            ), (\n                f\"`{field_info.__class__.__name__}` default value cannot be set in\"\n                f\" `Annotated` for {param_name!r}. Set the default value with `=` instead.\"\n            )\n            if value is not inspect.Signature.empty:\n                assert not is_path_param, \"Path parameters cannot have default values\"\n                field_info.default = value\n            else:\n                field_info.default = RequiredParam\n        # Get Annotated Depends\n        elif isinstance(fastapi_annotation, params.Depends):\n            depends = fastapi_annotation\n    # Get Depends from default value\n    if isinstance(value, params.Depends):\n        assert depends is None, (\n            \"Cannot specify `Depends` in `Annotated` and default value\"\n            f\" together for {param_name!r}\"\n        )\n        assert field_info is None, (\n            \"Cannot specify a FastAPI annotation in `Annotated` and `Depends` as a\"\n            f\" default value together for {param_name!r}\"\n        )\n        depends = value\n    # Get FieldInfo from default value\n    elif isinstance(value, FieldInfo):\n        assert field_info is None, (\n            \"Cannot specify FastAPI annotations in `Annotated` and default value\"\n            f\" together for {param_name!r}\"\n        )\n        field_info = value\n        if isinstance(field_info, FieldInfo):\n            field_info.annotation = type_annotation\n\n    # Get Depends from type annotation\n""" """    if depends is not None and depends.dependency is None:\n        # Copy `depends` before mutating it\n        depends = copy(depends)\n        depends = dataclasses.replace(depends, dependency=type_annotation)\n\n    # Handle non-param type annotations like Request\n    if lenient_issubclass(\n        type_annotation,\n        (\n            Request,\n            WebSocket,\n            HTTPConnection,\n            Response,\n            StarletteBackgroundTasks,\n            SecurityScopes,\n        ),\n    ):\n        assert depends is None, f\"Cannot specify `Depends` for type {type_annotation!r}\"\n        assert field_info is None, (\n            f\"Cannot specify FastAPI annotation for type {type_annotation!r}\"\n        )\n    # Handle default assignations, neither field_info nor depends was not found in Annotated nor default value\n    elif field_info is None and depends is None:\n        default_value = value if value is not inspect.Signature.empty else RequiredParam\n        if is_path_param:\n            # We might check here that `default_value is RequiredParam`, but the fact is that the same\n            # parameter might sometimes be a path parameter and sometimes not. See\n            # `tests/test_infer_param_optionality.py` for an example.\n            field_info = params.Path(annotation=use_annotation)\n        elif is_uploadfile_or_nonable_uploadfile_annotation(\n            type_annotation\n        ) or is_uploadfile_sequence_annotation(type_annotation):\n            field_info = params.File(annotation=use_annotation, default=default_value)\n        elif not field_annotation_is_scalar(annotation=type_annotation):\n            field_info = params.Body(annotation=use_annotation, default=default_value)\n        else:\n            field_info = params.Query(annotation=use_annotation, default=default_value)\n\n    field = None\n    # It's a field_info, not a dependency\n""",
    """fastapi_14485""": """def _get_flat_fields_from_params(fields: List[ModelField]) -> List[ModelField]:\n    if not fields:\n        return fields\n    first_field = fields[0]\n    if len(fields) == 1 and _is_model_class(first_field.type_):\n        fields_to_extract = get_cached_model_fields(first_field.type_)\n        return fields_to_extract\n    return fields\n\n\ndef get_flat_params(dependant: Dependant) -> List[ModelField]:\n    flat_dependant = get_flat_dependant(dependant, skip_repeats=True)\n    path_params = _get_flat_fields_from_params(flat_dependant.path_params)\n    query_params = _get_flat_fields_from_params(flat_dependant.query_params)\n    header_params = _get_flat_fields_from_params(flat_dependant.header_params)\n    cookie_params = _get_flat_fields_from_params(flat_dependant.cookie_params)\n    return path_params + query_params + header_params + cookie_params\n\n\ndef get_typed_signature(call: Callable[..., Any]) -> inspect.Signature:\n    if sys.version_info >= (3, 10):\n        signature = inspect.signature(call, eval_str=True)\n    else:\n        signature = inspect.signature(call)\n    unwrapped = inspect.unwrap(call)\n    globalns = getattr(unwrapped, \"__globals__\", {})\n    typed_params = [\n        inspect.Parameter(\n            name=param.name,\n            kind=param.kind,\n            default=param.default,\n            annotation=get_typed_annotation(param.annotation, globalns),\n        )\n        for param in signature.parameters.values()\n    ]\n    typed_signature = inspect.Signature(typed_params)\n    return typed_signature\n\n\ndef get_typed_annotation(annotation: Any, globalns: Dict[str, Any]) -> Any:\n    if isinstance(annotation, str):\n        annotation = ForwardRef(annotation)\n        annotation = evaluate_forwardref(annotation, globalns, globalns)\n        if annotation is type(None):\n            return None\n    return annotation\n\n\ndef get_typed_return_annotation(call: Callable[..., Any]) -> Any:\n    if sys.version_info >= (3, 10):\n        signature = inspect.signature(call, eval_str=True)\n    else:\n        signature = inspect.signature(call)\n    unwrapped = inspect.unwrap(call)\n    annotation = signature.return_annotation\n\n    if annotation is inspect.Signature.empty:\n        return None\n\n    globalns = getattr(unwrapped, \"__globals__\", {})\n    return get_typed_annotation(annotation, globalns)\n\n\ndef get_dependant(""",
    'requests_7205': r'''def get_netrc_auth(url, raise_errors=False):
    """Returns the Requests tuple auth for a given url from netrc."""

    netrc_file = os.environ.get("NETRC")
    if netrc_file is not None:
        netrc_locations = (netrc_file,)
    else:
        netrc_locations = (f"~/{f}" for f in NETRC_FILES)

    try:
        from netrc import NetrcParseError, netrc

        netrc_path = None

        for f in netrc_locations:
            loc = os.path.expanduser(f)
            if os.path.exists(loc):
                netrc_path = loc
                break

        # Abort early if there isn't one.
        if netrc_path is None:
            return

        ri = urlparse(url)
        host = ri.hostname

        try:
            _netrc = netrc(netrc_path).authenticators(host)
            if _netrc:
                # Return with login / password
                login_i = 0 if _netrc[0] else 1
                return (_netrc[login_i], _netrc[2])
        except (NetrcParseError, OSError):
            # If there was a parsing error or a permissions issue reading the file,
            # we'll just skip netrc auth unless explicitly asked to raise errors.
            if raise_errors:
                raise

    # App Engine hackiness.
    except (ImportError, AttributeError):
        pass

''',
    'requests_6644': r'''    def request_url(self, request, proxies):
        """Obtain the url to use when making the final request.

        If the message is being sent through a HTTP proxy, the full URL has to
        be used. Otherwise, we should only use the path portion of the URL.

        This should not be called from user code, and is only exposed for use
        when subclassing the
        :class:`HTTPAdapter <requests.adapters.HTTPAdapter>`.

        :param request: The :class:`PreparedRequest <PreparedRequest>` being sent.
        :param proxies: A dictionary of schemes or schemes and hosts to proxy URLs.
        :rtype: str
        """
        proxy = select_proxy(request.url, proxies)
        scheme = urlparse(request.url).scheme

        is_proxied_http_request = proxy and scheme != "https"
        using_socks_proxy = False
        if proxy:
            proxy_scheme = urlparse(proxy).scheme.lower()
            using_socks_proxy = proxy_scheme.startswith("socks")

        url = request.path_url
        if is_proxied_http_request and not using_socks_proxy:
            url = urldefragauth(request.url)

        return url
''',
    'rich_3278': r'''import re
import sys
from contextlib import suppress
from typing import Iterable, NamedTuple, Optional

from .color import Color
from .style import Style
from .text import Text

re_ansi = re.compile(
    r"""
(?:\x1b\](.*?)\x1b\\)|
(?:\x1b([(@-Z\\-_]|\[[0-?]*[ -/]*[@-~]))
""",
    re.VERBOSE,
)''',
}
ISSUES = {
    """fastapi_14786""": """ISSUE (fastapi_14786 in fastapi/fastapi at eacbce24c9d2):
Strip whitespaces from `Authorization` header credentials (RFC 6750 section 2.1).
Problem: get_authorization_scheme_param preserves leading/trailing whitespace in the credential, so `Authorization: Bearer   xxx` yields credentials `"  xxx"`.
Fix: return scheme, param.strip().
Tests: `Other  foobar ` -> ("Other", "foobar"); `Bearer  testtoken ` -> ("Bearer", "testtoken").""",
    """fastapi_13537""": """ISSUE (fastapi_13537 in fastapi/fastapi at 3b4b5ab8c819):
Form values with empty strings must be treated as missing (None default), for HTML-form compatibility. Regression from PR #12134.
Spec: `_get_multidict_value` uses None for both absent values and None defaults. `_extract_form_body` skips None values; a later pass re-adds missing fields from request params, but a form field set to "" is seen as absent, `_get_multidict_value` returns the None default (skipped in pass 1), then pass 2 finds "" in the params and adds it, and validation chokes on "".
Fix: track already-visited fields instead of relying on the values dict (as `request_params_to_args` already does). Keep the extra-key fix. Correct file only.
closes #13533""",
    """rich_3905""": "ISSUE (rich_3905 in Textualize/rich at 96dd4b60e3a7): Disabled Progress must print nothing on non-interactive consoles. Problem: stop() prints unconditionally when non-interactive, leaving a blank line even when disable=True. Fix: gate on disable first (symmetric start/stop). Tests: disabled non-interactive track emits empty string.",
    """fastapi_14258""": """ISSUE (fastapi_14258 in fastapi/fastapi at e94028ab60d1):
Show a clear error on attempt to include a router into itself: router.include_router(router) must raise AssertionError with the EXACT message: Cannot include the same APIRouter instance into itself. Did you mean to include a different router?
(The test uses match= on this exact string.)""",
    """fastapi_15589""": """ISSUE (fastapi_15589 in fastapi/fastapi at 22b02e26f9e8):
With convert_underscores=True (the default), underscore headers must NOT be accepted: only hyphen-separated header names validate; apps opt into underscores via convert_underscores=False.
Behavior: GET /header-requires-hyphen with both x-user-id=hyphenated-value AND x_user_id=underscore-value -> 200 {"x_user_id": "hyphenated-value"} (hyphen wins); with only x_user_id=underscore-value -> 422 with detail loc ["header", "x_user_id"].
Non-empty real fix required.""",
    """rich_3894""": "ISSUE (rich_3894 in Textualize/rich at 4d6d631a3d2d): inspect() crashes on unusual __qualname__ (non-str, e.g. lru_cache + __slots__). Fix: isinstance check, fall back to __name__ then name. Tests: test_qualname_in_slots passes without exception.",
# R6-M717 RETIRED ISSUES rich_2725 — return-to-6 (same-6 ladder); line-count preserved.
# R6-M717 RETIRED ISSUES rich_3296 — return-to-6 (same-6 ladder); line-count preserved.
    """rich_2725""": "ISSUE (rich_2725 in Textualize/rich at 577def22dd83): fix table rendering order of box elements.\n\nfix table rendering order of box elements\n\n## Description\n\n* Previously \"mid\" box elements appeared in last line of table (footer), while \"footer\" box elements appeared mid table body. Reversed that order so mid is truly mid, footer is truly footer.\n* Tested with:\n\n    ```\n    table.box.head_left = '1'\n    table.box.head_vertical = '2'\n    table.box.head_right = '3'\n\n    table.box.mid_left = '4'\n    table.box.mid_vertical = '5'\n    table.box.mid_right = '6'\n\n    table.box.foot_left = '7'\n    table.box.foot_vertical = '8'\n    table.box.foot_right = '9'\n    ```\n\n  After change, correct ordering:\n\n    ```\n    +--------------------------------------------------------------------------+\n    1Date        2Title                            2  Production2    Box Office3\n    |------------ --------------------------------- ------------ --------------|\n    4Dec 20, 20195Star Wars: The Rise of Skywalker 5$275,000,0005  $375,126,1186\n    4May 25, 20185Solo: A Star Wars Story          5$275,000,0005  $393,151,3476\n    7Dec 15, 20178Star Wars Ep. VIII: The Last Jedi8$262,000,0008$1,332,539,8899\n    +--------------------------------------------------------------------------+\n    ```\n\n* All non-skipped prior automated tests pass. No automated tests added. Unclear that additional test for box ordering would add proportionate value.",
    """rich_3296""": "ISSUE (rich_3296 in Textualize/rich at 0d7e598fe7ea): Overriding the background_color of Syntax drops the padding. Problem: __rich_console__ wraps the segments in Padding using the theme background style instead of the base style, so a background_color override does not extend into the padded area. Fix: build the Padding wrapper with the base style. Tests: test_background_color_override_includes_padding passes.",
    """fastapi_14794""": """ISSUE (fastapi_14794 in fastapi/fastapi at 464c359bb03f):
Using Response as a dependency annotation fails: analyze_param() applies Response special-type handling before checking for Depends, raising "AssertionError: Cannot specify Depends for type Response" (starlette Response). Breaks Annotated[Response, Depends(modify_response)] and Response defaults.
Fix: in analyze_param(), check for Depends before applying Response special handling; when Depends is present, call the dependency normally and use its return value. Correct file only: fastapi/dependencies/utils.py.
Tests: test_response_with_depends_annotated (plus 6 more in tests/test_response_dependency.py) passes.""",
    """fastapi_14485""": """ISSUE (fastapi_14485 in fastapi/fastapi at 60699f306b67):",
"Stringified annotations under `if TYPE_CHECKING` never evaluate: get_typed_signature eval_str=True raises NameError on ForwardRef, so test_stringified_annotation_dependency fails (14464/14484).",
"Fix: add _get_signature helper (try eval_str=True, fall back to plain signature on NameError); use it in get_typed_signature + get_typed_return_annotation. Correct file only: fastapi/dependencies/utils.py.",
"Tests: test_get + test_openapi_schema in tests/test_stringified_annotation_dependency.py pass.""",
    'requests_7205': r'''ISSUE (requests_7205 in psf/requests at 1b40fdd): get_netrc_auth returns a truthy (login, password) tuple from an empty default netrc entry instead of None, so bogus empty credentials get sent. Fix: only return when the authenticator tuple has a real non-empty value. Test: test_empty_default_credentials_ignored (netrc with bare default entry gives auth None).''',
    'requests_6644': r'''ISSUE (requests_6644 in psf/requests at 382fc2c, see issue 6643): HTTPAdapter.request_url passes doubled leading slashes (http://host//v:h keeps path //v:h) straight through, confusing urllib3. Fix: in request_url, collapse a leading // to a single / before proxy handling. Test: test_request_url_trims_leading_path_separators.''',
    'rich_3278': r'''ISSUE (rich_3278 in Textualize/rich at 4c5d305b): Text.from_ansi leaks private escape sequences (ESC followed by 0-? with no final byte, e.g. ESC then 0 then x): re_ansi has no alternative matching them so they land in output text. Fix: add an ESC Bracket 0-? alternative to re_ansi. Test: test_strip_private_escape_sequences for codes 0-9 colon semicolon less-than equals greater-than question-mark.''',
}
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
ALLOW = {
    """fastapi_14786""": ["""fastapi/security/utils.py"""],
    """fastapi_13537""": ["""fastapi/dependencies/utils.py"""],
    """rich_3905""": ["rich/progress.py"],
    """fastapi_14258""": ["""fastapi/routing.py"""],
    """fastapi_15589""": ["""fastapi/dependencies/utils.py"""],
    """rich_3894""": ["rich/_inspect.py"],
# R6-M717 RETIRED ALLOW rich_2725 — return-to-6 (same-6 ladder); line-count preserved.
# R6-M717 RETIRED ALLOW rich_3296 — return-to-6 (same-6 ladder); line-count preserved.
    """rich_2725""": ["rich/table.py"],
    """rich_3296""": ["""rich/syntax.py"""],
    """fastapi_14794""": ["""fastapi/dependencies/utils.py"""],
    """fastapi_14485""": ["""fastapi/dependencies/utils.py"""],
    'requests_7205': ["src/requests/utils.py"],
    'requests_6644': ["src/requests/adapters.py"],
    'rich_3278': ["rich/ansi.py"],
}
PROMPTS = {}
for _pid in ISSUES:
    PROMPTS[_pid] = "You are an expert Python engineer. Minimal fix only.\n\n" + ISSUES[_pid] + "\n\nLOCALIZED CODE (verbatim from the base commit; SEARCH blocks must be copied from here byte-for-byte):\n" + SLICES[_pid] + "\n" + CONTRACT
TASKS = {
    """fastapi_14786""": {"repo": """fastapi/fastapi""", "base": """eacbce24c9d299c6a28110d9fc8ac50f53cddb08""", "test_patch": """--- a/tests/test_security_http_base.py
+++ b/tests/test_security_http_base.py
@@ -21,6 +21,12 @@ def test_security_http_base():
     assert response.json() == {"scheme": "Other", "credentials": "foobar"}
 
 
+def test_security_http_base_with_whitespaces():
+    response = client.get("/users/me", headers={"Authorization": "Other  foobar "})
+    assert response.status_code == 200, response.text
+    assert response.json() == {"scheme": "Other", "credentials": "foobar"}
+
+
 def test_security_http_base_no_credentials():
     response = client.get("/users/me")
     assert response.status_code == 401, response.text
--- a/tests/test_security_oauth2_authorization_code_bearer.py
+++ b/tests/test_security_oauth2_authorization_code_bearer.py
@@ -37,6 +37,12 @@ def test_token():
     assert response.json() == {"token": "testtoken"}
 
 
+def test_token_with_whitespaces():
+    response = client.get("/items", headers={"Authorization": "Bearer  testtoken "})
+    assert response.status_code == 200, response.text
+    assert response.json() == {"token": "testtoken"}
+
+
 def test_openapi_schema():
     response = client.get("/openapi.json")
     assert response.status_code == 200, response.text"""},
    """fastapi_13537""": {"repo": """fastapi/fastapi""", "base": """3b4b5ab8c819dce27fbaf0aa0a9c74b7f3255ec0""", "test_patch": """--- a/tests/test_form_default.py
+++ b/tests/test_form_default.py
@@ -0,0 +1,35 @@
+from typing import Optional
+
+from fastapi import FastAPI, File, Form
+from starlette.testclient import TestClient
+from typing_extensions import Annotated
+
+app = FastAPI()
+
+
+@app.post("/urlencoded")
+async def post_url_encoded(age: Annotated[Optional[int], Form()] = None):
+    return age
+
+
+@app.post("/multipart")
+async def post_multi_part(
+    age: Annotated[Optional[int], Form()] = None,
+    file: Annotated[Optional[bytes], File()] = None,
+):
+    return {"file": file, "age": age}
+
+
+client = TestClient(app)
+
+
+def test_form_default_url_encoded():
+    response = client.post("/urlencoded", data={"age": ""})
+    assert response.status_code == 200
+    assert response.text == "null"
+
+
+def test_form_default_multi_part():
+    response = client.post("/multipart", data={"age": ""})
+    assert response.status_code == 200
+    assert response.json() == {"file": None, "age": None}"""},
    """rich_3905""": {"repo": "Textualize/rich", "base": "96dd4b60e3a7", "test_patch": "diff --git a/tests/test_progress.py b/tests/test_progress.py\nindex 0be683c3ea..20f426a4cd 100644\n--- a/tests/test_progress.py\n+++ b/tests/test_progress.py\n@@ -565,6 +565,30 @@ def test_no_output_if_progress_is_disabled() -> None:\n     assert result == expected\n \n \n+def test_no_output_if_progress_is_disabled_non_interactive() -> None:\n+    console = Console(\n+        file=io.StringIO(),\n+        force_interactive=False,\n+        width=60,\n+        color_system=\"truecolor\",\n+        legacy_windows=False,\n+        _environ={},\n+    )\n+    progress = Progress(\n+        console=console,\n+        disable=True,\n+    )\n+    test = [\"foo\", \"bar\", \"baz\"]\n+    expected_values = iter(test)\n+    with progress:\n+        for value in progress.track(test, description=\"test\"):\n+            assert value == next(expected_values)\n+    result = console.file.getvalue()\n+    print(repr(result))\n+    expected = \"\"\n+    assert result == expected\n+\n+\n def test_open() -> None:\n     console = Console(\n         file=io.StringIO(),\n"},
    """fastapi_14258""": {"repo": """fastapi/fastapi""", "base": """e94028ab60d18080810910352bc9129e8046c92d""", "test_patch": """--- a/tests/test_router_circular_import.py
+++ b/tests/test_router_circular_import.py
@@ -0,0 +1,12 @@
+import pytest
+from fastapi import APIRouter
+
+
+def test_router_circular_import():
+    router = APIRouter()
+
+    with pytest.raises(
+        AssertionError,
+        match="Cannot include the same APIRouter instance into itself. Did you mean to include a different router?",
+    ):
+        router.include_router(router)"""},
    """fastapi_15589""": {"repo": """fastapi/fastapi""", "base": """22b02e26f9e8c7e32bd8266e2b0ebe8bb3a0db2b""", "test_patch": """--- a/tests/test_query_cookie_header_model_extra_params.py
+++ b/tests/test_query_cookie_header_model_extra_params.py
@@ -11,6 +11,10 @@ class Model(BaseModel):
     model_config = {"extra": "allow"}
 
 
+class AuthHeaders(BaseModel):
+    x_user_id: str
+
+
 @app.get("/query")
 async def query_model_with_extra(data: Model = Query()):
     return data
@@ -26,6 +30,11 @@ async def cookies_model_with_extra(data: Model = Cookie()):
     return data
 
 
+@app.get("/header-requires-hyphen")
+async def header_model_requires_hyphen(data: AuthHeaders = Header()):
+    return data
+
+
 def test_query_pass_extra_list():
     client = TestClient(app)
     resp = client.get(
@@ -91,6 +100,32 @@ def test_header_pass_extra_single():
     assert resp_json["param2"] == "456"
 
 
+def test_header_model_prefers_hyphenated_header_with_convert_underscores():
+    client = TestClient(app)
+
+    resp = client.get(
+        "/header-requires-hyphen",
+        headers=[
+            ("x-user-id", "hyphenated-value"),
+            ("x_user_id", "underscore-value"),
+        ],
+    )
+
+    assert resp.status_code == 200
+    assert resp.json() == {"x_user_id": "hyphenated-value"}
+
+
+def test_header_model_rejects_underscore_header_with_convert_underscores():
+    client = TestClient(app)
+
+    resp = client.get(
+        "/header-requires-hyphen", headers={"x_user_id": "underscore-value"}
+    )
+
+    assert resp.status_code == 422
+    assert resp.json()["detail"][0]["loc"] == ["header", "x_user_id"]
+
+
 def test_cookie_pass_extra_list():
     client = TestClient(app)
     client.cookies = ["""},
    """rich_3894""": {"repo": "Textualize/rich", "base": "4d6d631a3d2d", "test_patch": "diff --git a/tests/test_inspect.py b/tests/test_inspect.py\nindex 3f6e5b9fe8..d6972fb5ed 100644\n--- a/tests/test_inspect.py\n+++ b/tests/test_inspect.py\n@@ -404,6 +404,19 @@ class Thing:\n     assert render(module, methods=True) == expected\n \n \n+def test_qualname_in_slots():\n+    from functools import lru_cache\n+\n+    @lru_cache\n+    class Klass:\n+        __slots__ = (\"__qualname__\",)\n+\n+    try:\n+        inspect(Klass)\n+    except Exception as e:\n+        assert False, f\"Class with __qualname__ in __slots__ shouldn't raise {e}\"\n+\n+\n @pytest.mark.parametrize(\n     \"special_character,expected_replacement\",\n     (\n"},
# R6-M717 RETIRED TASKS rich_2725 — return-to-6 (same-6 ladder); line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 1/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 2/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 3/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 4/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 5/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 6/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 7/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 8/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 9/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 10/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 11/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 12/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 13/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 14/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 15/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 16/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 17/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 18/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 19/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 20/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 21/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 22/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 23/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 24/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 25/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 26/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 27/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 28/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 29/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 30/31 — return-to-6; line-count preserved.
# R6-M717 RETIRED TASKS rich_3296 block line 31/31 — return-to-6; line-count preserved.
    """rich_2725""": {"repo": "Textualize/rich", "base": "577def22dd83", "test_patch": "--- a/tests/test_table.py\n+++ b/tests/test_table.py\n@@ -1,6 +1,7 @@\n # encoding=utf-8\n \n import io\n+from textwrap import dedent\n \n import pytest\n \n@@ -234,6 +235,134 @@ def test_section():\n     assert output == expected\n \n \n+@pytest.mark.parametrize(\n+    \"show_header,show_footer,expected\",\n+    [\n+        (\n+            False,\n+            False,\n+            dedent(\n+                \"\"\"\n+                abbbbbcbbbbbbbbbcbbbbcbbbbbd\n+                1Dec  2Skywalker2275M2375M 3\n+                4May  5Solo     5275M5393M 6\n+                ijjjjjkjjjjjjjjjkjjjjkjjjjjl\n+                7Dec  8Last Jedi8262M81333M9\n+                qrrrrrsrrrrrrrrrsrrrrsrrrrrt\n+                \"\"\"\n+            ).lstrip(),\n+        ),\n+        (\n+            True,\n+            False,\n+            dedent(\n+                \"\"\"\n+                abbbbbcbbbbbbbbbcbbbbcbbbbbd\n+                1Month2Nickname 2Cost2Gross3\n+                efffffgfffffffffgffffgfffffh\n+                4Dec  5Skywalker5275M5375M 6\n+                4May  5Solo     5275M5393M 6\n+                ijjjjjkjjjjjjjjjkjjjjkjjjjjl\n+                7Dec  8Last Jedi8262M81333M9\n+                qrrrrrsrrrrrrrrrsrrrrsrrrrrt\n+                \"\"\"\n+            ).lstrip(),\n+        ),\n+        (\n+            False,\n+            True,\n+            dedent(\n+                \"\"\"\n+                abbbbbcbbbbbbbbbcbbbbcbbbbbd\n+                1Dec  2Skywalker2275M2375M 3\n+                4May  5Solo     5275M5393M 6\n+                ijjjjjkjjjjjjjjjkjjjjkjjjjjl\n+                4Dec  5Last Jedi5262M51333M6\n+                mnnnnnonnnnnnnnnonnnnonnnnnp\n+                7MONTH8NICKNAME 8COST8GROSS9\n+                qrrrrrsrrrrrrrrrsrrrrsrrrrrt\n+                \"\"\"\n+            ).lstrip(),\n+        ),\n+        (\n+            True,\n+            True,\n+            dedent(\n+                \"\"\"\n+                abbbbbcbbbbbbbbbcbbbbcbbbbbd\n+                1Month2Nickname 2Cost2Gross3\n+                efffffgfffffffffgffffgfffffh\n+                4Dec  5Skywalker5275M5375M 6\n+                4May  5Solo     5275M5393M 6\n+                ijjjjjkjjjjjjjjjkjjjjkjjjjjl\n+                4Dec  5Last Jedi5262M51333M6\n+                mnnnnnonnnnnnnnnonnnnonnnnnp\n+                7MONTH8NICKNAME 8COST8GROSS9\n+                qrrrrrsrrrrrrrrrsrrrrsrrrrrt\n+                \"\"\"\n+            ).lstrip(),\n+        ),\n+    ],\n+)\n+def test_placement_table_box_elements(show_header, show_footer, expected):\n+    \"\"\"Ensure box drawing characters correctly positioned.\"\"\"\n+\n+    table = Table(\n+        box=box.ASCII, show_header=show_header, show_footer=show_footer, padding=0\n+    )\n+\n+    # content rows indicated by numerals, pure dividers by letters\n+    table.box.__dict__.update(\n+        top_left=\"a\",\n+        top=\"b\",\n+        top_divider=\"c\",\n+        top_right=\"d\",\n+        head_left=\"1\",\n+        head_vertical=\"2\",\n+        head_right=\"3\",\n+        head_row_left=\"e\",\n+        head_row_horizontal=\"f\",\n+        head_row_cross=\"g\",\n+        head_row_right=\"h\",\n+        mid_left=\"4\",\n+        mid_vertical=\"5\",\n+        mid_right=\"6\",\n+        row_left=\"i\",\n+        row_horizontal=\"j\",\n+        row_cross=\"k\",\n+        row_right=\"l\",\n+        foot_left=\"7\",\n+        foot_vertical=\"8\",\n+        foot_right=\"9\",\n+        foot_row_left=\"m\",\n+        foot_row_horizontal=\"n\",\n+        foot_row_cross=\"o\",\n+        foot_row_right=\"p\",\n+        bottom_left=\"q\",\n+        bottom=\"r\",\n+        bottom_divider=\"s\",\n+        bottom_right=\"t\",\n+    )\n+\n+    # add content - note headers title case, footers upper case\n+    table.add_column(\"Month\", \"MONTH\", width=5)\n+    table.add_column(\"Nickname\", \"NICKNAME\", width=9)\n+    table.add_column(\"Cost\", \"COST\", width=4)\n+    table.add_column(\"Gross\", \"GROSS\", width=5)\n+\n+    table.add_row(\"Dec\", \"Skywalker\", \"275M\", \"375M\")\n+    table.add_row(\"May\", \"Solo\", \"275M\", \"393M\")\n+    table.add_section()\n+    table.add_row(\"Dec\", \"Last Jedi\", \"262M\", \"1333M\")\n+\n+    console = Console(record=True, width=28)\n+    console.print(table)\n+    output = console.export_text()\n+    print(repr(output))\n+\n+    assert output == expected\n+\n+\n if __name__ == \"__main__\":\n     render = render_tables()\n     print(render)\n"},
    """rich_3296""": {"""repo""": """Textualize/rich""", """base""": """0d7e598fe7ea""", "test_patch": r'''
diff --git a/tests/test_syntax.py b/tests/test_syntax.py
index 37cc293eb4..bbd4c7a5cb 100644
--- a/tests/test_syntax.py
+++ b/tests/test_syntax.py
@@ -406,6 +406,23 @@ def test_syntax_measure():
     assert code.__rich_measure__(console, console.options) == Measurement(3, 24)
 
 
+def test_background_color_override_includes_padding():
+    """Regression test for https://github.com/Textualize/rich/issues/3295"""
+
+    syntax = Syntax(
+        "x = 1",
+        lexer="python",
+        padding=(1, 3),
+        background_color="red",
+    )
+    result = render(syntax)
+    print(repr(result))
+    assert (
+        result
+        == "\x1b[41m                                                                                                    \x1b[0m\n\x1b[41m   \x1b[0m\x1b[38;2;248;248;242;41mx\x1b[0m\x1b[38;2;248;248;242;41m \x1b[0m\x1b[38;2;255;70;137;41m=\x1b[0m\x1b[38;2;248;248;242;41m \x1b[0m\x1b[38;2;174;129;255;41m1\x1b[0m\x1b[41m                                                                                         \x1b[0m\x1b[41m   \x1b[0m\n\x1b[41m                                                                                                    \x1b[0m\n"
+    )
+
+
 if __name__ == "__main__":
     syntax = Panel.fit(
         Syntax(

'''},
    """fastapi_14794""": {"repo": """fastapi/fastapi""", "base": """464c359bb03f""", "test_patch": """--- a/tests/test_response_dependency.py\n+++ b/tests/test_response_dependency.py\n@@ -0,0 +1,173 @@\n""" """+\"\"\"Test using special types (Response, Request, BackgroundTasks) as dependency annotations.\n+\n""" """+These tests verify that special FastAPI types can be used with Depends() annotations\n""" """+and that the dependency injection system properly handles them.\n+\"\"\"\n+\n+from typing import Annotated\n+\n""" """+from fastapi import BackgroundTasks, Depends, FastAPI, Request, Response\n+from fastapi.responses import JSONResponse\n""" """+from fastapi.testclient import TestClient\n+\n+\n+def test_response_with_depends_annotated():\n""" """+    \"\"\"Response type hint should work with Annotated[Response, Depends(...)].\"\"\"\n+    app = FastAPI()\n+\n""" """+    def modify_response(response: Response) -> Response:\n+        response.headers[\"X-Custom\"] = \"modified\"\n+        return response\n+\n""" """+    @app.get(\"/\")\n+    def endpoint(response: Annotated[Response, Depends(modify_response)]):\n+        return {\"status\": \"ok\"}\n+\n""" """+    client = TestClient(app)\n+    resp = client.get(\"/\")\n+\n+    assert resp.status_code == 200\n+    assert resp.json() == {\"status\": \"ok\"}\n""" """+    assert resp.headers.get(\"X-Custom\") == \"modified\"\n+\n+\n+def test_response_with_depends_default():\n""" """+    \"\"\"Response type hint should work with Response = Depends(...).\"\"\"\n+    app = FastAPI()\n+\n""" """+    def modify_response(response: Response) -> Response:\n+        response.headers[\"X-Custom\"] = \"modified\"\n+        return response\n+\n""" """+    @app.get(\"/\")\n+    def endpoint(response: Response = Depends(modify_response)):\n+        return {\"status\": \"ok\"}\n+\n+    client = TestClient(app)\n""" """+    resp = client.get(\"/\")\n+\n+    assert resp.status_code == 200\n+    assert resp.json() == {\"status\": \"ok\"}\n""" """+    assert resp.headers.get(\"X-Custom\") == \"modified\"\n+\n+\n+def test_response_without_depends():\n""" """+    \"\"\"Regular Response injection should still work.\"\"\"\n+    app = FastAPI()\n+\n+    @app.get(\"/\")\n+    def endpoint(response: Response):\n""" """+        response.headers[\"X-Direct\"] = \"set\"\n+        return {\"status\": \"ok\"}\n+\n+    client = TestClient(app)\n+    resp = client.get(\"/\")\n+\n""" """+    assert resp.status_code == 200\n+    assert resp.json() == {\"status\": \"ok\"}\n+    assert resp.headers.get(\"X-Direct\") == \"set\"\n+\n+\n""" """+def test_response_dependency_chain():\n+    \"\"\"Response dependency should work in a chain of dependencies.\"\"\"\n+    app = FastAPI()\n+\n""" """+    def first_modifier(response: Response) -> Response:\n+        response.headers[\"X-First\"] = \"1\"\n+        return response\n+\n""" """+    def second_modifier(\n+        response: Annotated[Response, Depends(first_modifier)],\n+    ) -> Response:\n""" """+        response.headers[\"X-Second\"] = \"2\"\n+        return response\n+\n+    @app.get(\"/\")\n""" """+    def endpoint(response: Annotated[Response, Depends(second_modifier)]):\n+        return {\"status\": \"ok\"}\n+\n+    client = TestClient(app)\n""" """+    resp = client.get(\"/\")\n+\n+    assert resp.status_code == 200\n+    assert resp.headers.get(\"X-First\") == \"1\"\n""" """+    assert resp.headers.get(\"X-Second\") == \"2\"\n+\n+\n+def test_response_dependency_returns_different_response_instance():\n""" """+    \"\"\"Dependency that returns a different Response instance should work.\n+\n""" """+    When a dependency returns a new Response object (e.g., JSONResponse) instead\n""" """+    of modifying the injected one, the returned response should be used and any\n+    modifications to it in the endpoint should be preserved.\n""" """+    \"\"\"\n+    app = FastAPI()\n+\n+    def default_response() -> Response:\n+        response = JSONResponse(content={\"status\": \"ok\"})\n""" """+        response.headers[\"X-Custom\"] = \"initial\"\n+        return response\n+\n+    @app.get(\"/\")\n""" """+    def endpoint(response: Annotated[Response, Depends(default_response)]):\n+        response.headers[\"X-Custom\"] = \"modified\"\n""" """+        return response\n+\n+    client = TestClient(app)\n+    resp = client.get(\"/\")\n+\n+    assert resp.status_code == 200\n""" """+    assert resp.json() == {\"status\": \"ok\"}\n+    assert resp.headers.get(\"X-Custom\") == \"modified\"\n+\n+\n+# Tests for Request type hint with Depends\n""" """+def test_request_with_depends_annotated():\n+    \"\"\"Request type hint should work in dependency chain.\"\"\"\n+    app = FastAPI()\n+\n""" """+    def extract_request_info(request: Request) -> dict:\n+        return {\n+            \"path\": request.url.path,\n""" """+            \"user_agent\": request.headers.get(\"user-agent\", \"unknown\"),\n+        }\n+\n+    @app.get(\"/\")\n+    def endpoint(\n""" """+        info: Annotated[dict, Depends(extract_request_info)],\n+    ):\n+        return info\n+\n+    client = TestClient(app)\n""" """+    resp = client.get(\"/\", headers={\"user-agent\": \"test-agent\"})\n+\n+    assert resp.status_code == 200\n""" """+    assert resp.json() == {\"path\": \"/\", \"user_agent\": \"test-agent\"}\n+\n+\n+# Tests for BackgroundTasks type hint with Depends\n""" """+def test_background_tasks_with_depends_annotated():\n+    \"\"\"BackgroundTasks type hint should work with Annotated[BackgroundTasks, Depends(...)].\"\"\"\n""" """+    app = FastAPI()\n+    task_results = []\n+\n+    def background_task(message: str):\n+        task_results.append(message)\n+\n""" """+    def add_background_task(background_tasks: BackgroundTasks) -> BackgroundTasks:\n""" """+        background_tasks.add_task(background_task, \"from dependency\")\n+        return background_tasks\n+\n+    @app.get(\"/\")\n+    def endpoint(\n""" """+        background_tasks: Annotated[BackgroundTasks, Depends(add_background_task)],\n+    ):\n""" """+        background_tasks.add_task(background_task, \"from endpoint\")\n+        return {\"status\": \"ok\"}\n+\n+    client = TestClient(app)\n""" """+    resp = client.get(\"/\")\n+\n+    assert resp.status_code == 200\n+    assert \"from dependency\" in task_results\n""" """+    assert \"from endpoint\" in task_results\n\n"""},
    """fastapi_14485""": {"repo": """fastapi/fastapi""", "base": """60699f306b67""", "test_patch": """--- a/tests/test_stringified_annotation_dependency.py\n+++ b/tests/test_stringified_annotation_dependency.py\n@@ -0,0 +1,80 @@\n+from __future__ import annotations\n+\n+from typing import TYPE_CHECKING\n+\n+import pytest\n+from fastapi import Depends, FastAPI\n+from fastapi.testclient import TestClient\n+from inline_snapshot import snapshot\n+from typing_extensions import Annotated\n+\n+if TYPE_CHECKING:  # pragma: no cover\n+    from collections.abc import AsyncGenerator\n+\n+\n+class DummyClient:\n+    async def get_people(self) -> list:\n+        return [\"John Doe\", \"Jane Doe\"]\n+\n+    async def close(self) -> None:\n+        pass\n+\n+\n+async def get_client() -> AsyncGenerator[DummyClient, None]:\n+    client = DummyClient()\n+    yield client\n+    await client.close()\n+\n+\n+Client = Annotated[DummyClient, Depends(get_client)]\n+\n+\n+@pytest.fixture(name=\"client\")\n+def client_fixture() -> TestClient:\n+    app = FastAPI()\n+\n+    @app.get(\"/\")\n+    async def get_people(client: Client) -> list:\n+        return await client.get_people()\n+\n+    client = TestClient(app)\n+    return client\n+\n+\n+def test_get(client: TestClient):\n+    response = client.get(\"/\")\n+    assert response.status_code == 200, response.text\n+    assert response.json() == [\"John Doe\", \"Jane Doe\"]\n+\n+\n+def test_openapi_schema(client: TestClient):\n+    response = client.get(\"/openapi.json\")\n+    assert response.status_code == 200, response.text\n+    assert response.json() == snapshot(\n+        {\n+            \"openapi\": \"3.1.0\",\n+            \"info\": {\"title\": \"FastAPI\", \"version\": \"0.1.0\"},\n+            \"paths\": {\n+                \"/\": {\n+                    \"get\": {\n+                        \"summary\": \"Get People\",\n+                        \"operationId\": \"get_people__get\",\n+                        \"responses\": {\n+                            \"200\": {\n+                                \"description\": \"Successful Response\",\n+                                \"content\": {\n+                                    \"application/json\": {\n+                                        \"schema\": {\n+                                            \"items\": {},\n+                                            \"type\": \"array\",\n+                                            \"title\": \"Response Get People  Get\",\n+                                        }\n+                                    }\n+                                },\n+                            }\n+                        },\n+                    }\n+                }\n+            },\n+        }\n+    )"""},
    'requests_7205': {"repo": "psf/requests", "base": "1b40fdd004bfc8ba5301bcf8a6908264e9b6b877", "test_patch": r'''--- a/tests/test_utils.py
+++ b/tests/test_utils.py
@@ -170,6 +170,16 @@ def test_not_vulnerable_to_bad_url_parsing(self, tmp_path, monkeypatch):
         auth = get_netrc_auth("http://example.com:@evil.com/&apos;")
         assert auth is None
 
+    def test_empty_default_credentials_ignored(self, tmp_path, monkeypatch):
+        """Empty default credentials should not be returned."""
+        netrc_path = tmp_path / ".netrc"
+        monkeypatch.setenv("NETRC", str(netrc_path))
+        with open(netrc_path, "w") as f:
+            f.write("machine example.com login user password pass\ndefault\n")
+
+        auth = get_netrc_auth("http://httpbin.org/")
+        assert auth is None
+
 
 class TestToKeyValList:
     @pytest.mark.parametrize('''},
    'requests_6644': {"repo": "psf/requests", "base": "382fc2c0c6c0ef0874bc65bc1175f97c073e5086", "test_patch": r'''--- a/tests/test_adapters.py
+++ b/tests/test_adapters.py
@@ -0,0 +1,8 @@
+import requests.adapters
+
+
+def test_request_url_trims_leading_path_separators():
+    """See also https://github.com/psf/requests/issues/6643."""
+    a = requests.adapters.HTTPAdapter()
+    p = requests.Request(method="GET", url="http://127.0.0.1:10000//v:h").prepare()
+    assert "/v:h" == a.request_url(p, {})'''},
    'rich_3278': {"repo": "Textualize/rich", "base": "4c5d305bb902ce97011666ada19e48d0b27b49e1", "test_patch": r'''--- a/tests/test_ansi.py
+++ b/tests/test_ansi.py
@@ -68,3 +68,17 @@ def test_decode_issue_2688(ansi_bytes, expected_text):
     text = Text.from_ansi(ansi_bytes.decode())
 
     assert str(text) == expected_text
+
+
+@pytest.mark.parametrize("code", [*"0123456789:;<=>?"])
+def test_strip_private_escape_sequences(code):
+    text = Text.from_ansi(f"\x1b{code}x")
+
+    console = Console(force_terminal=True)
+
+    with console.capture() as capture:
+        console.print(text)
+
+    expected = "x\n"
+
+    assert capture.get() == expected'''},
}
REWRITE_LOW_TERSE = {"model": "tinfoil/gemma4-31b", "reasoningEffort": "low"}
FILE_HINTS = {
    "fastapi_14786": "Edit ONLY fastapi/security/utils.py (get_authorization_scheme_param, add .strip()).",
    "fastapi_13537": "Edit ONLY fastapi/dependencies/utils.py (_extract_form_body / visited fields + extra-key fix). Do NOT touch fastapi/routing.py.",
    """rich_3905""": "Edit ONLY rich/progress.py (Progress start/stop symmetry).",
    "fastapi_14258": "Edit ONLY fastapi/routing.py (APIRouter.include_router self-guard, AssertionError).",
    "fastapi_15589": "Edit ONLY fastapi/dependencies/utils.py (query/cookie/header model extra params). Output a REAL diff, never empty.",
    """rich_3894""": "Edit ONLY rich/_inspect.py (_get_signature qualname fallback).",
# R6-M717 RETIRED FILE_HINTS rich_2725 — return-to-6 (same-6 ladder); line-count preserved.
# R6-M717 RETIRED FILE_HINTS rich_3296 — return-to-6 (same-6 ladder); line-count preserved.
    """rich_2725""": "Edit ONLY rich/table.py (box mid/foot ordering in _render).",
    """rich_3296""": "Edit ONLY rich/syntax.py (__rich_console__ padding style).",
    "fastapi_14794": "Edit ONLY fastapi/dependencies/utils.py (analyze_param: check Depends before Response special-casing; see tests/test_response_dependency.py).",
    "fastapi_14485": "Edit ONLY fastapi/dependencies/utils.py (_get_signature eval_str-try/fallback in get_typed_signature/get_typed_return_annotation).",
}
EDGE_HINTS = {
    "fastapi_14786": "Must return scheme, param.strip().",
    "fastapi_13537": "Track visited fields, keep extra-key fix, correct file only.",
    """rich_3905""": "Repro disabled non-interactive track first; symmetric gate.",
    "fastapi_14258": "Raise AssertionError with exact message on router.include_router(router).",
    "fastapi_15589": "Non-empty diff required; empty output = FAIL, retry.",
    """rich_3894""": "Repro lru_cache + __slots__ inspect first; type-check fallback.",
# R6-M717 RETIRED EDGE_HINTS rich_2725 — return-to-6 (same-6 ladder); line-count preserved.
# R6-M717 RETIRED EDGE_HINTS rich_3296 — return-to-6 (same-6 ladder); line-count preserved.
    """rich_2725""": "Repro box-order matrix first; mid-before-foot.",
    """rich_3296""": "Padding wrapper must use the base style, not the theme background style.",
    "fastapi_14794": "Response + Depends: call the dependency normally and use its return value; never assert on the type.",
    "fastapi_14485": "TYPE_CHECKING strings need eval_str attempt with NameError fallback; resolve from unwrapped globals; correct file only.",
}
ORACLES = {
    "fastapi_14786": "ORACLE: return scheme, param.strip().",
    "fastapi_13537": "ORACLE: track visited fields; extra keys pass through; correct file only.",
    """rich_3905""": "",
    "fastapi_14258": "ORACLE: raise AssertionError with EXACT message: Cannot include the same APIRouter instance into itself. Did you mean to include a different router? (test uses match= on this string).",
    "fastapi_15589": "ORACLE: mark BOTH the converted alias and the original field alias as processed (gold adds processed_keys for the lookup alias AND get_validation_alias(field)); non-empty diff required; empty output = FAIL.",
    """rich_3894""": "",
# R6-M717 RETIRED ORACLES rich_2725 — return-to-6 (same-6 ladder); line-count preserved.
# R6-M717 RETIRED ORACLES rich_3296 — return-to-6 (same-6 ladder); line-count preserved.
    """rich_2725""": "",
    """rich_3296""": "",
    "fastapi_14794": "ORACLE: in analyze_param, check Depends before Response special handling; correct file fastapi/dependencies/utils.py only.",
    "fastapi_14485": "ORACLE: _get_signature tries inspect.signature(call, eval_str=True), except NameError retries plain; both typed getters use it.",
}
PROMPTS["fastapi_15589"] += "\n" + FILE_HINTS["fastapi_15589"]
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

async def ask(s, pid, prompt):
    full = CONTRACT + " Emit exactly ONE FILE:/SEARCH/REPLACE triple; SEARCH must be a verbatim copy of source lines (full signature, no truncation) or the reply voids.\n\n" + prompt
    last = ""
    for attempt in range(3):
        q = full if attempt == 0 else "INVALID prior output (unparseable block, wrong FILE, or ambiguous SEARCH). Resubmit BLOCKS ONLY, correct FILE, SEARCH copied verbatim from LOCALIZED CODE.\n\n" + full
        reply = await s.send(q, rewrite=REWRITE_LOW_TERSE)
        last = reply
        b = reply.strip()
        if b.startswith("```"):
            ls = b.split("\n")
            b = "\n".join(ls[1:-1] if ls[-1].strip().startswith("```") else ls[1:])
        bl = _parse_blocks(b)
        if bl and all(p in ALLOW.get(pid, []) for (p, _s, _r) in bl):
            return reply.replace("```", "")
        print("RETRY " + pid + " attempt=" + str(attempt + 1) + " len=" + str(len(reply)), flush=True)
    return last

_DEPS_OK = False
_DEPS_LOCK = threading.Lock()
PYTESTS = {
    "fastapi_14786": "tests/test_security_http_base.py",
    "fastapi_13537": "tests/test_form_default.py",
    """rich_3905""": "tests/test_progress.py -k test_no_output_if_progress_is_disabled_non_interactive",
    "fastapi_14258": "tests/test_router_circular_import.py",
    "fastapi_15589": "tests/test_query_cookie_header_model_extra_params.py",
    """rich_3894""": "tests/test_inspect.py -k test_qualname_in_slots",
# R6-M717 RETIRED PYTESTS rich_2725 — return-to-6 (same-6 ladder); line-count preserved.
# R6-M717 RETIRED PYTESTS rich_3296 — return-to-6 (same-6 ladder); line-count preserved.
    """rich_2725""": "tests/test_table.py -k test_placement_table_box_elements",
    """rich_3296""": "tests/test_syntax.py -k test_background_color_override_includes_padding",
    "fastapi_14794": "tests/test_response_dependency.py -k test_response_with_depends_annotated",
    "fastapi_14485": "tests/test_stringified_annotation_dependency.py -k \"test_get or test_openapi_schema\"",
    'requests_7205': "tests/test_utils.py",
    'requests_6644': "tests/test_adapters.py -k test_request_url_trims_leading_path_separators",
    'rich_3278': 'tests/test_ansi.py -k "test_strip_private_escape_sequences or test_decode_issue_2688"',
}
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
        _DEPS_OK = True


def sh(cmd, **kw):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=kw.get("timeout", 300))
    return p.returncode, (p.stdout or "")[-2000:] + (p.stderr or "")[-2000:]

# SLICE-2 Turn-2 feedback: harness records actionable failure tails here;
# main() sends at most ONE follow-up per pid in the same session.
FAIL_TAILS = {}
def harness(pid, reply, t, tag=None):
    body = reply.strip()
    if body.startswith("```"):
        ls = body.split("\n")
        body = "\n".join(ls[1:-1] if ls[-1].strip().startswith("```") else ls[1:])
    blocks = _parse_blocks(body)
    if not blocks:
        print("EMPTY-DIFF " + pid + " len=" + str(len(body)), flush=True)
        FAIL_TAILS[pid] = "no parseable FILE:/SEARCH blocks in reply len=" + str(len(body)) + " — resubmit BLOCKS ONLY, SEARCH copied verbatim from LOCALIZED CODE slice"
        return "empty len=" + str(len(body))
    ok_paths = ALLOW.get(pid, [])
    for (path, _s, _r) in blocks:
        if path not in ok_paths:
            print("WRONG-FILE " + pid + " " + path, flush=True)
            FAIL_TAILS[pid] = "wrong FILE " + path + " — allowed: " + str(ok_paths); return "wrong-file " + path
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
    try:
        urllib.request.urlretrieve(url, work + "/src.tgz")
    except Exception as e:
        print("FETCH-FAIL " + pid + " " + str(e)[:200], flush=True)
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
        elif n == 0:
            # SLICE-2 whitespace fallback: trailing-whitespace-insensitive
            # match, applied ONLY on a strictly unique line-range hit
            # (verified before replace). Still a miss otherwise.
            new_content = None
            olines = content.split("\n")
            norm = "\n".join(ln.rstrip() for ln in olines)
            nsearch = "\n".join(ln.rstrip() for ln in search.split("\n"))
            if nsearch.strip() and norm.count(nsearch) == 1:
                start = norm.find(nsearch)
                pre = norm[:start].count("\n")
                nlines = nsearch.count("\n") + 1
                if pre + nlines <= len(olines):
                    cand = "\n".join(olines[pre:pre + nlines])
                    if "\n".join(ln.rstrip() for ln in cand.split("\n")) == nsearch:
                        print("SEARCH-WSFALLBACK " + pid + " " + path + " lines=" + str(nlines), flush=True)
                        olines[pre:pre + nlines] = repl.split("\n")
                        new_content = "\n".join(olines)
            if new_content is None:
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
    sh("cd " + work + " && git apply test_patch.diff 2>&1 | head -5; echo TEST_APPLIED_RC=$?", timeout=60)
    ensure_deps()
    # H26 CONTAINER-B MIRROR: grade FULL test files touched by test_patch (no -k).
    # -k scoping let plausible-shape diffs collect while failing sibling/new
    # assertions in the same files (6589/7205/7433 dark zone) and let 7328
    # collect on its pre-existing node without running its added test.
    # Protected-path reset is already structural: wrong-file voids any test edit
    # via ALLOW before we get here. Binary RESOLVED iff exit 0 + tests>0 +
    # failures==0 + errors==0 (A7). Return-string contract unchanged (testrc=0/1)
    # so T2 triggers + verdict parsers keep working.
    tfs = " ".join(TESTFILES.get(pid, []))
    trc, tout = sh("cd " + work + " && " + pyenv + " python -m pytest " + tfs + " --junitxml=junit.xml -v --tb=short -W ignore::PendingDeprecationWarning -W ignore::DeprecationWarning -p no:cacheprovider -p no:unraisableexception > pytest_out.txt 2>&1; echo PYTEST_RC=$?; tail -15 pytest_out.txt", timeout=600)
    sh("cp " + work + "/pytest_out.txt " + OUT_DIR + "/" + tag + ".pytest.txt", timeout=30)
    import re as _re
    _m = _re.search(r"PYTEST_RC=(\d+)", tout)
    _ptr = _m.group(1) if _m else "?"
    _jx = ""
    try:
        _jx = open(work + "/junit.xml").read()
    except Exception as e:
        _jx = ""
    _mt = _re.search(r'<testsuite[^>]*tests="(\d+)"', _jx)
    _tests = int(_mt.group(1)) if _mt else 0
    _mf = _re.search(r'<testsuite[^>]*failures="(\d+)"', _jx)
    _mff = int(_mf.group(1)) if _mf else 999
    _me = _re.search(r'<testsuite[^>]*errors="(\d+)"', _jx)
    _mee = int(_me.group(1)) if _me else 999
    _resolved = (str(_ptr) == "0" and _tests > 0 and _mff == 0 and _mee == 0)
    print("GRADE " + pid + " resolved=" + str(int(_resolved)) + " tests=" + str(_tests) + " failures=" + str(_mff) + " errors=" + str(_mee) + " pytest_rc=" + _ptr, flush=True)
    if not _resolved:
        FAIL_TAILS[pid] = "containerB fail (resolved=0 tests=" + str(_tests) + " failures=" + str(_mff) + " errors=" + str(_mee) + " pytest_rc=" + str(_ptr) + " blocks " + str(len(applied)) + "/" + str(n_bl) + "):\n" + tout[-1500:]
    print("APPLIED " + pid + " " + str(len(applied)) + "/" + str(n_bl) + " blocks", flush=True)
    print("TEST-RESULT " + pid + " rc=" + str(trc) + " pytest_rc=" + ("0" if _resolved else "1") + " " + tout[-800:], flush=True)
    return "collected len=" + str(len(reply)) + " testrc=" + ("0" if _resolved else "1") + " blocks=" + str(len(applied)) + "/" + str(n_bl)

async def main():
    s = DuckAISession(model="tinfoil/gemma4-31b", timeout=240.0)
    results = {}
    replies = {}
    if True:  # (was try/finally-close; close moved after TURN-2)
        for pid, prompt in PROMPTS.items():
            t = TASKS[pid]
            print("=== TASK " + pid + " (" + t["repo"] + "@" + t["base"][:12] + ") ===", flush=True)
            try:
                reply = await ask(s, pid, prompt)
            except Exception as e:
                print("CHAT-FAIL " + pid + " " + str(e)[:300], flush=True)
                results[pid] = "chat-fail"
                continue
            print("REPLY-OK " + pid + " len=" + str(len(reply)), flush=True)
            replies[pid] = reply
            # SLICE-2: save the FULL raw reply (13920/14258 diagnosis needs
            # the unmodified model text, not just parsed blocks).
            try:
                os.makedirs("/tmp/duck6_out", exist_ok=True)
                open("/tmp/duck6_out/" + pid + ".reply.txt", "w").write(reply)
            except Exception as e:
                print("REPLY-SAVE-FAIL " + pid + " " + str(e)[:120], flush=True)
    # (no close here — session stays open for TURN-2 below; closed after)
    import asyncio as _a
    async def run_one(pid):
        return pid, await _a.to_thread(harness, pid, replies[pid], TASKS[pid])
    out = await _a.gather(*[run_one(pid) for pid in replies])
    for pid, res in out:
        results[pid] = res
        print("SCORED-COLLECTED " + pid + " " + res, flush=True)
    # TURN-2 (SLICE-2): ONE follow-up in the SAME session for actionable
    # harness failures only: pytest_rc=1 (real test failures, e.g. 7427
    # prelocalhost tail), search-miss, empty. Env/collection failures
    # (pytest_rc 2/4/5) are NOT model faults — no retry, no variance burn.
    try:
        t2pids = []
        for pid, res in out:
            if res.startswith("search-miss") or res.startswith("empty") or res.startswith("wrong-file"):
                t2pids.append(pid)
            elif "testrc=1" in res:
                t2pids.append(pid)
        for pid in t2pids:  # R6: T2 net restored (return-to-6 baseline, M717)
            tail = FAIL_TAILS.get(pid, "")[-1500:]
            fb = ("HARNESS FEEDBACK on your prior BLOCKS for " + pid + ":\n" + tail
                  + "\nResubmit BLOCKS ONLY (same contract: FILE:/SEARCH/======/>>>>>>, SEARCH copied verbatim from LOCALIZED CODE). Minimal fix only.\n\n" + PROMPTS[pid])
            try:
                reply2 = await s.send(fb, rewrite=REWRITE_LOW_TERSE)
            except Exception as e:
                print("TURN2-FAIL " + pid + " " + str(e)[:200], flush=True)
                continue
            print("REPLY2-OK " + pid + " len=" + str(len(reply2)), flush=True)
            try:
                open("/tmp/duck6_out/" + pid + ".reply2.txt", "w").write(reply2)
            except Exception:
                pass
            res2 = await _a.to_thread(harness, pid, reply2, TASKS[pid])
            results[pid] = res2 + " [turn2]"
            print("SCORED-COLLECTED-T2 " + pid + " " + results[pid], flush=True)
    finally:
        await s.close()
    print("STAGEA-RESULTS " + str(results), flush=True)

# C6: entry point moved to file end (main_c defined below)

# C6-COMPOSITE (M719): paired slots. ONE reply fixes TWO halves across two repos.
# Slot counts iff BOTH halves hit testrc=0. Shakedown vehicle: diagnose-only on fail.
# H6-HARDER-WITHIN-6 (M786): pool locked at hold-6, no new tasks. H1/H2 = old 5-6 hardest as singles floor; D1/D2 = doubles, one reply+budget, conjunction.
# PRE-REG: predict 3/4 slots (H1 hold 15589-T1 3/4-recent; H2 RISK 3894 wrong-file attractor; D2 converts 14786+3905 both 4/4 deterministic; D1 converts iff 13537 right-file).
# KILLS: H2 miss => hardest-as-floor too hard (floor claim dies, revert to C6-style pairs); D1 miss via 13537-WF => attractor persists under joint budget; D2 miss => determinism was envelope-specific.
# L6-LADDER-CROSS-REPO (M793): difficulty ladder across repos from locked+mined pool.
# S1/S2 easy singles (singular dependency); S3 medium new-env single (requests src-layout);
# S4 harder cross-repo double (one reply+budget, conjunction); S5 harder fastapi harmony quad
# (one reply, per-member trees, conjunction; 13537+15589 share utils.py so SEARCH ownership
# is resolved by SLICES-containment, not ALLOW order); S6 hardest triple gauntlet (3 repos).
# Repeats across slots deliberate (solo/double/quad dilution lens on 14786+13537).
# Slot counts iff ALL its members hit testrc=0. Score /6.
# W-WIDTH (M825 follow-up): proven-member width ladder x4 (triples W_T1/T2 + quads W_Q1/Q2). Pre-reg scratch/width-prereg.json.
# N4 (M869 follow-up of W/A3/A5): EASYTRIPLE tests count-vs-difficulty (all-easy triple); EASYDOUBLE positive control (cap says <=2 converts); QUINT monotonicity (5-pack, predict empty). Pre-reg scratch/n4-prereg.json.
COMPOSITE_GROUPS = {
    "AX_S1": ["fastapi_5077"],
    "AX_S2": ["fastapi_9425"],
    "AX_S3": ["fastapi_13920"],
    "AX_S4": ["fastapi_14258"],
    "AX_S5": ["fastapi_14479"],
    "AX_S6": ["fastapi_14786"],
    "AX_S7": ["requests_7328"],
    "AX_S8": ["requests_7427"],
    "AX_S9": ["requests_7433"],
    "AX_S10": ["requests_6589"],
    "AX_S11": ["requests_7205"],
}
# APEX6-V1 DATA (staged 2026-11-29, lock apex6-lock.json, pre-reg apex6-prereg.json; vault V1/V2 SEALED, not in vehicle).
SLICES["textual_6592"] = "BRACKETED_PASTE_START: Final[str] = \"\\x1b[200~\"\n\"\"\"Sequence received when a bracketed paste event starts.\"\"\"\nBRACKETED_PASTE_END: Final[str] = \"\\x1b[201~\"\n\"\"\"Sequence received when a bracketed paste event ends.\"\"\"\nFOCUSIN: Final[str] = \"\\x1b[I\"\n\"\"\"Sequence received when the terminal receives focus.\"\"\"\nFOCUSOUT: Final[str] = \"\\x1b[O\"\n\"\"\"Sequence received when focus is lost from the terminal.\"\"\"\n\nSPECIAL_SEQUENCES = {BRACKETED_PASTE_START, BRACKETED_PASTE_END, FOCUSIN, FOCUSOUT}\n\"\"\"Set of special sequences.\"\"\"\n\n_re_extended_key: Final[re.Pattern[str]] = re.compile(\n    r\"\\x1b\\[((?:\\d*;?){2,3})([u~ABCDEFHPQRS])\"\n)\n_re_in_band_window_resize: Final[re.Pattern[str]] = re.compile(\n    r\"\\x1b\\[48;(\\d+(?:\\:.*?)?);(\\d+(?:\\:.*?)?);(\\d+(?:\\:.*?)?);(\\d+(?:\\:.*?)?)t\"\n)\n\n\nIS_ITERM = (\n    os.environ.get(\"LC_TERMINAL\", \"\") == \"iTerm2\"\n    or os.environ.get(\"TERM_PROGRAM\", \"\") == \"iTerm.app\"\n)\n\nSPECIAL_KEY_TO_CHARACTER: Final = {\n    \"backspace\": \"\\x7f\",\n    \"enter\": \"\\r\",\n    \"tab\": \"\\t\",\n}\n"
ISSUES["textual_6592"] = "ISSUE (textual_6592 in Textualize/textual): Kitty extended keys with multiple codepoints are misparsed. The extended-key pattern rejects colons, so a sequence like ESC[58;2;126:47u does not yield the expected keys ('~/'). Tests: test_extended_keys (sanity 'a' + the colon sequence)."
ALLOW["textual_6592"] = ["src/textual/_xterm_parser.py"]
TASKS["textual_6592"] = {"repo": "Textualize/textual", "base": "aea9d4b5529841757aead36670a8a7f75aa61ed9", "test_patch": "--- a/tests/test_xterm_parser.py\n+++ b/tests/test_xterm_parser.py\n@@ -211,6 +211,26 @@ def test_keys(parser, sequence: str, key: str) -> None:\n     assert event.key == key\n \n \n+@pytest.mark.parametrize(\n+    \"sequence,keys\",\n+    [\n+        (\"a\", \"a\"),  # Sanity check\n+        (\n+            \"\\x1b[58;2;126:47u\",\n+            \"~/\",\n+        ),  # press option+n folloed by forwards slash, emits ~/ on international keyboards\n+    ],\n+)\n+def test_extended_keys(parser, sequence: str, keys: str) -> None:\n+    \"\"\"Test kitty key sequences that produce multiple keys.\"\"\"\n+    events = []\n+    for event in parser.feed(sequence):\n+        assert isinstance(event, Key)\n+        events.append(event)\n+    parsed_keys = \"\".join([event.character for event in events])\n+    assert parsed_keys == keys\n+\n+\n @pytest.mark.parametrize(\n     \"sequence, event_type, shift, meta\",\n     [\n"}
PYTESTS["textual_6592"] = "tests/test_xterm_parser.py::test_extended_keys"
SLICES["marshmallow_3082"] = "        self,\n        nested: Schema | SchemaMeta | str | typing.Callable[[], Schema],\n        field_name: str,\n        *,\n        many: bool = False,\n        unknown: types.UnknownOption | None = None,\n        **kwargs: Unpack[_BaseFieldKwargs],\n    ):\n        super().__init__(\n            nested, only=(field_name,), many=many, unknown=unknown, **kwargs\n        )\n        self.field_name = field_name\n\n    @property\n    def _field_data_key(self) -> str:\n        only_field = self.schema.fields[self.field_name]\n        return only_field.data_key or self.field_name\n\n    def _serialize(self, nested_obj, attr, obj, **kwargs):\n        ret = super()._serialize(nested_obj, attr, obj, **kwargs)\n        if ret is None:\n            return None\n        if self.many:\n            return utils.pluck(ret, key=self._field_data_key)\n        return ret[self._field_data_key]\n\n    def _deserialize(self, value, attr, data, partial=None, **kwargs):\n        self._test_collection(value)\n"
ISSUES["marshmallow_3082"] = "ISSUE (marshmallow_3082 in marshmallow-code/marshmallow): Pluck mishandles an empty-string data_key, falling back to the field name. With ChildSchema.value = fields.Integer(data_key=''), load/dump round-trips must preserve {'child': 2} <-> {'child': {'value': 2}} for many=False/True."
ALLOW["marshmallow_3082"] = ["src/marshmallow/fields.py"]
TASKS["marshmallow_3082"] = {"repo": "marshmallow-code/marshmallow", "base": "d08471b17880c62b789971ada638707a11d3f8d4", "test_patch": "--- a/tests/test_fields.py\n+++ b/tests/test_fields.py\n@@ -349,6 +349,22 @@ class MySchema(Schema):\n         }\n \n \n+class TestPluckFiekd:\n+    @pytest.mark.parametrize(\"many\", [False, True])\n+    def test_pluck_empty_data_key(self, many):\n+        class ChildSchema(Schema):\n+            value = fields.Integer(data_key=\"\")\n+\n+        class ParentSchema(Schema):\n+            child = fields.Pluck(ChildSchema, \"value\", many=many)\n+\n+        schema = ParentSchema()\n+        serialized = {\"child\": [2, 3] if many else 2}\n+        deserialized = {\"child\": [{\"value\": 2}, {\"value\": 3}] if many else {\"value\": 2}}\n+        assert schema.load(serialized) == deserialized\n+        assert schema.dump(deserialized) == serialized\n+\n+\n class TestListNested:\n     @pytest.mark.parametrize(\"param\", (\"only\", \"exclude\", \"dump_only\", \"load_only\"))\n     def test_list_nested_only_exclude_dump_only_load_only_propagated_to_nested(\n"}
PYTESTS["marshmallow_3082"] = "tests/test_fields.py::TestPluckFiekd::test_pluck_empty_data_key"
SLICES["networkx_8946"] = "    \"\"\"\n    label_list = []\n    for nbr in G.neighbors(node):\n        prefix = \"\" if edge_attr is None else str(G[node][nbr][edge_attr])\n        label_list.append(prefix + node_labels[nbr])\n    return node_labels[node] + \"\".join(sorted(label_list))\n\n\ndef _neighborhood_aggregate_directed(G, node, node_labels, edge_attr=None):\n    \"\"\"\n    Compute new labels for given node in a directed graph by aggregating\n    the labels of each node's neighbors.\n    \"\"\"\n    successor_labels = []\n    for nbr in G.successors(node):\n        prefix = \"s_\" + \"\" if edge_attr is None else str(G[node][nbr][edge_attr])\n        successor_labels.append(prefix + node_labels[nbr])\n\n    predecessor_labels = []\n    for nbr in G.predecessors(node):\n        prefix = \"p_\" + \"\" if edge_attr is None else str(G[nbr][node][edge_attr])\n        predecessor_labels.append(prefix + node_labels[nbr])\n    return (\n        node_labels[node]\n        + \"\".join(sorted(successor_labels))\n        + \"\".join(sorted(predecessor_labels))\n    )\n\n\n@nx.utils.not_implemented_for(\"multigraph\")\n@nx._dispatchable(edge_attrs={\"edge_attr\": None}, node_attrs=\"node_attr\")\ndef weisfeiler_lehman_graph_hash(\n    G, edge_attr=None, node_attr=None, iterations=3, digest_size=16\n):\n    \"\"\"Return Weisfeiler Lehman (WL) graph hash.\n\n    .. Warning:: Hash values for directed graphs and graphs without edge or\n        node attributes have changed in v3.5. In previous versions,\n        directed graphs did not distinguish in- and outgoing edges. Also,\n        graphs without attributes set initial states such that effectively\n        one extra iteration of WL occurred than indicated by `iterations`.\n        For undirected graphs without node or edge labels, the old\n        hashes can be obtained by increasing the iteration count by one.\n        For more details, see `issue #7806\n        <https://github.com/networkx/networkx/issues/7806>`_.\n\n    The function iteratively aggregates and hashes neighborhoods of each node.\n    After each node's neighbors are hashed to obtain updated node labels,\n"
ISSUES["networkx_8946"] = "ISSUE (networkx_8946 in networkx/networkx): directed Weisfeiler-Lehman hashing silently drops direction prefixes when edge_attr is set (operator-precedence bug), so out-stars and in-stars collide. Tests: out_hash != in_hash, per-node hashes differ, relabel invariance holds."
ALLOW["networkx_8946"] = ["networkx/algorithms/graph_hashing.py"]
TASKS["networkx_8946"] = {"repo": "networkx/networkx", "base": "31b74e96903d7f873b30c8ff36d71a4c9252b107", "test_patch": "--- a/networkx/algorithms/tests/test_graph_hashing.py\n+++ b/networkx/algorithms/tests/test_graph_hashing.py\n@@ -870,3 +870,24 @@ def test_initial_node_labels_subgraph_hash():\n             with_initial_label[u][1:], without_initial_label[u], strict=True\n         ):\n             assert a == b\n+\n+\n+@pytest.mark.parametrize(\"node_attr\", [None, \"label\"])\n+@pytest.mark.parametrize(\"digest_size\", [16, 32])\n+def test_labelled_directed_star_direction(node_attr, digest_size):\n+    out_star = nx.DiGraph([(0, 1), (0, 2)])\n+    in_star = nx.DiGraph([(1, 0), (2, 0)])\n+    for g in [out_star, in_star]:\n+        nx.set_node_attributes(g, \"x\", \"label\")\n+        nx.set_edge_attributes(g, \"e\", \"label\")\n+    kw = {\"node_attr\": node_attr, \"edge_attr\": \"label\", \"digest_size\": digest_size}\n+    out_hash = nx.weisfeiler_lehman_graph_hash(out_star, **kw)\n+    in_hash = nx.weisfeiler_lehman_graph_hash(in_star, **kw)\n+    assert out_hash != in_hash\n+    # The shared helper also needs to preserve direction for per-node hashes.\n+    a = nx.weisfeiler_lehman_subgraph_hashes(out_star, **kw)\n+    b = nx.weisfeiler_lehman_subgraph_hashes(in_star, **kw)\n+    assert a[0] != b[0]\n+    renamed = nx.relabel_nodes(out_star, {0: \"c\", 1: \"a\", 2: \"b\"})\n+    renamed_hash = nx.weisfeiler_lehman_graph_hash(renamed, **kw)\n+    assert out_hash == renamed_hash\n"}
PYTESTS["networkx_8946"] = "networkx/algorithms/tests/test_graph_hashing.py::test_labelled_directed_star_direction"
SLICES["black_5710"] = "    def visit_dictsetmaker(self, node: Node) -> Iterator[Line]:\n        if Preview.wrap_long_dict_values_in_parens in self.mode:\n            for i, child in enumerate(node.children):\n                if not child.prev_sibling or child.prev_sibling.type != token.COLON:\n                    continue\n\n                if not is_walrus_assignment(child):\n                    maybe_make_parens_invisible_in_atom(\n                        child,\n                        parent=node,\n                        mode=self.mode,\n                        features=self.features,\n                        remove_brackets_around_comma=False,\n                    )\n\n                key = node.children[i - 2]\n                if max_delimiter_priority(child.children) > 0 or (\n                    # Allow parens around the value if otherwise the key would split\n                    key and max_delimiter_priority(key.children) > 0\n                ):\n                    while (\n                        child\n                        and len(child.children) == 3\n                        and is_lpar_token(child.children[0])\n                        and is_rpar_token(child.children[-1])\n                    ):\n                        child = child.children[1]\n\n                    wrap_in_parentheses(node, child, visible=False, index=i)\n\n        yield from self.visit_default(node)\n\n    def visit_funcdef(self, node: Node) -> Iterator[Line]:\n        \"\"\"Visit function definition.\"\"\"\n        yield from self.line()\n\n        # Remove redundant brackets around return type annotation.\n        is_return_annotation = False\n        for child in node.children:\n            if child.type == token.RARROW:\n                is_return_annotation = True\n            elif is_return_annotation:\n                if child.type == syms.atom and child.children[0].type == token.LPAR:\n                    if maybe_make_parens_invisible_in_atom(\n                        child,\n                        parent=node,\n                        mode=self.mode,\n                        features=self.features,\n                        remove_brackets_around_comma=False,\n                    ):\n                        wrap_in_parentheses(node, child, visible=False)\n                else:\n                    wrap_in_parentheses(node, child, visible=False)\n                is_return_annotation = False\n\n        for child in node.children:\n            yield from self.visit(child)\n\n    def visit_match_case(self, node: Node) -> Iterator[Line]:\n        \"\"\"Visit either a match or case statement.\"\"\"\n        normalize_invisible_parens(\n            node, parens_after=set(), mode=self.mode, features=self.features\n        )\n\n        yield from self.line()\n        for child in node.children:\n            yield from self.visit(child)\n\n    def visit_suite(self, node: Node) -> Iterator[Line]:\n        \"\"\"Visit a suite.\"\"\"\n        if is_stub_suite(node):\n            yield from self.visit(node.children[2])"
ISSUES["black_5710"] = "ISSUE (black_5710 in psf/black): crash on dict values that need parens (tuple, walrus, yield) when the key has an operator. The invisible-paren look-through must not strip visible parens the value requires. Tests: data case preview_long_dict_values via test_simple_format -k."
ALLOW["black_5710"] = ["src/black/linegen.py"]
TASKS["black_5710"] = {"repo": "psf/black", "base": "c0e143e75443afd3be50c3b63ed2ee2fd108f509", "test_patch": "--- a/tests/data/cases/preview_long_dict_values.py\n+++ b/tests/data/cases/preview_long_dict_values.py\n@@ -189,6 +189,15 @@ def __init__(self) -> None:\n         )\n \n \n+# Parentheses the value needs are kept when the key has delimiters\n+ranges = {name + \"_range\": (lo, hi)}\n+result = {key + suffix: (n := compute())}\n+\n+\n+def gen():\n+    sent = {a + b: (yield)}\n+\n+\n # output\n x = {\n     \"xx_xxxxx_xxxxxxxxxx_xxxxxxxxx_xx\": \"xx:xxxxxxxxxxxxxxxxx_xxxxx_xxxxxxx_xxxxxxxxxxx{xx}xxx_xxxxx_xxxxxxxxx_xxxxxxxxxxxx_xxxx\"\n@@ -400,3 +409,12 @@ def __init__(self) -> None:\n                 },\n             )\n         )\n+\n+\n+# Parentheses the value needs are kept when the key has delimiters\n+ranges = {name + \"_range\": (lo, hi)}\n+result = {key + suffix: (n := compute())}\n+\n+\n+def gen():\n+    sent = {a + b: (yield)}\n"}
PYTESTS["black_5710"] = "tests/test_format.py::test_simple_format -k preview_long_dict_values"
SLICES["werkzeug_3215"] = "            raise BuildError(endpoint, values, method, self)\n\n        domain_part, path, websocket = rv\n        host = self.get_host(domain_part)\n\n        if url_scheme is None:\n            url_scheme = self.url_scheme\n\n        # Always build WebSocket routes with the scheme (browsers\n        # require full URLs). If bound to a WebSocket, ensure that HTTP\n        # routes are built with an HTTP scheme.\n        secure = url_scheme in {\"https\", \"wss\"}\n\n        if websocket:\n            force_external = True\n            url_scheme = \"wss\" if secure else \"ws\"\n        elif url_scheme:\n            url_scheme = \"https\" if secure else \"http\"\n\n        # Return a plain path if neither host or subdomain matching is enabled,\n        # or if they are enabled and the current host matches.\n        if (\n            not force_external\n            and (self.map.subdomain_matching or self.map.host_matching)\n            and (\n                (self.map.subdomain_matching and domain_part == self.subdomain)\n                or (self.map.host_matching and host == self.server_name)\n            )\n        ):\n            return f\"{self.script_name.rstrip('/')}/{path.lstrip('/')}\"\n\n        scheme = f\"{url_scheme}:\" if url_scheme else \"\"\n        return f\"{scheme}//{host}{self.script_name[:-1]}/{path.lstrip('/')}\"\n"
ISSUES["werkzeug_3215"] = "ISSUE (werkzeug_3215 in pallets/werkzeug): Map.build boolean logic for external URLs with subdomain/host matching is wrong. server_name must be used over an untrusted host. Tests: test_build_relative ('/' control) + test_build_external (server_name over untrusted.test)."
ALLOW["werkzeug_3215"] = ["src/werkzeug/routing/map.py"]
TASKS["werkzeug_3215"] = {"repo": "pallets/werkzeug", "base": "1b00618e787f40dfb21eba29caf8f8be7c8e1d93", "test_patch": "--- a/tests/test_routing.py\n+++ b/tests/test_routing.py\n@@ -1433,6 +1433,16 @@ def test_match_index(self) -> None:\n     def test_match_ignore_subdomain(self) -> None:\n         assert self._match(base_url=\"static.app.test\") == (\"index\", {})\n \n+    def test_build_relative(self) -> None:\n+        assert self._build(\"index\") == \"/\"\n+\n+    def test_build_external(self) -> None:\n+        \"\"\"server_name is used over host\"\"\"\n+        assert (\n+            self._build(\"index\", base_url=\"untrusted.test\", external=True)\n+            == \"http://app.test/\"\n+        )\n+\n \n def test_server_name_casing():\n     m = r.Map([r.Rule(\"/\", endpoint=\"index\", subdomain=\"foo\")])\n"}
PYTESTS["werkzeug_3215"] = "tests/test_routing.py -k \"test_build_external or test_build_relative\""
SLICES["celery_11109"] = "            # Also supports using task class/instance instead of string name.\n            try:\n                task_name = task.name\n            except AttributeError:\n                task_name = task\n            else:\n                self._type = task\n\n            super().__init__(\n                task=task_name, args=tuple(args or ()),\n                kwargs=kwargs or {},\n                options=dict(options or {}, **ex),\n                subtask_type=subtask_type,\n                immutable=immutable,\n            )\n\n    def __call__(self, *partial_args, **partial_kwargs):\n        \"\"\"Call the task directly (in the current process).\"\"\"\n        args, kwargs, _ = self._merge(partial_args, partial_kwargs, None)\n        return self.type(*args, **kwargs)\n\n    def delay(self, *partial_args, **partial_kwargs):\n"
ISSUES["celery_11109"] = "ISSUE (celery_11109 in celery/celery): Signature.__init__ shares the caller's kwargs dict, so mutating the caller's dict after binding changes the signature. Tests: bind kwargs={'y':1}, mutate to 2, sig() must stay 11."
ALLOW["celery_11109"] = ["celery/canvas.py"]
TASKS["celery_11109"] = {"repo": "celery/celery", "base": "22be744ff2d8812a2e0538141b72ac04d5883dce", "test_patch": "--- a/t/unit/tasks/test_canvas.py\n+++ b/t/unit/tasks/test_canvas.py\n@@ -196,6 +196,13 @@ def test_getitem_property(self):\n         assert SIG.options == {'task_id': 'TASK_ID'}\n         assert SIG.subtask_type == ''\n \n+    def test_init_preserves_kwargs_when_caller_mutates_dict(self):\n+        kwargs = {'y': 1}\n+        sig = self.add.signature(args=(10,), kwargs=kwargs)\n+        kwargs['y'] = 2\n+\n+        assert sig() == 11\n+\n     def test_call(self):\n         x = Signature('foo', (1, 2), {'arg1': 33}, app=self.app)\n         x.type = Mock(name='type')\n"}
PYTESTS["celery_11109"] = "t/unit/tasks/test_canvas.py -k test_init_preserves_kwargs_when_caller_mutates_dict"
# H26-CONTAINERB DATA (grader-only delta vs H25; prompts/slices/allow/turns/prompts unchanged).
# TESTFILES = full files touched by each task's test_patch (H25-data.json testFiles).
# Grading runs these whole files with --junitxml, no -k filter.
TESTFILES = {
    "fastapi_5077": ["tests/forward_reference_type.py", "tests/test_wrapped_method_forward_reference.py"],
    "fastapi_9425": ["tests/test_return_none_stringified_annotations.py"],
    "fastapi_13920": ["tests/test_dependency_pep695.py"],
    "fastapi_14258": ["tests/test_router_circular_import.py"],
    "fastapi_14479": ["tests/test_invalid_sequence_param.py"],
    "fastapi_14786": ["tests/test_security_http_base.py", "tests/test_security_oauth2_authorization_code_bearer.py"],
    "requests_7328": ["tests/test_requests.py"],
    "requests_7427": ["tests/test_utils.py"],
    "requests_7433": ["tests/test_requests.py"],
    "requests_6589": ["tests/test_requests.py"],
    "requests_7205": ["tests/test_utils.py"],
}
# H25-DS11 DATA (M1024; 11 DS-11 tasks from dl-tasks.jsonl; SLICES=enclosing fn of first gold hunk at base; PYTESTS=-k scoped; ISSUES=problem_statement + H24 doctrine).
SLICES["fastapi_5077"] = "        fields_to_extract = get_cached_model_fields(first_field.type_)\n        return fields_to_extract\n    return fields\n\n\ndef get_flat_params(dependant: Dependant) -> List[ModelField]:\n    flat_dependant = get_flat_dependant(dependant, skip_repeats=True)\n    path_params = _get_flat_fields_from_params(flat_dependant.path_params)\n    query_params = _get_flat_fields_from_params(flat_dependant.query_params)\n    header_params = _get_flat_fields_from_params(flat_dependant.header_params)\n    cookie_params = _get_flat_fields_from_params(flat_dependant.cookie_params)\n    return path_params + query_params + header_params + cookie_params\n\n\ndef get_typed_signature(call: Callable[..., Any]) -> inspect.Signature:\n    signature = inspect.signature(call)\n    globalns = getattr(call, \"__globals__\", {})\n    typed_params = [\n        inspect.Parameter(\n            name=param.name,\n            kind=param.kind,\n            default=param.default,\n            annotation=get_typed_annotation(param.annotation, globalns),\n        )\n        for param in signature.parameters.values()\n    ]\n    typed_signature = inspect.Signature(typed_params)\n    return typed_signature\n\n\ndef get_typed_annotation(annotation: Any, globalns: Dict[str, Any]) -> Any:\n    if isinstance(annotation, str):\n        annotation = ForwardRef(annotation)\n        annotation = evaluate_forwardref(annotation, globalns, globalns)\n        if annotation is type(None):\n            return None\n    return annotation\n\n\ndef get_typed_return_annotation(call: Callable[..., Any]) -> Any:\n    signature = inspect.signature(call)\n    annotation = signature.return_annotation\n\n    if annotation is inspect.Signature.empty:\n        return None\n\n    globalns = getattr(call, \"__globals__\", {})\n    return get_typed_annotation(annotation, globalns)\n\n\ndef get_dependant(\n    *,\n    path: str,\n    call: Callable[..., Any],\n    name: Optional[str] = None,\n    own_oauth_scopes: Optional[List[str]] = None,\n    parent_oauth_scopes: Optional[List[str]] = None,\n    use_cache: bool = True,\n    scope: Union[Literal[\"function\", \"request\"], None] = None,\n) -> Dependant:\n    dependant = Dependant(\n        call=call,\n        name=name,\n        path=path,\n        use_cache=use_cache,\n        scope=scope,\n        own_oauth_scopes=own_oauth_scopes,\n        parent_oauth_scopes=parent_oauth_scopes,\n    )\n    current_scopes = (parent_oauth_scopes or []) + (own_oauth_scopes or [])\n    path_param_names = get_path_param_names(path)\n    endpoint_signature = get_typed_signature(call)\n    signature_params = endpoint_signature.parameters\n    if isinstance(call, SecurityBase):\n        security_requirement = SecurityRequirement("
ISSUES["fastapi_5077"] = "ISSUE (fastapi_5077 in fastapi/fastapi): ✨ Add support for wrapped functions (e.g. `@functools.wraps()`) used with forward references\n\nFixes #5065 where the `globalns` computation in `get_typed_signature` misses an edge case handled by `typing.get_type_hints`. This PR makes the logic similar to `get_type_hints`.\n\n## Background\n\n`functools.wraps` updates the annotations and type signature to match the wrapped function. However, it copies the `__annotations__` dict verbatim, including forward references (strings). `get_type_hints` handles this by [dereferencing the `__wrapped__` attribute](https://github.com/python/cpython/blob/576dd901170af30fc50b0a7f07a388b38fd724a9/Lib/typing.py#L2314-L2315) until it gets to the original function, then uses the `__globals__` of _that_ function.\n\n## Testing\n\nI added a test case which reproduced the `NameError` seen in #5065. The test passes after my commit updating the implementation of `get_typed_signature`:\n\n```\ntests/test_wrapped_method_forward_reference.py:24:\n_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _\nfastapi/routing.py:617: in decorator\n    self.add_api_route(\nfastapi/routing.py:556: in add_api_route\n    route = route_class(\nfastapi/routing.py:425: in __init__\n    self.dependant = get_dependant(path=self.path_format, call=self.endpoint)\nfastapi/dependencies/utils.py:279: in get_dependant\n    endpoint_signature = get_typed_signature(call)\nfastapi/dependencies/utils.py:249: in get_typed_signature\n    typed_params = [\nfastapi/dependencies/utils.py:254: in <listcomp>\n    annotation=get_typed_annotation(param, globalns),\nfastapi/dependencies/utils.py:266: in get_typed_annotation\n    annotation = evaluate_forwardref(annotation, globalns, globalns)\npydantic/typing.py:76: in pydantic.typing.evaluate_forwardref\n    ???\n../../.pyenv/versions/3.9.1/lib/python3.9/typing.py:533: in _evaluate\n    eval(self.__forward_code__, globalns, localns),\n_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _\n\n>   ???\nE   NameError: name 'ForwardRef' is not defined\n\n<string>:1: NameError\n============================================================== short test summary info ===============================================================\nFAILED tests/test_wrapped_method_forward_reference.py::test_wrapped_method_type_inference - NameError: name 'ForwardRef' is not defined\n================================================================= 1 failed in 0.59s ==================================================================\n``` OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["fastapi_5077"] = ["fastapi/dependencies/utils.py"]
TASKS["fastapi_5077"] = {"repo": "fastapi/fastapi", "base": "930b27e5fa32ce150ddcea61f0c913435ae71c83", "test_patch": "--- a/tests/forward_reference_type.py\n+++ b/tests/forward_reference_type.py\n@@ -0,0 +1,9 @@\n+from pydantic import BaseModel\n+\n+\n+def forwardref_method(input: \"ForwardRefModel\") -> \"ForwardRefModel\":\n+    return ForwardRefModel(x=input.x + 1)\n+\n+\n+class ForwardRefModel(BaseModel):\n+    x: int = 0\n--- a/tests/test_wrapped_method_forward_reference.py\n+++ b/tests/test_wrapped_method_forward_reference.py\n@@ -0,0 +1,31 @@\n+import functools\n+\n+from fastapi import FastAPI\n+from fastapi.testclient import TestClient\n+\n+from .forward_reference_type import forwardref_method\n+\n+\n+def passthrough(f):\n+    @functools.wraps(f)\n+    def method(*args, **kwargs):\n+        return f(*args, **kwargs)\n+\n+    return method\n+\n+\n+def test_wrapped_method_type_inference():\n+    \"\"\"\n+    Regression test ensuring that when a method imported from another module\n+    is decorated with something that sets the __wrapped__ attribute (functools.wraps),\n+    then the types are still processed correctly, including dereferencing of forward\n+    references.\n+    \"\"\"\n+    app = FastAPI()\n+    client = TestClient(app)\n+    app.post(\"/endpoint\")(passthrough(forwardref_method))\n+    app.post(\"/endpoint2\")(passthrough(passthrough(forwardref_method)))\n+    with client:\n+        response = client.post(\"/endpoint\", json={\"input\": {\"x\": 0}})\n+        response2 = client.post(\"/endpoint2\", json={\"input\": {\"x\": 0}})\n+    assert response.json() == response2.json() == {\"x\": 1}"}
PYTESTS["fastapi_5077"] = "tests/forward_reference_type.py tests/test_wrapped_method_forward_reference.py -k \"test_wrapped_method_type_inference\""
SLICES["fastapi_9425"] = "    ]\n    typed_signature = inspect.Signature(typed_params)\n    return typed_signature\n\n\ndef get_typed_annotation(annotation: Any, globalns: Dict[str, Any]) -> Any:\n    if isinstance(annotation, str):\n        annotation = ForwardRef(annotation)\n        annotation = evaluate_forwardref(annotation, globalns, globalns)\n    return annotation\n\n\ndef get_typed_return_annotation(call: Callable[..., Any]) -> Any:\n    signature = inspect.signature(call)\n    annotation = signature.return_annotation\n\n    if annotation is inspect.Signature.empty:\n        return None\n\n    globalns = getattr(call, \"__globals__\", {})\n    return get_typed_annotation(annotation, globalns)\n\n\ndef get_dependant(\n    *,\n    path: str,\n    call: Callable[..., Any],\n    name: Optional[str] = None,\n    security_scopes: Optional[List[str]] = None,\n    use_cache: bool = True,\n) -> Dependant:\n    path_param_names = get_path_param_names(path)\n    endpoint_signature = get_typed_signature(call)\n    signature_params = endpoint_signature.parameters\n    dependant = Dependant(\n        call=call,\n        name=name,\n        path=path,\n        security_scopes=security_scopes,\n        use_cache=use_cache,\n    )\n    for param_name, param in signature_params.items():\n        is_path_param = param_name in path_param_names\n        param_details = analyze_param(\n            param_name=param_name,\n            annotation=param.annotation,\n            value=param.default,\n            is_path_param=is_path_param,\n        )\n        if param_details.depends is not None:\n            sub_dependant = get_param_sub_dependant(\n                param_name=param_name,\n                depends=param_details.depends,\n                path=path,\n                security_scopes=security_scopes,\n            )\n            dependant.dependencies.append(sub_dependant)\n            continue\n        if add_non_field_param_to_dependency(\n            param_name=param_name,\n            type_annotation=param_details.type_annotation,\n            dependant=dependant,\n        ):\n            assert param_details.field is None, (\n                f\"Cannot specify multiple FastAPI annotations for {param_name!r}\"\n            )\n            continue\n        assert param_details.field is not None\n        if isinstance(param_details.field.field_info, params.Body):\n            dependant.body_params.append(param_details.field)\n        else:\n            add_param_to_fields(field=param_details.field, dependant=dependant)\n    return dependant\n\n"
ISSUES["fastapi_9425"] = "ISSUE (fastapi_9425 in fastapi/fastapi): ✨  Allow `None` as return type for bodiless responses\n\nFixes #9424 \n\nIf the return annotation of the route function is exactly `\"None\"`, return `None` for the typed annotation. This allows the status code `204 No Content` to be used. OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["fastapi_9425"] = ["fastapi/dependencies/utils.py"]
TASKS["fastapi_9425"] = {"repo": "fastapi/fastapi", "base": "0bdc3ca3732e3742e094bea2b320e9774659ac38", "test_patch": "--- a/tests/test_return_none_stringified_annotations.py\n+++ b/tests/test_return_none_stringified_annotations.py\n@@ -0,0 +1,17 @@\n+import http\n+\n+from fastapi import FastAPI\n+from fastapi.testclient import TestClient\n+\n+\n+def test_no_content():\n+    app = FastAPI()\n+\n+    @app.get(\"/no-content\", status_code=http.HTTPStatus.NO_CONTENT)\n+    def return_no_content() -> \"None\":\n+        return\n+\n+    client = TestClient(app)\n+    response = client.get(\"/no-content\")\n+    assert response.status_code == http.HTTPStatus.NO_CONTENT, response.text\n+    assert not response.content"}
PYTESTS["fastapi_9425"] = "tests/test_return_none_stringified_annotations.py -k \"test_no_content\""
SLICES["fastapi_13920"] = "import dataclasses\nimport inspect\nimport sys\nfrom collections.abc import Coroutine, Mapping, Sequence\nfrom contextlib import AsyncExitStack, contextmanager\nfrom copy import copy, deepcopy\nfrom dataclasses import dataclass\nfrom typing import (\n    Annotated,\n    Any,\n    Callable,\n    ForwardRef,\n    Optional,\n    Union,\n    cast,\n)\n\nimport anyio\nfrom fastapi import params\nfrom fastapi._compat import (\n    ModelField,\n    RequiredParam,\n    Undefined,\n    _regenerate_error_with_loc,\n    copy_field_info,\n    create_body_model,\n    evaluate_forwardref,\n    field_annotation_is_scalar,\n    get_cached_model_fields,\n    get_missing_field_error,\n    is_bytes_field,\n    is_bytes_sequence_field,\n    is_scalar_field,\n    is_scalar_sequence_field,\n    is_sequence_field,\n    is_uploadfile_or_nonable_uploadfile_annotation,\n    is_uploadfile_sequence_annotation,\n    lenient_issubclass,\n    sequence_types,\n    serialize_sequence_value,\n    value_is_sequence,\n)\nfrom fastapi.background import BackgroundTasks\nfrom fastapi.concurrency import (\n    asynccontextmanager,\n    contextmanager_in_threadpool,\n)\nfrom fastapi.dependencies.models import Dependant\nfrom fastapi.exceptions import DependencyScopeError\nfrom fastapi.logger import logger\nfrom fastapi.security.oauth2 import SecurityScopes\nfrom fastapi.types import DependencyCacheKey\nfrom fastapi.utils import create_model_field, get_path_param_names\nfrom pydantic import BaseModel\nfrom pydantic.fields import FieldInfo\nfrom starlette.background import BackgroundTasks as StarletteBackgroundTasks\nfrom starlette.concurrency import run_in_threadpool\nfrom starlette.datastructures import (\n    FormData,\n    Headers,\n    ImmutableMultiDict,\n    QueryParams,\n    UploadFile,\n)\nfrom starlette.requests import HTTPConnection, Request\nfrom starlette.responses import Response\nfrom starlette.websockets import WebSocket\nfrom typing_extensions import Literal, get_args, get_origin\n\nmultipart_not_installed_error = (\n    'Form data requires \"python-multipart\" to be installed. \\n'\n    'You can install \"python-multipart\" with: \\n\\n'\n    \"pip install python-multipart\\n\"\n)\nmultipart_incorrect_install_error = ("
ISSUES["fastapi_13920"] = "ISSUE (fastapi_13920 in fastapi/fastapi): ✨ Add support for PEP695 `TypeAliasType`\n\nThis is a continuation of #11140 with the comment by @Viicos fixed by vendoring a copy of `is_typealiastype` from [`typing-inspection`](https://github.com/pydantic/typing-inspection). OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["fastapi_13920"] = ["fastapi/dependencies/utils.py"]
TASKS["fastapi_13920"] = {"repo": "fastapi/fastapi", "base": "0dd42b746e17d33a74ea267a62eace9ccdccf345", "test_patch": "--- a/tests/test_dependency_pep695.py\n+++ b/tests/test_dependency_pep695.py\n@@ -0,0 +1,27 @@\n+from typing import Annotated\n+\n+from fastapi import Depends, FastAPI\n+from fastapi.testclient import TestClient\n+from typing_extensions import TypeAliasType\n+\n+\n+async def some_value() -> int:\n+    return 123\n+\n+\n+DependedValue = TypeAliasType(\n+    \"DependedValue\", Annotated[int, Depends(some_value)], type_params=()\n+)\n+\n+\n+def test_pep695_type_dependencies():\n+    app = FastAPI()\n+\n+    @app.get(\"/\")\n+    async def get_with_dep(value: DependedValue) -> str:  # noqa\n+        return f\"value: {value}\"\n+\n+    client = TestClient(app)\n+    response = client.get(\"/\")\n+    assert response.status_code == 200\n+    assert response.text == '\"value: 123\"'"}
PYTESTS["fastapi_13920"] = "tests/test_dependency_pep695.py -k \"test_pep695_type_dependencies\""
SLICES["fastapi_14258"] = "            self.add_websocket_route(path, func, name=name)\n            return func\n\n        return decorator\n\n    def include_router(\n        self,\n        router: Annotated[\"APIRouter\", Doc(\"The `APIRouter` to include.\")],\n        *,\n        prefix: Annotated[str, Doc(\"An optional path prefix for the router.\")] = \"\",\n        tags: Annotated[\n            Optional[list[Union[str, Enum]]],\n            Doc(\n                \"\"\"\n                A list of tags to be applied to all the *path operations* in this\n                router.\n\n                It will be added to the generated OpenAPI (e.g. visible at `/docs`).\n\n                Read more about it in the\n                [FastAPI docs for Path Operation Configuration](https://fastapi.tiangolo.com/tutorial/path-operation-configuration/).\n                \"\"\"\n            ),\n        ] = None,\n        dependencies: Annotated[\n            Optional[Sequence[params.Depends]],\n            Doc(\n                \"\"\"\n                A list of dependencies (using `Depends()`) to be applied to all the\n                *path operations* in this router.\n\n                Read more about it in the\n                [FastAPI docs for Bigger Applications - Multiple Files](https://fastapi.tiangolo.com/tutorial/bigger-applications/#include-an-apirouter-with-a-custom-prefix-tags-responses-and-dependencies).\n                \"\"\"\n            ),\n        ] = None,\n        default_response_class: Annotated[\n            type[Response],\n            Doc(\n                \"\"\"\n                The default response class to be used.\n\n                Read more in the\n                [FastAPI docs for Custom Response - HTML, Stream, File, others](https://fastapi.tiangolo.com/advanced/custom-response/#default-response-class).\n                \"\"\"\n            ),\n        ] = Default(JSONResponse),\n        responses: Annotated[\n            Optional[dict[Union[int, str], dict[str, Any]]],\n            Doc(\n                \"\"\"\n                Additional responses to be shown in OpenAPI.\n\n                It will be added to the generated OpenAPI (e.g. visible at `/docs`).\n\n                Read more about it in the\n                [FastAPI docs for Additional Responses in OpenAPI](https://fastapi.tiangolo.com/advanced/additional-responses/).\n\n                And in the\n                [FastAPI docs for Bigger Applications](https://fastapi.tiangolo.com/tutorial/bigger-applications/#include-an-apirouter-with-a-custom-prefix-tags-responses-and-dependencies).\n                \"\"\"\n            ),\n        ] = None,\n        callbacks: Annotated[\n            Optional[list[BaseRoute]],\n            Doc(\n                \"\"\"\n                OpenAPI callbacks that should apply to all *path operations* in this\n                router.\n\n                It will be added to the generated OpenAPI (e.g. visible at `/docs`).\n\n                Read more about it in the\n                [FastAPI docs for OpenAPI Callbacks](https://fastapi.tiangolo.com/advanced/openapi-callbacks/).\n                \"\"\""
ISSUES["fastapi_14258"] = "ISSUE (fastapi_14258 in fastapi/fastapi): ✨ Show a clear error on attempt to include router into itself\n\nPreviously discussed in https://github.com/fastapi/fastapi/discussions/11424 with the PR at https://github.com/fastapi/fastapi/pull/11425\n\nSince I made modifications in the fork of the repo, the PR was automatically closed. This PR serves to add the circular reference check again. Discussed again in https://github.com/fastapi/fastapi/discussions/14251 OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["fastapi_14258"] = ["fastapi/routing.py"]
TASKS["fastapi_14258"] = {"repo": "fastapi/fastapi", "base": "e94028ab60d18080810910352bc9129e8046c92d", "test_patch": "--- a/tests/test_router_circular_import.py\n+++ b/tests/test_router_circular_import.py\n@@ -0,0 +1,12 @@\n+import pytest\n+from fastapi import APIRouter\n+\n+\n+def test_router_circular_import():\n+    router = APIRouter()\n+\n+    with pytest.raises(\n+        AssertionError,\n+        match=\"Cannot include the same APIRouter instance into itself. Did you mean to include a different router?\",\n+    ):\n+        router.include_router(router)"}
PYTESTS["fastapi_14258"] = "tests/test_router_circular_import.py -k \"test_router_circular_import\""
SLICES["fastapi_14479"] = "    type_annotation: Any\n    depends: Optional[params.Depends]\n    field: Optional[ModelField]\n\n\ndef analyze_param(\n    *,\n    param_name: str,\n    annotation: Any,\n    value: Any,\n    is_path_param: bool,\n) -> ParamDetails:\n    field_info = None\n    depends = None\n    type_annotation: Any = Any\n    use_annotation: Any = Any\n    if annotation is not inspect.Signature.empty:\n        use_annotation = annotation\n        type_annotation = annotation\n    # Extract Annotated info\n    if get_origin(use_annotation) is Annotated:\n        annotated_args = get_args(annotation)\n        type_annotation = annotated_args[0]\n        fastapi_annotations = [\n            arg\n            for arg in annotated_args[1:]\n            if isinstance(arg, (FieldInfo, may_v1.FieldInfo, params.Depends))\n        ]\n        fastapi_specific_annotations = [\n            arg\n            for arg in fastapi_annotations\n            if isinstance(\n                arg,\n                (\n                    params.Param,\n                    temp_pydantic_v1_params.Param,\n                    params.Body,\n                    temp_pydantic_v1_params.Body,\n                    params.Depends,\n                ),\n            )\n        ]\n        if fastapi_specific_annotations:\n            fastapi_annotation: Union[\n                FieldInfo, may_v1.FieldInfo, params.Depends, None\n            ] = fastapi_specific_annotations[-1]\n        else:\n            fastapi_annotation = None\n        # Set default for Annotated FieldInfo\n        if isinstance(fastapi_annotation, (FieldInfo, may_v1.FieldInfo)):\n            # Copy `field_info` because we mutate `field_info.default` below.\n            field_info = copy_field_info(\n                field_info=fastapi_annotation,  # type: ignore[arg-type]\n                annotation=use_annotation,\n            )\n            assert field_info.default in {\n                Undefined,\n                may_v1.Undefined,\n            } or field_info.default in {RequiredParam, may_v1.RequiredParam}, (\n                f\"`{field_info.__class__.__name__}` default value cannot be set in\"\n                f\" `Annotated` for {param_name!r}. Set the default value with `=` instead.\"\n            )\n            if value is not inspect.Signature.empty:\n                assert not is_path_param, \"Path parameters cannot have default values\"\n                field_info.default = value\n            else:\n                field_info.default = RequiredParam\n        # Get Annotated Depends\n        elif isinstance(fastapi_annotation, params.Depends):\n            depends = fastapi_annotation\n    # Get Depends from default value\n    if isinstance(value, params.Depends):\n        assert depends is None, (\n            \"Cannot specify `Depends` in `Annotated` and default value\"\n            f\" together for {param_name!r}\""
ISSUES["fastapi_14479"] = "ISSUE (fastapi_14479 in fastapi/fastapi): 🚸 Improve error message for invalid query parameter type annotations\n\nWhen I bumped FastAPI from 0.181.1 to 0.181.2, project started crashing on startup with AssertionError. The traceback didn’t provide any helpful context. After debugging, I found that issue was caused by incorrectly typed query parameters after the changes introduced in PR #12942 \n\nThis PR adds a clearer error message to assertion, indicating that query parameter type is incorrect, and updates tests to ensure that new message is present.\n\nBelow is an example of a wrongly typed query parameter that didn’t fail before 0.181.2, but starts failing in 0.181.2 and later:\n```python\nfrom typing import Annotated, Any\nfrom fastapi import FastAPI, Query\nfrom pydantic import BeforeValidator, WithJsonSchema\n\napp = FastAPI()\n\nFilterableStr = Annotated[\n    str | dict,\n    BeforeValidator(lambda x: x),\n    WithJsonSchema({\"type\": \"string\"}, mode=\"serialization\"),\n]\n\n@app.get(\"/hello\")\nasync def get_hello(data: FilterableStr | None = Query(default=None)) -> Any:\n    return data\n```\n\n\nStacktrace before:\n```python\n  File \"/Users/tony/Projects/fastapi_exampl/.venv/lib/python3.13/site-packages/fastapi/routing.py\", line 630, in __init__\n    self.dependant = get_dependant(path=self.path_format, call=self.endpoint)\n                     ~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File \"/Users/tony/Projects/fastapi_exampl/.venv/lib/python3.13/site-packages/fastapi/dependencies/utils.py\", line 293, in get_dependant\n    param_details = analyze_param(\n        param_name=param_name,\n    ...<2 lines>...\n        is_path_param=is_path_param,\n    )\n  File \"/Users/tony/Projects/fastapi_exampl/.venv/lib/python3.13/site-packages/fastapi/dependencies/utils.py\", line 510, in analyze_param\n    is_scalar_field(field)\n    ...<5 lines>...\n    )\nAssertionError\n```\n\nStacktrace after:\n```python\n  File \"/Users/tony/Projects/fastapi_exampl/.venv/lib/python3.13/site-packages/fastapi/dependencies/utils.py\", line 293, in get_dependant\n    param_details = analyze_param(\n        param_name=param_name,\n    ...<2 lines>...\n        is_path_param=is_path_param,\n    )\n  File \"/Users/tony/Projects/fastapi_exampl/.venv/lib/python3.13/site-packages/fastapi/dependencies/utils.py\", line 510, in analyze_param\n    is_scalar_field(field)\n    ...<5 lines>...\n    )\nAssertionError: Query param 'data' must be of one of the supported types\n``` OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["fastapi_14479"] = ["fastapi/dependencies/utils.py"]
TASKS["fastapi_14479"] = {"repo": "fastapi/fastapi", "base": "2b212ddd7604891d42e2ffbafe764c334230bdb7", "test_patch": "--- a/tests/test_invalid_sequence_param.py\n+++ b/tests/test_invalid_sequence_param.py\n@@ -6,7 +6,10 @@\n \n \n def test_invalid_sequence():\n-    with pytest.raises(AssertionError):\n+    with pytest.raises(\n+        AssertionError,\n+        match=\"Query parameter 'q' must be one of the supported types\",\n+    ):\n         app = FastAPI()\n \n         class Item(BaseModel):\n@@ -18,7 +21,10 @@ def read_items(q: list[Item] = Query(default=None)):\n \n \n def test_invalid_tuple():\n-    with pytest.raises(AssertionError):\n+    with pytest.raises(\n+        AssertionError,\n+        match=\"Query parameter 'q' must be one of the supported types\",\n+    ):\n         app = FastAPI()\n \n         class Item(BaseModel):\n@@ -30,7 +36,10 @@ def read_items(q: tuple[Item, Item] = Query(default=None)):\n \n \n def test_invalid_dict():\n-    with pytest.raises(AssertionError):\n+    with pytest.raises(\n+        AssertionError,\n+        match=\"Query parameter 'q' must be one of the supported types\",\n+    ):\n         app = FastAPI()\n \n         class Item(BaseModel):\n@@ -42,7 +51,10 @@ def read_items(q: dict[str, Item] = Query(default=None)):\n \n \n def test_invalid_simple_dict():\n-    with pytest.raises(AssertionError):\n+    with pytest.raises(\n+        AssertionError,\n+        match=\"Query parameter 'q' must be one of the supported types\",\n+    ):\n         app = FastAPI()\n \n         class Item(BaseModel):"}
PYTESTS["fastapi_14479"] = "tests/test_invalid_sequence_param.py -k \"test_invalid_sequence or test_invalid_tuple or test_invalid_dict or test_invalid_simple_dict\""
SLICES["fastapi_14786"] = "from typing import Optional\n\n\ndef get_authorization_scheme_param(\n    authorization_header_value: Optional[str],\n) -> tuple[str, str]:\n    if not authorization_header_value:\n        return \"\", \"\"\n    scheme, _, param = authorization_header_value.partition(\" \")\n    return scheme, param\n"
ISSUES["fastapi_14786"] = "ISSUE (fastapi_14786 in fastapi/fastapi): 🐛 Strip whitespaces from `Authorization` header credentials\n\n## Description\n\nFixes whitespace handling in authorization header parameter extraction to comply with [RFC 6750](https://datatracker.ietf.org/doc/html/rfc6750#section-2.1).\n\n## Problem\n\nThe current implementation preserves leading/trailing whitespace in the extracted credential parameter. While RFC 6750 allows one or more spaces (`1*SP`) between \"Bearer\" and the token, the token definition (`b64token`) doesn't include whitespace characters, meaning spaces should be treated as separators only.\n\nThis causes the extracted credentials to include extraneous whitespace, which can lead to authentication failures.\n\n## Solution\n\nAdded `.strip()` to the parameter extraction to remove leading and trailing whitespace:\n```python\nreturn scheme, param.strip()\n```\n\n## Reproduction\n\n### Before the fix:\n```python\nfrom typing import Annotated\nfrom fastapi import Depends, FastAPI\nfrom fastapi.security import HTTPAuthorizationCredentials, HTTPBearer\n\napp = FastAPI()\nsecurity = HTTPBearer()\n\n@app.get(\"/users/me\")\ndef read_current_user(\n    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)]\n):\n    return {\"scheme\": credentials.scheme, \"credentials\": credentials.credentials}\n```\n\n**Test case 1: Single space (correct)**\n```bash\ncurl -X 'GET' \\\n  'http://127.0.0.1:8000/users/me' \\\n  -H 'Authorization: Bearer xxx'\n```\nResponse: `{\"scheme\":\"Bearer\",\"credentials\":\"xxx\"}` ✓\n\n**Test case 2: Multiple spaces**\n```bash\ncurl -X 'GET' \\\n  'http://127.0.0.1:8000/users/me' \\\n  -H 'Authorization: Bearer   xxx'\n```\nResponse: `{\"scheme\":\"Bearer\",\"credentials\":\"  xxx\"}` ✗\n\n**Test case 3: Trailing whitespace**\n```bash\ncurl -X 'GET' \\\n  'http://127.0.0.1:8000/users/me' \\\n  -H 'Authorization: Bearer xxx '\n```\nResponse: `{\"scheme\":\"Bearer\",\"credentials\":\"xxx \"}` ✗\n\n### After the fix:\n\nAll three test cases now return: `{\"scheme\":\"Bearer\",\"credentials\":\"xxx\"}` ✓\n\n## Changes\n\n- Modified `get_authorization_scheme_param()` in `fastapi/security/utils.py` to strip whitespace from the parameter\n- Added test cases to verify the fix handles multiple spaces and trailing whitespace correctly\n\n## Checklist\n\n- [x] Tests added to cover the bug fix\n- [x] Existing tests pass OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["fastapi_14786"] = ["fastapi/security/utils.py"]
TASKS["fastapi_14786"] = {"repo": "fastapi/fastapi", "base": "eacbce24c9d299c6a28110d9fc8ac50f53cddb08", "test_patch": "--- a/tests/test_security_http_base.py\n+++ b/tests/test_security_http_base.py\n@@ -21,6 +21,12 @@ def test_security_http_base():\n     assert response.json() == {\"scheme\": \"Other\", \"credentials\": \"foobar\"}\n \n \n+def test_security_http_base_with_whitespaces():\n+    response = client.get(\"/users/me\", headers={\"Authorization\": \"Other  foobar \"})\n+    assert response.status_code == 200, response.text\n+    assert response.json() == {\"scheme\": \"Other\", \"credentials\": \"foobar\"}\n+\n+\n def test_security_http_base_no_credentials():\n     response = client.get(\"/users/me\")\n     assert response.status_code == 401, response.text\n--- a/tests/test_security_oauth2_authorization_code_bearer.py\n+++ b/tests/test_security_oauth2_authorization_code_bearer.py\n@@ -37,6 +37,12 @@ def test_token():\n     assert response.json() == {\"token\": \"testtoken\"}\n \n \n+def test_token_with_whitespaces():\n+    response = client.get(\"/items\", headers={\"Authorization\": \"Bearer  testtoken \"})\n+    assert response.status_code == 200, response.text\n+    assert response.json() == {\"token\": \"testtoken\"}\n+\n+\n def test_openapi_schema():\n     response = client.get(\"/openapi.json\")\n     assert response.status_code == 200, response.text"}
PYTESTS["fastapi_14786"] = "tests/test_security_http_base.py tests/test_security_oauth2_authorization_code_bearer.py -k \"test_security_http_base_with_whitespaces or test_token_with_whitespaces\""
SLICES["requests_7328"] = "            return False\n\n        # Standard case: root URI must match\n        return changed_port or changed_scheme\n\n    def resolve_redirects(\n        self,\n        resp,\n        req,\n        stream=False,\n        timeout=None,\n        verify=True,\n        cert=None,\n        proxies=None,\n        yield_requests=False,\n        **adapter_kwargs,\n    ):\n        \"\"\"Receives a Response. Returns a generator of Responses or Requests.\"\"\"\n\n        hist = []  # keep track of history\n\n        url = self.get_redirect_target(resp)\n        previous_fragment = urlparse(req.url).fragment\n        while url:\n            prepared_request = req.copy()\n\n            # Update history and keep track of redirects.\n            # resp.history must ignore the original request in this loop\n            hist.append(resp)\n            resp.history = hist[1:]\n\n            try:\n                resp.content  # Consume socket so it can be released\n            except (ChunkedEncodingError, ContentDecodingError, RuntimeError):\n                resp.raw.read(decode_content=False)\n\n            if len(resp.history) >= self.max_redirects:\n                raise TooManyRedirects(\n                    f\"Exceeded {self.max_redirects} redirects.\", response=resp\n                )\n\n            # Release the connection back into the pool.\n            resp.close()\n\n            # Handle redirection without scheme (see: RFC 1808 Section 4)\n            if url.startswith(\"//\"):\n                parsed_rurl = urlparse(resp.url)\n                url = \":\".join([to_native_string(parsed_rurl.scheme), url])\n\n            # Normalize url case and attach previous fragment if needed (RFC 7231 7.1.2)\n            parsed = urlparse(url)\n            if parsed.fragment == \"\" and previous_fragment:\n                parsed = parsed._replace(fragment=previous_fragment)\n            elif parsed.fragment:\n                previous_fragment = parsed.fragment\n            url = parsed.geturl()\n\n            # Facilitate relative 'location' headers, as allowed by RFC 7231.\n            # (e.g. '/path/to/resource' instead of 'http://domain.tld/path/to/resource')\n            # Compliant with RFC3986, we percent encode the url.\n            if not parsed.netloc:\n                url = urljoin(resp.url, requote_uri(url))\n            else:\n                url = requote_uri(url)\n\n            prepared_request.url = to_native_string(url)\n\n            self.rebuild_method(prepared_request, resp)\n\n            # https://github.com/psf/requests/issues/1084\n            if resp.status_code not in (\n                codes.temporary_redirect,\n                codes.permanent_redirect,\n            ):\n                # https://github.com/psf/requests/issues/3490"
ISSUES["requests_7328"] = "ISSUE (requests_7328 in psf/requests): Prevent Response self-reference in redirect history\n\nThis PR should address #6295, avoiding the unnecessary addition of the current response in its own redirect history. Ideally, we should remove intermediate `.history` assignment entirely, as `Session.send()` overwrites it on the final response anyway. The intermediary behavior introduces a number of issues both in intuitiveness and a reference explosion delaying the objects being properly cleaned up after use.\n\nThat's unfortunately a breaking change we'll have to wait on, but this should fix the immediate issue for now. OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["requests_7328"] = ["src/requests/sessions.py"]
TASKS["requests_7328"] = {"repo": "psf/requests", "base": "cbce031327be4f1b4b5fd041ff4dcaa8efa2ce53", "test_patch": "--- a/tests/test_requests.py\n+++ b/tests/test_requests.py\n@@ -217,6 +217,14 @@ def test_HTTP_302_ALLOW_REDIRECT_GET(self, httpbin):\n         assert r.history[0].status_code == 302\n         assert r.history[0].is_redirect\n \n+    def test_redirect_history_no_self_reference(self, httpbin):\n+        r = requests.get(httpbin(\"redirect\", \"3\"))\n+        assert r.status_code == 200\n+        assert len(r.history) == 3\n+        for i, resp in enumerate(r.history):\n+            assert resp not in resp.history\n+            assert resp.history == r.history[:i]\n+\n     def test_HTTP_307_ALLOW_REDIRECT_POST(self, httpbin):\n         r = requests.post(\n             httpbin(\"redirect-to\"),"}
PYTESTS["requests_7328"] = "tests/test_requests.py -k \"test_HTTP_302_ALLOW_REDIRECT_GET\""
SLICES["requests_7427"] = "    :rtype: bool\n    \"\"\"\n\n    # Prioritize lowercase environment variables over uppercase\n    # to keep a consistent behaviour with other http projects (curl, wget).\n    def get_proxy(key: str) -> str | None:\n        return os.environ.get(key) or os.environ.get(key.upper())\n\n    # First check whether no_proxy is defined. If it is, check that the URL\n    # we're getting isn't in the no_proxy list.\n    no_proxy_arg = no_proxy\n    if no_proxy is None:\n        no_proxy = get_proxy(\"no_proxy\")\n    parsed = urlparse(url)\n    hostname = parsed.hostname\n\n    if hostname is None:\n        # URLs don't always have hostnames, e.g. file:/// urls.\n        return True\n\n    if no_proxy:\n        # We need to check whether we match here. We need to see if we match\n        # the end of the hostname, both with and without the port.\n        no_proxy_hosts = (host for host in no_proxy.replace(\" \", \"\").split(\",\") if host)\n\n        if is_ipv4_address(hostname):\n            for proxy_ip in no_proxy_hosts:\n                if is_valid_cidr(proxy_ip):\n                    if address_in_network(hostname, proxy_ip):\n                        return True\n                elif hostname == proxy_ip:\n                    # If no_proxy ip was defined in plain IP notation instead of cidr notation &\n                    # matches the IP of the index\n                    return True\n        else:\n            host_with_port = hostname\n            if parsed.port:\n                host_with_port += f\":{parsed.port}\"\n\n            for host in no_proxy_hosts:\n                if hostname.endswith(host) or host_with_port.endswith(host):\n                    # The URL does match something in no_proxy, so we don't want\n                    # to apply the proxies on this URL.\n                    return True\n\n    with set_environ(\"no_proxy\", no_proxy_arg):\n        try:\n            bypass = proxy_bypass(hostname)\n        except (TypeError, socket.gaierror):\n            bypass = False\n\n    if bypass:\n        return True\n\n    return False\n\n\ndef get_environ_proxies(url: str, no_proxy: str | None = None) -> dict[str, str]:\n    \"\"\"\n    Return a dict of environment proxies.\n\n    :rtype: dict\n    \"\"\"\n    if should_bypass_proxies(url, no_proxy=no_proxy):\n        return {}\n    else:\n        return getproxies()\n\n\ndef select_proxy(url: str, proxies: dict[str, str] | None) -> str | None:\n    \"\"\"Select a proxy for the url, if applicable.\n\n    :param url: The url being for the request\n    :param proxies: A dictionary of schemes or schemes and hosts to proxy URLs\n    \"\"\""
ISSUES["requests_7427"] = "ISSUE (requests_7427 in psf/requests): Port bpo-39057 to Requests\n\nThis PR ports a [fix](https://bugs.python.org/issue39057) from CPython to constrain no_proxy behavior to domain boundaries. This was originally undefined behavior when Requests implemented `no_proxy` support but has since had bug fixes released in both CPython and Curl. We'll follow suit to conform with ecosystem expectations and resolve long standing issue #4795. OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["requests_7427"] = ["src/requests/utils.py"]
TASKS["requests_7427"] = {"repo": "psf/requests", "base": "b684dcb9bbf3aa557d1238e72062c4a29737dd1c", "test_patch": "--- a/tests/test_utils.py\n+++ b/tests/test_utils.py\n@@ -844,6 +844,29 @@ def test_should_bypass_proxies_no_proxy(url, expected, monkeypatch):\n     assert should_bypass_proxies(url, no_proxy=no_proxy) == expected\n \n \n+@pytest.mark.parametrize(\n+    \"url, expected\",\n+    (\n+        (\"http://localhost/\", True),\n+        (\"http://anotherdomain.com:8888/\", True),\n+        (\"http://newdomain.com:1234/\", True),\n+        (\"http://www.newdomain.com:1234/\", True),\n+        (\"http://foo.d.o.t/\", True),\n+        (\"http://d.o.t/\", True),\n+        (\"http://prelocalhost/\", False),\n+        (\"http://newdomain.com/\", False),\n+        (\"http://newdomain.com:1235/\", False),\n+    ),\n+)\n+def test_should_bypass_proxies_no_proxy_domain_boundary(url, expected):\n+    \"\"\"Ensure no_proxy matching respects domain boundaries and does not\n+    greedily match domains that merely endswith the no_proxy entry.\n+    See CPython bpo-39057.\n+    \"\"\"\n+    no_proxy = \"localhost, anotherdomain.com, newdomain.com:1234, .d.o.t\"\n+    assert should_bypass_proxies(url, no_proxy=no_proxy) == expected\n+\n+\n @pytest.mark.skipif(os.name != \"nt\", reason=\"Test only on Windows\")\n @pytest.mark.parametrize(\n     \"url, expected, override\","}
PYTESTS["requests_7427"] = "tests/test_utils.py -k \"test_should_bypass_proxies_no_proxy_domain_boundary\""
SLICES["requests_7433"] = "                # Raise exception on invalid header value.\n                check_header_validity(header)\n                name, value = header\n                self.headers[to_native_string(name)] = value\n\n    def prepare_body(\n        self, data: _t.DataType, files: _t.FilesType, json: _t.JsonType = None\n    ) -> None:\n        \"\"\"Prepares the given HTTP body data.\"\"\"\n\n        # Check if file, fo, generator, iterator.\n        # If not, run through normal process.\n\n        # Nottin' on you.\n        body = None\n        content_type = None\n\n        if not data and json is not None:\n            # urllib3 requires a bytes-like body. Python 2's json.dumps\n            # provides this natively, but Python 3 gives a Unicode string.\n            content_type = \"application/json\"\n\n            try:\n                body = complexjson.dumps(json, allow_nan=False)\n            except ValueError as ve:\n                raise InvalidJSONError(ve, request=self)\n\n            if not isinstance(body, bytes):\n                body = body.encode(\"utf-8\")\n\n        if isinstance(data, Iterable) and not isinstance(\n            data, (str, bytes, list, tuple, Mapping)\n        ):\n            try:\n                length = super_len(data)\n            except (TypeError, AttributeError, UnsupportedOperation):\n                length = None\n\n            body = data\n\n            if getattr(body, \"tell\", None) is not None:\n                # Record the current file position before reading.\n                # This will allow us to rewind a file in the event\n                # of a redirect.\n                try:\n                    self._body_position = body.tell()  # type: ignore[union-attr]  # guarded by getattr check\n                except OSError:\n                    # This differentiates from None, allowing us to catch\n                    # a failed `tell()` later when trying to rewind the body\n                    self._body_position = object()\n\n            if files:\n                raise NotImplementedError(\n                    \"Streamed bodies and files are mutually exclusive.\"\n                )\n\n            if length:\n                self.headers[\"Content-Length\"] = builtin_str(length)\n            else:\n                self.headers[\"Transfer-Encoding\"] = \"chunked\"\n        else:\n            # After is_stream filtering, remaining data is raw (not streamed)\n            raw_data = cast(\"_t.RawDataType | None\", data)\n\n            # Multi-part file uploads.\n            if files:\n                (body, content_type) = self._encode_files(files, raw_data)\n            else:\n                if raw_data:\n                    body = self._encode_params(raw_data)\n                    if isinstance(data, basestring) or isinstance(data, _SupportsRead):\n                        content_type = None\n                    else:\n                        content_type = \"application/x-www-form-urlencoded\"\n"
ISSUES["requests_7433"] = "ISSUE (requests_7433 in psf/requests): Fix `prepare_body` stream detection for `__getattr__`-based file wrappers\n\nResolves #7432 .\n\nAdd `hasattr(data, \"__iter__\")` as a fallback stream detector:\n```python\nif (\n    isinstance(data, Iterable) or hasattr(data, \"__iter__\")\n) and not isinstance(data, (str, bytes, list, tuple, Mapping)):\n```\nThis catches file-like objects that proxy their interface through `__getattr__`, restoring the 2.33.1 behavior without reverting the isinstance(Iterable) modernization for standard iterables. OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["requests_7433"] = ["src/requests/models.py"]
TASKS["requests_7433"] = {"repo": "psf/requests", "base": "0b401c76b6e80a4eecf3c690085b2553f6e261ca", "test_patch": "--- a/tests/test_requests.py\n+++ b/tests/test_requests.py\n@@ -2073,6 +2073,21 @@ def __iter__(self):\n \n         assert \"Unable to rewind request body\" in str(e)\n \n+    def test_getattr_proxy_stream_follows_redirect(self, httpbin):\n+        \"\"\"Ensure stream wrappers that don't implement __iter__ directly are still detected.\"\"\"\n+\n+        class AttrProxy:\n+            def __init__(self):\n+                self._file = io.BytesIO(b\"data\")\n+\n+            def __getattr__(self, name):\n+                return getattr(self._file, name)\n+\n+        r = requests.post(\n+            httpbin(\"redirect-to?url=/post&status_code=307\"), data=AttrProxy()\n+        )\n+        assert r.json()[\"data\"] == \"data\"\n+\n     def _patch_adapter_gzipped_redirect(self, session, url):\n         adapter = session.get_adapter(url=url)\n         org_build_response = adapter.build_response"}
PYTESTS["requests_7433"] = "tests/test_requests.py -k \"test_getattr_proxy_stream_follows_redirect\""
SLICES["requests_6589"] = "        d = d.items()\n\n    return d\n\n\ndef super_len(o):\n    total_length = None\n    current_position = 0\n\n    if hasattr(o, \"__len__\"):\n        total_length = len(o)\n\n    elif hasattr(o, \"len\"):\n        total_length = o.len\n\n    elif hasattr(o, \"fileno\"):\n        try:\n            fileno = o.fileno()\n        except (io.UnsupportedOperation, AttributeError):\n            # AttributeError is a surprising exception, seeing as how we've just checked\n            # that `hasattr(o, 'fileno')`.  It happens for objects obtained via\n            # `Tarfile.extractfile()`, per issue 5229.\n            pass\n        else:\n            total_length = os.fstat(fileno).st_size\n\n            # Having used fstat to determine the file length, we need to\n            # confirm that this file was opened up in binary mode.\n            if \"b\" not in o.mode:\n                warnings.warn(\n                    (\n                        \"Requests has determined the content-length for this \"\n                        \"request using the binary size of the file: however, the \"\n                        \"file has been opened in text mode (i.e. without the 'b' \"\n                        \"flag in the mode). This may lead to an incorrect \"\n                        \"content-length. In Requests 3.0, support will be removed \"\n                        \"for files in text mode.\"\n                    ),\n                    FileModeWarning,\n                )\n\n    if hasattr(o, \"tell\"):\n        try:\n            current_position = o.tell()\n        except OSError:\n            # This can happen in some weird situations, such as when the file\n            # is actually a special file descriptor like stdin. In this\n            # instance, we don't know what the length is, so set it to zero and\n            # let requests chunk it instead.\n            if total_length is not None:\n                current_position = total_length\n        else:\n            if hasattr(o, \"seek\") and total_length is None:\n                # StringIO and BytesIO have seek but no usable fileno\n                try:\n                    # seek to end of file\n                    o.seek(0, 2)\n                    total_length = o.tell()\n\n                    # seek back to current position to support\n                    # partially read file-like objects\n                    o.seek(current_position or 0)\n                except OSError:\n                    total_length = 0\n\n    if total_length is None:\n        total_length = 0\n\n    return max(0, total_length - current_position)\n\n\ndef get_netrc_auth(url, raise_errors=False):\n    \"\"\"Returns the Requests tuple auth for a given url from netrc.\"\"\"\n\n    netrc_file = os.environ.get(\"NETRC\")"
ISSUES["requests_6589"] = "ISSUE (requests_6589 in psf/requests): Enhance `super_len` to count encoded bytes for str\n\nThis is a possible fix for issue #6586.\n\nI am not at all confident that this is an appropriate change for Requests. All of the unit tests pass locally for me (specifically `make ci`). OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["requests_6589"] = ["src/requests/utils.py"]
TASKS["requests_6589"] = {"repo": "psf/requests", "base": "7a13c041dbef42f9f3feb14110f02626f6892e9a", "test_patch": "--- a/tests/test_requests.py\n+++ b/tests/test_requests.py\n@@ -1808,6 +1808,23 @@ def test_autoset_header_values_are_native(self, httpbin):\n \n         assert p.headers[\"Content-Length\"] == length\n \n+    def test_content_length_for_bytes_data(self, httpbin):\n+        data = \"This is a string containing multi-byte UTF-8 ☃️\"\n+        encoded_data = data.encode(\"utf-8\")\n+        length = str(len(encoded_data))\n+        req = requests.Request(\"POST\", httpbin(\"post\"), data=encoded_data)\n+        p = req.prepare()\n+\n+        assert p.headers[\"Content-Length\"] == length\n+\n+    def test_content_length_for_string_data_counts_bytes(self, httpbin):\n+        data = \"This is a string containing multi-byte UTF-8 ☃️\"\n+        length = str(len(data.encode(\"utf-8\")))\n+        req = requests.Request(\"POST\", httpbin(\"post\"), data=data)\n+        p = req.prepare()\n+\n+        assert p.headers[\"Content-Length\"] == length\n+\n     def test_nonhttp_schemes_dont_check_URLs(self):\n         test_urls = (\n             \"data:image/gif;base64,R0lGODlhAQABAHAAACH5BAUAAAAALAAAAAABAAEAAAICRAEAOw==\","}
PYTESTS["requests_6589"] = "tests/test_requests.py -k \"test_autoset_header_values_are_native\""
SLICES["requests_7205"] = "        total_length = 0\n\n    return max(0, total_length - current_position)\n\n\ndef get_netrc_auth(url, raise_errors=False):\n    \"\"\"Returns the Requests tuple auth for a given url from netrc.\"\"\"\n\n    netrc_file = os.environ.get(\"NETRC\")\n    if netrc_file is not None:\n        netrc_locations = (netrc_file,)\n    else:\n        netrc_locations = (f\"~/{f}\" for f in NETRC_FILES)\n\n    try:\n        from netrc import NetrcParseError, netrc\n\n        netrc_path = None\n\n        for f in netrc_locations:\n            loc = os.path.expanduser(f)\n            if os.path.exists(loc):\n                netrc_path = loc\n                break\n\n        # Abort early if there isn't one.\n        if netrc_path is None:\n            return\n\n        ri = urlparse(url)\n        host = ri.hostname\n\n        try:\n            _netrc = netrc(netrc_path).authenticators(host)\n            if _netrc:\n                # Return with login / password\n                login_i = 0 if _netrc[0] else 1\n                return (_netrc[login_i], _netrc[2])\n        except (NetrcParseError, OSError):\n            # If there was a parsing error or a permissions issue reading the file,\n            # we'll just skip netrc auth unless explicitly asked to raise errors.\n            if raise_errors:\n                raise\n\n    # App Engine hackiness.\n    except (ImportError, AttributeError):\n        pass\n\n\ndef guess_filename(obj):\n    \"\"\"Tries to guess the filename of the given object.\"\"\"\n    name = getattr(obj, \"name\", None)\n    if name and isinstance(name, basestring) and name[0] != \"<\" and name[-1] != \">\":\n        return os.path.basename(name)\n\n\ndef extract_zipped_paths(path):\n    \"\"\"Replace nonexistent paths that look like they refer to a member of a zip\n    archive with the location of an extracted copy of the target, or else\n    just return the provided path unchanged.\n    \"\"\"\n    if os.path.exists(path):\n        # this is already a valid path, no need to do anything further\n        return path\n\n    # find the first valid part of the provided path and treat that as a zip archive\n    # assume the rest of the path is the name of a member in the archive\n    archive, member = os.path.split(path)\n    while archive and not os.path.exists(archive):\n        archive, prefix = os.path.split(archive)\n        if not prefix:\n            # If we don't check for an empty prefix after the split (in other words, archive remains unchanged after the split),\n            # we _can_ end up in an infinite loop on a rare corner case affecting a small number of users\n            break\n        member = \"/\".join([prefix, member])"
ISSUES["requests_7205"] = "ISSUE (requests_7205 in psf/requests): Fix empty netrc entry usage\n\nPrior to Python 3.11, a netrc entry without a username, account, or password entry was treated as malformed and raised a `NetrcParseError` disabling usage. For 3.11+, it now returns an empty tuple `('', '' ,'')` instead. That results in Requests sending an empty entry (`:`) for the value to encode in an Authorization header.\n\nThis PR brings Requests back to its intended behavior of ignoring these profiles. Anyone who may have some use case for this, we did not to intend to support this behavior. If you need it going forward, you can pass `auth=('', '')` with your request. OPERATING ORDER (Kaggle stage2-max port): verify before submitting - reproduce the failure with the named test, re-run it after the edit, and submit only on green, never on zero collected tests. Ship the smallest source-only diff: one hypothesis, one minimal edit, no test files, no repro files, no reformat."
ALLOW["requests_7205"] = ["src/requests/utils.py"]
TASKS["requests_7205"] = {"repo": "psf/requests", "base": "1b40fdd004bfc8ba5301bcf8a6908264e9b6b877", "test_patch": "--- a/tests/test_utils.py\n+++ b/tests/test_utils.py\n@@ -170,6 +170,16 @@ def test_not_vulnerable_to_bad_url_parsing(self, tmp_path, monkeypatch):\n         auth = get_netrc_auth(\"http://example.com:@evil.com/&apos;\")\n         assert auth is None\n \n+    def test_empty_default_credentials_ignored(self, tmp_path, monkeypatch):\n+        \"\"\"Empty default credentials should not be returned.\"\"\"\n+        netrc_path = tmp_path / \".netrc\"\n+        monkeypatch.setenv(\"NETRC\", str(netrc_path))\n+        with open(netrc_path, \"w\") as f:\n+            f.write(\"machine example.com login user password pass\\ndefault\\n\")\n+\n+        auth = get_netrc_auth(\"http://httpbin.org/\")\n+        assert auth is None\n+\n \n class TestToKeyValList:\n     @pytest.mark.parametrize("}
PYTESTS["requests_7205"] = "tests/test_utils.py -k \"test_not_vulnerable_to_bad_url_parsing\""
# APEX6 CANDIDATE LOCK (fail-loud): every slotted task-id must exist in ALL data maps
# (ISSUES/SLICES/ALLOW for prompts, TASKS for scoring). Slots above are TBD until mining
# locks candidates (F2P greens + Goldilocks 3x). Firing before the lock is banned: it
# would score a VOID, not a bench. (PYTESTS entries ship with each candidate's data.)
_APEX_NEED = [m for _ms in COMPOSITE_GROUPS.values() for m in _ms]
_APEX_MISSING = [m for m in _APEX_NEED if m not in ISSUES or m not in SLICES or m not in ALLOW or m not in TASKS]
if _APEX_MISSING:
    import sys as _apex_sys
    print("APEX6-LOCK-FAIL missing candidate data for: " + str(_APEX_MISSING) + " -- mine 8 commits, F2P-green them, fill AX_S1..AX_S6 (+V1/V2 sealed). Refusing to run.", flush=True)
    _apex_sys.exit(2)
BT = chr(96) + chr(96) + chr(96)
COMPOSITE_HEADER = CONTRACT
COMPOSITE_MID = "\nSINGLE-SLOT (exactly one task; there is no HALF B):\n- Emit at least one FILE block for the task in ONE reply.\n- Allowed files are listed below; a FILE path outside the list voids the reply.\n- Minimal fix; SEARCH text must be copied from the LOCALIZED CODE slice byte-for-byte exactly."
COMPOSITE_MID_MULTI = "\nMULTI-SLOT (this slot has NMEMBERS tasks, labelled HALF A/B/C/D below; every listed task needs at least one FILE block in ONE reply):\n- Emit at least one FILE block PER TASK in one reply.\n- Allowed files are listed per task below; a FILE path outside the lists voids the reply.\n- Minimal fix per task; SEARCH text must be copied from that task's LOCALIZED CODE slice byte-for-byte exactly."
COMPOSITE_TAIL = "Repeat the CONTRACT shape per hunk; at least one FILE block. SEARCH must occur in the target file byte-for-byte exactly once."
# COMPOSITE_TAIL removed M724 (replaced by CONTRACT-verbatim header + precise TAIL above)
def build_h6_prompt(members):
    parts = [COMPOSITE_HEADER, COMPOSITE_MID if len(members) == 1 else COMPOSITE_MID_MULTI.replace("NMEMBERS", str(len(members)))]
    for idx, m in enumerate(members):
        tag = chr(65 + idx)
        parts.append(chr(10) + "Allowed HALF " + tag + " files: " + str(ALLOW[m]))
    for idx, m in enumerate(members):
        tag = chr(65 + idx)
        parts.append(chr(10) + "HALF " + tag + " (" + m + "):" + chr(10) + ISSUES[m] + chr(10) + chr(10) + "LOCALIZED CODE " + tag + " (verbatim from the base commit; SEARCH blocks must be copied from here byte-for-byte):" + chr(10) + SLICES[m])
    parts.append(chr(10) + COMPOSITE_TAIL)
    return "".join(parts)
def build_composite_prompt(a, b=None):
    members = [a] if b is None else [a, b]
    return build_h6_prompt(members)
COMPOSITE_PROMPTS = {}
for _cid, _members in COMPOSITE_GROUPS.items():
    if len(_members) == 1:
        COMPOSITE_PROMPTS[_cid] = build_h6_prompt(_members)
    else:
        COMPOSITE_PROMPTS[_cid] = build_h6_prompt(_members)
# no injunction (stock prompts; width-ladder reads >=3 collapse)
def serialize_blocks(blocks):
    out = []
    for (p, s, r) in blocks:
        out.append("FILE: " + p + chr(10) + "<<<< SEARCH" + chr(10) + s + chr(10) + "======" + chr(10) + r + chr(10) + ">>>>>>")
    return chr(10).join(out) + chr(10)
async def ask_c(s, cid, prompt, ok):
    os.makedirs("/tmp/duck6_out", exist_ok=True)
    full = "Emit FILE:/SEARCH/REPLACE triples in one reply (every listed task needs at least one FILE block)." + chr(10) + chr(10) + prompt
    last = ""
    for attempt in range(3):
        q = full if attempt == 0 else "INVALID prior output (unparseable, wrong FILE, or a task missing). Resubmit COMPLETE BLOCKS for every listed task, correct FILEs, SEARCH verbatim." + chr(10) + chr(10) + full
        reply = await s.send(q, rewrite=REWRITE_LOW_TERSE)
        last = reply
        try:
            open("/tmp/duck6_out/" + cid + ".att" + str(attempt + 1) + ".txt", "w").write(reply)
        except Exception:
            pass
        b = reply.strip()
        if b.startswith(BT):
            ls = b.split(chr(10))
            b = chr(10).join(ls[1:-1] if ls[-1].strip().startswith(BT) else ls[1:])
        bl = _parse_blocks(b)
        halves = set()
        if bl and all(p in ok for (p, _s, _r) in bl):
            for (p, _s, _r) in bl:
                for h in COMPOSITE_GROUPS[cid]:
                    if p in ALLOW.get(h, []):
                        halves.add(h)
            if len(halves) == len(COMPOSITE_GROUPS[cid]):
                return reply.replace(BT, "")
        print("RETRY-C " + cid + " attempt=" + str(attempt + 1) + " len=" + str(len(reply)), flush=True)
    return last
def harness_c(cid, reply):
    halves = COMPOSITE_GROUPS[cid]
    ok = []
    for _h in halves:
        ok = ok + ALLOW.get(_h, [])
    body = reply.strip()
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
    print("PARITY-MANIFEST model=tinfoil/gemma4-31b turn-timeout=240 attempts=3+T2 parser=in-file:_parse_blocks(CONTRACT-M723-lineage) geometry=single-issue", flush=True)
    s = DuckAISession(model="tinfoil/gemma4-31b", timeout=240.0)
    results = {}
    replies = {}
    if True:
        for cid in COMPOSITE_GROUPS:
            halves = COMPOSITE_GROUPS[cid]
            ok = []
            for _h in halves:
                ok = ok + ALLOW.get(_h, [])
            print("=== COMPOSITE " + cid + " ===", flush=True)
            try:
                reply = await ask_c(s, cid, COMPOSITE_PROMPTS[cid], ok)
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
    for cid in replies:
        res = harness_c(cid, replies[cid])
        results[cid] = res
        print("SCORED-COLLECTED " + cid + " " + res, flush=True)
    try:
        t2cids = []
        for cid, res in results.items():
            if res.startswith("search-miss") or res.startswith("empty") or res.startswith("wrong-file"):
                t2cids.append(cid)
            elif "testrc=1" in res:
                t2cids.append(cid)
        for cid in t2cids:
            tail = FAIL_TAILS.get(cid, "")[-1500:]
            fb = ("HARNESS FEEDBACK for " + cid + ":" + chr(10) + tail + chr(10) + "Resubmit COMPLETE BLOCKS FOR EVERY LISTED HALF (each task needs at least one FILE block)." + chr(10) + chr(10) + COMPOSITE_PROMPTS[cid])
            try:
                reply2 = await s.send(fb, rewrite=REWRITE_LOW_TERSE)
            except Exception as e:
                print("TURN2-FAIL " + cid + " " + str(e)[:200], flush=True)
                continue
            print("REPLY2-OK " + cid + " len=" + str(len(reply2)), flush=True)
            try:
                open("/tmp/duck6_out/" + cid + ".reply2.txt", "w").write(reply2)
            except Exception:
                pass
            res2 = harness_c(cid, reply2)
            results[cid] = res2 + " [turn2]"
            print("SCORED-COLLECTED-T2 " + cid + " " + results[cid], flush=True)
    finally:
        await s.close()
    print("STAGEA-RESULTS " + str(results), flush=True)
asyncio.run(main_c())
