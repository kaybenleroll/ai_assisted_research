#!/usr/bin/env python3
"""Construct and query a synthetic, source-backed graph in file-backed DuckDB.

End kinds distinguish bounded, explicitly unbounded and unknown temporal scope.
Sources describe evidence, not truth. Negative and positive claims can coexist.
Queries use valid time, not the date when evidence became available.
SOURCE_RECORDS_PATH selects source-records JSON for the main graph. It supports
a valid end-date edit in the existing version-1 register sentence, retaining
all other records and identity data. Record order is immaterial; it is not a general importer.
Fixture-dependent expected answers are skipped when constructed claims drift.
The separate repair and correction trace always uses the checked-in sources.
Use a fresh EXAMPLE_OUT directory for each run.
"""

from copy import deepcopy
from datetime import date
import json
import os
import re
from pathlib import Path
from tempfile import TemporaryDirectory
from construction import SOURCE_RECORDS, build_claims, compare_with_fixture, construct, named_sources

FIXTURE = Path(__file__).resolve().parents[1] / "fixture.json"
CLASSIFICATION = """CASE WHEN day < valid_from THEN 'outside'
    WHEN end_kind = 'bounded' THEN CASE WHEN day < valid_to THEN 'applicable' ELSE 'outside' END
    WHEN end_kind = 'unbounded' THEN 'applicable'
    WHEN end_kind = 'unknown' THEN CASE WHEN day <= supported_through THEN 'applicable' ELSE 'indeterminate' END
    ELSE 'invalid' END"""


def iso_date(value):
    if not isinstance(value, str):
        raise ValueError("expected ISO date string")
    try:
        parsed = date.fromisoformat(value)
    except ValueError as error:
        raise ValueError("expected ISO date string") from error
    if parsed.isoformat() != value:
        raise ValueError("expected ISO date string")
    return parsed


def validate(data):
    """Reject broken references, malformed intervals and inconsistent mentions."""
    indexes = {}
    for table in ("sources", "entities", "mentions", "claims", "resolution_decisions"):
        rows = data[table]
        ids = [row["id"] for row in rows]
        if len(ids) != len(set(ids)):
            raise ValueError(f"duplicate {table} id")
        indexes[table] = {row["id"]: row for row in rows}
    for source in data["sources"]:
        iso_date(source["published"])
    for mention in data["mentions"]:
        if (mention["source"] not in indexes["sources"] or
                (mention["entity"] is not None and mention["entity"] not in indexes["entities"])):
            raise ValueError("mention has an unknown source or entity")
    for decision in data["resolution_decisions"]:
        if decision["mention"] not in indexes["mentions"]:
            raise ValueError("resolution decision has an unknown mention")
        if decision["decision"] not in {"accept", "reject", "abstain"}:
            raise ValueError("invalid resolution decision")
        candidates = decision["candidates"]
        if not candidates or any(candidate not in indexes["entities"] for candidate in candidates):
            raise ValueError("resolution decision has an unknown candidate")
        if decision["decision"] == "abstain" and decision["candidate"] is not None:
            raise ValueError("abstention cannot select a candidate")
        if decision["decision"] == "accept" and decision["candidate"] not in candidates:
            raise ValueError("accepted candidate is not in candidate set")
    for claim in data["claims"]:
        if claim["subject"] not in indexes["entities"] or claim["object"] not in indexes["entities"]:
            raise ValueError("claim has an unknown entity")
        if claim["source"] not in indexes["sources"]:
            raise ValueError("claim has an unknown source")
        if type(claim["polarity"]) is not bool or not claim["predicate"]:
            raise ValueError("invalid claim polarity or predicate")
        if not {"valid_from", "valid_to", "end_kind", "supported_through"} <= claim.keys():
            raise ValueError("missing temporal field")
        start = iso_date(claim["valid_from"])
        end = iso_date(claim["valid_to"]) if claim["valid_to"] is not None else None
        horizon = iso_date(claim["supported_through"]) if claim["supported_through"] is not None else None
        kind = claim["end_kind"]
        if kind == "bounded":
            valid = end is not None and end > start and horizon is None
        elif kind == "unbounded":
            valid = end is None and horizon is None
        elif kind == "unknown":
            valid = end is None and horizon is not None and horizon >= start
        else:
            valid = False
        if not valid:
            raise ValueError("invalid temporal interval fields")
        if claim["mention"] is not None:
            mention = indexes["mentions"].get(claim["mention"])
            if (mention is None or mention["source"] != claim["source"] or
                    mention["entity"] not in {claim["subject"], claim["object"]}):
                raise ValueError("claim mention must identify a participant in its source")
    # Analytical projection is the set of positive claims, not resolved truth.
    projection = {(c["subject"], c["object"], c["predicate"]) for c in data["claims"] if c["polarity"]}
    relations = data["relations"]
    keys = [(r["source"], r["target"], r["type"]) for r in relations]
    if len(keys) != len(set(keys)) or set(keys) != projection or any(r["weight"] <= 0 for r in relations):
        raise ValueError("relations must be a unique positive-claim projection with positive weights")


def expect_invalid(data, change, message):
    broken = deepcopy(data)
    change(broken)
    try:
        validate(broken)
    except ValueError as error:
        assert message in str(error), str(error)
    else:
        raise AssertionError(f"validation accepted {message}")


def load_graph(source_records_path, source_texts):
    """Overlay extracted claims on the curated ledger by claim ID."""
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    validate(data)
    for source in data["sources"]:
        assert source_texts[source["id"]]["locator"] == source["locator"]
    for mention in data["mentions"]:
        assert mention["text"] in source_texts[mention["source"]]["text"]
    candidates, refusals, decisions, test_rejection = construct(source_records_path)
    mentions = {row["id"]: row for row in data["mentions"]}
    for row in data["resolution_decisions"]:
        generated = decisions[row["mention"]]
        assert all(row[key] == generated[key] for key in ("decision", "candidate", "reason"))
        generated_candidates = generated.get("candidates", [generated.get("candidate")])
        assert set(row["candidates"]) == set(generated_candidates)
        assert mentions[row["mention"]]["entity"] == row["candidate"]
    constructed = build_claims(candidates)
    fixture_differences = compare_with_fixture(constructed, data["claims"])
    # These rows are constructed from retained text; the other ledger rows are curated.
    data["claims"] = [constructed.get(claim["id"], claim) for claim in data["claims"]]
    curated_ids = sorted(c["id"] for c in data["claims"] if c["id"] not in constructed)
    validate(data)
    return data, constructed, fixture_differences, curated_ids, candidates, refusals, decisions, test_rejection


def claim_by_id(data, claim_id):
    return next(row for row in data["claims"] if row["id"] == claim_id)


def verify_validation(data):
    # Each broken copy targets the same named claim or identity decision.
    expect_invalid(data, lambda d: claim_by_id(d, "c1").update(object="missing"), "unknown entity")
    expect_invalid(data, lambda d: claim_by_id(d, "c1").update(valid_to="1843-01-01"), "interval")
    for change in (
        {"valid_to": None}, {"supported_through": "2024-01-01"},
        {"end_kind": "unbounded"}, {"end_kind": "unknown"},
        {"end_kind": "unbounded", "valid_to": None, "supported_through": "2024-01-01"},
        {"end_kind": "unknown", "valid_to": None},
        {"end_kind": "unknown", "valid_to": None, "supported_through": "2023-12-31"},
        {"end_kind": "unknown", "supported_through": "2024-01-01"},
        {"end_kind": "invalid"}, {"end_kind": None},
    ):
        expect_invalid(data, lambda d, fields=change: claim_by_id(d, "c1").update(fields), "interval")
    for field in ("valid_from", "valid_to", "end_kind", "supported_through"):
        expect_invalid(data, lambda d, key=field: claim_by_id(d, "c1").pop(key), "missing temporal")
    for field in ("valid_from", "valid_to", "supported_through"):
        expect_invalid(data, lambda d, key=field: claim_by_id(d, "c1").update({key: "20240101"}), "ISO date")
    expect_invalid(data, lambda d: claim_by_id(d, "c1").update(mention="m-policy-v2-meeting"), "claim mention")
    expect_invalid(data, lambda d: d["entities"].append(next(row for row in d["entities"] if row["id"] == "project:atlas")), "duplicate")
    expect_invalid(data, lambda d: next(row for row in d["resolution_decisions"] if row["id"] == "r2").update(candidate="person:alex-kim-1"), "abstention")
    resolution = {decision["mention"]: decision for decision in data["resolution_decisions"]}
    assert resolution["m-alex"]["decision"] == "abstain"
    assert resolution["m-alex"]["candidate"] is None


def populate_database(path, graph, extracted_claims):
    import duckdb
    db = duckdb.connect(str(path))
    db.execute("""CREATE TABLE claims (id VARCHAR, subject VARCHAR, predicate VARCHAR,
        object VARCHAR, source VARCHAR, mention VARCHAR, valid_from DATE,
        valid_to DATE, end_kind VARCHAR, supported_through DATE, polarity BOOLEAN)""")
    db.execute("CREATE TABLE extraction_evidence (claim_id VARCHAR, locator VARCHAR, span_start INTEGER, span_end INTEGER, span_text VARCHAR, method VARCHAR)")
    db.executemany("INSERT INTO extraction_evidence VALUES (?, ?, ?, ?, ?, ?)",
        [(claim_id, e["locator"], e["start"], e["end"], e["text"], e["method"])
         for claim_id, claim in extracted_claims.items() for e in [claim["evidence"]]])
    db.execute("CREATE TABLE sources (id VARCHAR, title VARCHAR, published DATE, locator VARCHAR)")
    db.execute("CREATE TABLE mentions (id VARCHAR, source VARCHAR, text VARCHAR, entity VARCHAR)")
    db.executemany("INSERT INTO claims VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [tuple(c[k] for k in ("id", "subject", "predicate", "object", "source", "mention", "valid_from", "valid_to", "end_kind", "supported_through", "polarity")) for c in graph["claims"]])
    db.executemany("INSERT INTO sources VALUES (?, ?, ?, ?)", [(s["id"], s["title"], s["published"], s["locator"]) for s in graph["sources"]])
    db.executemany("INSERT INTO mentions VALUES (?, ?, ?, ?)", [(m["id"], m["source"], m["text"], m["entity"]) for m in graph["mentions"]])
    db.close()


def query(db, sql, parameters=()):
    """Name each SQL result field once at the database boundary."""
    result = db.execute(sql, parameters)
    fields = [column[0] for column in result.description]
    if len(fields) != len(set(fields)):
        raise ValueError("duplicate result field")
    return [dict(zip(fields, row, strict=True)) for row in result.fetchall()]


def evidence_on(db, day, subject="policy:travel-v1", predicate="applies_to", obj="project:atlas", source=None):
    rows = query(db, f"""WITH requested AS (SELECT CAST(? AS DATE) AS day)
        SELECT c.id, c.polarity, {CLASSIFICATION} AS temporal_status,
          c.valid_from, c.valid_to, c.end_kind, c.supported_through, c.source, s.locator, c.mention
        FROM claims c JOIN sources s ON c.source = s.id CROSS JOIN requested
        WHERE c.subject = ? AND c.predicate = ? AND c.object = ? AND (? IS NULL OR c.source = ?)
        ORDER BY c.id""", [day, subject, predicate, obj, source, source])
    if any(row["temporal_status"] == "invalid" for row in rows):
        raise ValueError("invalid temporal classification")
    return rows


def answer_rows(rows):
    polarities = {row["polarity"] for row in rows if row["temporal_status"] == "applicable"}
    if len(polarities) > 1:
        return "abstain: conflicting evidence"
    if any(row["temporal_status"] == "indeterminate" for row in rows):
        return "abstain: indeterminate temporal scope"
    if not polarities:
        return "abstain: no evidence"
    return "supported" if True in polarities else "refuted"


def path_status(db, day, register_id="s-register"):
    """Classify the fixed c1/c3 path for the selected register and D1 directory."""
    # Both required hops must apply on the same day. Outside takes precedence
    # over indeterminate, which in turn takes precedence over applicable.
    register = evidence_on(db, day, source=register_id)
    directory = evidence_on(db, day, "project:atlas", "belongs_to", "org:northbridge", source="s-directory")
    hops = {row["id"]: row["temporal_status"] for row in register + directory}
    if not {"c1", "c3"} <= hops.keys():
        raise ValueError("the path requires c1 from the selected register and c3 from D1")
    required = {hops["c1"], hops["c3"]}
    if "outside" in required:
        return "outside"
    if "indeterminate" in required:
        return "indeterminate"
    return "applicable"


def query_graph(db):
    # These topology queries have no date filter. The first retains both polarities.
    direct = query(db, """SELECT id, object, polarity FROM claims
        WHERE subject = ? AND predicate = ? ORDER BY id""", ["policy:travel-v1", "applies_to"])
    two_hop = query(db, """SELECT a.id AS first_claim, b.id AS second_claim, b.object AS destination
        FROM claims a JOIN claims b ON a.object = b.subject
        WHERE a.subject = ? AND a.predicate = ? AND b.predicate = ? AND a.polarity AND b.polarity
        ORDER BY a.id, b.id""", ["policy:travel-v1", "applies_to", "belongs_to"])
    provenance = query(db, """SELECT c.id, s.title, s.locator, m.text AS mention_text,
        e.span_start, e.span_end, e.span_text, e.method FROM claims c
        JOIN sources s ON c.source = s.id LEFT JOIN mentions m ON c.mention = m.id
        LEFT JOIN extraction_evidence e ON c.id = e.claim_id
        WHERE c.subject = ? AND c.predicate = ? AND c.object = ? ORDER BY c.id""",
        ["policy:travel-v1", "applies_to", "project:atlas"])
    return direct, two_hop, provenance


def verify_storage(db, data, constructed, source_texts, direct, two_hop, provenance):
    persisted = query(db, """SELECT id, valid_from, valid_to, end_kind, supported_through
        FROM claims ORDER BY id""")
    expected = {claim["id"]: claim for claim in data["claims"]}
    assert {row["id"] for row in persisted} == expected.keys()
    for row in persisted:
        claim = expected[row["id"]]
        assert row["end_kind"] == claim["end_kind"]
        for field in ("valid_from", "valid_to", "supported_through"):
            value = claim[field]
            assert row[field] == (iso_date(value) if value is not None else None)

    assert direct == [
        {"id": "c1", "object": "project:atlas", "polarity": True},
        {"id": "c5", "object": "project:atlas", "polarity": False},
    ]
    assert two_hop == [{"first_claim": "c1", "second_claim": "c3", "destination": "org:northbridge"}]
    assert {row["id"] for row in provenance} == {"c1", "c5"}
    for row in provenance:
        claim = constructed[row["id"]]
        evidence = claim["evidence"]
        assert row["locator"] == evidence["locator"] and row["method"] == evidence["method"]
        assert row["span_start"] == evidence["start"] and row["span_end"] == evidence["end"]
        text = source_texts[claim["source"]]["text"]
        assert text[row["span_start"]:row["span_end"]] == row["span_text"] == evidence["text"]


def verify_temporal_queries(db):
    def evidence(polarity, temporal_status):
        return {"polarity": polarity, "temporal_status": temporal_status}

    positive = evidence(True, "applicable")
    negative = evidence(False, "applicable")
    unknown = evidence(True, "indeterminate")
    assert answer_rows([negative]) == "refuted"
    assert answer_rows([positive, unknown]) == "abstain: indeterminate temporal scope"
    assert answer_rows([positive, negative, unknown]) == "abstain: conflicting evidence"

    cases = {
        "2023-12-31": ({"c1": "outside", "c5": "outside"}, "abstain: no evidence"),
        "2024-03-01": ({"c1": "applicable", "c5": "outside"}, "supported"),
        "2024-03-15": ({"c1": "applicable", "c5": "applicable"}, "abstain: conflicting evidence"),
        "2024-03-16": ({"c1": "applicable", "c5": "indeterminate"}, "abstain: indeterminate temporal scope"),
        "2024-04-01": ({"c1": "outside", "c5": "indeterminate"}, "abstain: indeterminate temporal scope"),
        "2024-04-15": ({"c1": "outside", "c5": "indeterminate"}, "abstain: indeterminate temporal scope"),
        "2099-01-01": ({"c1": "outside", "c5": "indeterminate"}, "abstain: indeterminate temporal scope"),
    }
    for day, (statuses, result) in cases.items():
        rows = evidence_on(db, day)
        assert {row["id"] for row in rows} == {"c1", "c5"}
        assert {row["id"]: row["temporal_status"] for row in rows} == statuses
        assert answer_rows(rows) == result
    assert path_status(db, "2024-01-01") == "applicable"
    assert path_status(db, "2024-03-01") == "indeterminate"
    assert path_status(db, "2024-04-01") == "outside"
    for day, expected in (("2024-03-15", "applicable"), ("2024-03-16", "indeterminate")):
        minutes = evidence_on(db, day, source="s-minutes")
        assert {row["id"]: row["temporal_status"] for row in minutes} == {"c5": expected}


def verify_continuation(db, data, candidates):
    continuation, = (row for row in candidates if row["source"] == "synthetic-continuation")
    assert continuation["end_kind"] == "unbounded"
    synthetic = deepcopy(data)
    claim = claim_by_id(synthetic, "c1")
    for field in ("valid_from", "valid_to", "end_kind", "supported_through"):
        claim[field] = continuation[field]
    validate(synthetic)
    # Exercise the classifier on the separate assertion without editing the database.
    result, = query(db, f"""WITH assertion AS (SELECT CAST(? AS DATE) AS day, CAST(? AS DATE) AS valid_from,
        CAST(? AS DATE) AS valid_to, ? AS end_kind, CAST(? AS DATE) AS supported_through)
        SELECT {CLASSIFICATION} AS temporal_status FROM assertion""",
        ["2099-01-01", claim["valid_from"], claim["valid_to"], claim["end_kind"], claim["supported_through"]])
    assert result["temporal_status"] == "applicable"


def verify_published_tables(records, claims, prose):
    # These are the fixed columns of the two published Markdown tables.
    # Bind the results by source ID and claim ID, independent of row order.
    assert records["version"] == "northbridge-synthetic-1"
    sources = named_sources(records)
    retained = {}
    worked = {}
    for line in prose.splitlines():
        if not line.startswith("| "):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) == 3:
            source_id = re.search(r"`(?P<source>s-[\w-]+)`", cells[0])
            if source_id:
                locator = cells[1].strip("`")
                match = re.match(r'"(?P<excerpt>[^"]+)"', cells[2])
                assert match and source_id["source"] not in retained
                retained[source_id["source"]] = {"locator": locator, "text": match["excerpt"]}
        if len(cells) == 4 and cells[0].startswith(("R1, ", "M1, ")):
            claim_id = cells[3].strip("`")
            match = re.search(r'"(?P<span>[^"]+)"', cells[0])
            assert match and claim_id not in worked
            worked[claim_id] = match["span"]

    assert set(retained) == {"s-register", "s-directory", "s-minutes"}
    for source_id, excerpt in retained.items():
        record = sources[source_id]
        assert excerpt["locator"] == record["locator"]
        assert excerpt["text"] == record["text"]
    assert set(worked) == {"c1", "c4", "c5"}
    for claim_id, expected_span in worked.items():
        claim = claims[claim_id]
        evidence = claim["evidence"]
        excerpt = retained[claim["source"]]
        assert excerpt["locator"] == evidence["locator"]
        assert excerpt["text"][evidence["start"]:evidence["end"]] == expected_span == evidence["text"]
    print("Published retained excerpts and c1/c4/c5 spans replay against", records["version"])


def graph_for(fixture, claims, missing=()):
    graph = deepcopy(fixture)
    graph["claims"] = [claims.get(c["id"], c) for c in graph["claims"] if c["id"] not in missing]
    validate(graph)
    return graph


def query_release(directory, name, graph, claims, day):
    import duckdb

    path = directory / (name + ".duckdb")
    populate_database(path, graph, claims)
    with duckdb.connect(str(path), read_only=True) as db:
        rows = evidence_on(db, day)
        return rows, answer_rows(rows)


def verify_release(result, expected, answer):
    rows, actual = result
    observed = {row["id"]: (row["polarity"], row["temporal_status"]) for row in rows}
    assert observed == expected
    assert actual == answer


def correct_register(directory, original, fixture):
    # The hypothetical R2 snapshot changes just the exclusive end of c1.
    changed = deepcopy(original)
    register = named_sources(changed)["s-register"]
    old_sentence = "Travel Policy v1 applies to Atlas from 2024-01-01 until 2024-04-01."
    new_sentence = "Travel Policy v1 applies to Atlas from 2024-01-01 until 2024-03-01."
    assert register["text"].count(old_sentence) == 1
    register["text"] = register["text"].replace(old_sentence, new_sentence, 1)
    changed["version"] = "northbridge-synthetic-r2"
    register.update(source="s-register-r2", locator="R2:P1-P2")
    path = directory / "corrected-source.json"
    path.write_text(json.dumps(changed), encoding="utf-8")
    candidates, _, decisions, _ = construct(path)
    claims = build_claims(candidates)

    corrected = deepcopy(fixture)
    for source in corrected["sources"]:
        if source["id"] == "s-register":
            source.update(id=register["source"], locator=register["locator"])
    for mention in corrected["mentions"]:
        if mention["source"] == "s-register":
            mention["source"] = register["source"]

    # Carry forward curated claims only after checking both source sentences.
    original_register = named_sources(original)["s-register"]
    carried_sentences = {
        "c2": "Owner Morgan Lee has directory ID NB-104.",
        "c6": "Travel Policy v2 applies to Atlas on 2024-04-01.",
    }
    for claim_id, sentence in carried_sentences.items():
        assert register["text"].count(sentence) == original_register["text"].count(sentence) == 1
        start = register["text"].index(sentence)
        claim = deepcopy(claim_by_id(fixture, claim_id))
        claim["source"] = register["source"]
        claim["evidence"] = {"locator": register["locator"], "start": start,
                             "end": start + len(sentence), "text": sentence,
                             "method": "reviewed-carry-forward"}
        claims[claim_id] = claim
    return changed, corrected, claims, decisions


def verify_correction(directory, original, changed, fixture, repaired, claims, decisions, prose):
    import duckdb

    register = named_sources(changed)["s-register-r2"]
    original_register = named_sources(original)["s-register"]
    assert original["version"] == "northbridge-synthetic-1"
    assert original_register["locator"] == "R1:P1-P2"
    assert claims["c1"]["source"] == "s-register-r2" and claims["c1"]["valid_to"] == "2024-03-01"
    assert f'"{claims["c1"]["evidence"]["text"]}"' in prose
    assert all(claims[key] == repaired[key] for key in ("c4", "c5"))
    assert decisions["m-morgan"]["candidate"] == "person:morgan-lee"
    assert any(row["id"] == "person:morgan-lee" and row["directory_id"] == "NB-104"
               for row in changed["directory"])
    for claim_id in ("c2", "c6"):
        original_claim = claim_by_id(fixture, claim_id)
        assert all(claims[claim_id][key] == value for key, value in original_claim.items() if key != "source")

    r1 = repaired["c1"]["evidence"]
    assert r1["locator"] == original_register["locator"]
    assert original_register["text"][r1["start"]:r1["end"]] == r1["text"]
    with duckdb.connect(str(directory / "corrected.duckdb"), read_only=True) as db:
        # The correction changes the first hop, not the directory evidence.
        register_id = register["source"]
        assert path_status(db, "2024-01-01", register_id) == "applicable"
        assert path_status(db, "2024-03-01", register_id) == "outside"
        revised = query(db, """SELECT c.id, c.source, s.locator AS source_locator,
            e.locator AS evidence_locator, e.span_start, e.span_end, e.span_text
            FROM claims c JOIN sources s ON c.source = s.id
            JOIN extraction_evidence e ON c.id = e.claim_id WHERE c.id IN ('c1','c2','c6')
            ORDER BY c.id""")
    assert {row["id"] for row in revised} == {"c1", "c2", "c6"}
    for row in revised:
        assert row["source"] == "s-register-r2"
        assert row["source_locator"] == row["evidence_locator"] == "R2:P1-P2"
        evidence = claims[row["id"]]["evidence"]
        assert row["span_start"] == evidence["start"] and row["span_end"] == evidence["end"]
        assert register["text"][row["span_start"]:row["span_end"]] == row["span_text"] == evidence["text"]


def replay():
    # The repair lab always uses the checked-in records, even after a main-graph edit.
    records = json.loads(SOURCE_RECORDS.read_text(encoding="utf-8"))
    fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
    prose = (FIXTURE.parents[1] / "primer_knowledge_graph.md").read_text(encoding="utf-8")
    candidates, _, _, _ = construct(SOURCE_RECORDS)
    original = build_claims(candidates)
    verify_published_tables(records, original, prose)
    span = original["c5"]["evidence"]
    minutes = named_sources(records)["s-minutes"]
    assert minutes["text"][span["start"]:span["end"]] == span["text"]
    assert original["c5"]["polarity"] is False
    day = "2024-03-15"
    print(f"Repair trace question: does travel v1 apply to Atlas on {day}?")

    with TemporaryDirectory(prefix="knowledge-graph-repair-") as temp:
        directory = Path(temp)
        # Pass A drops the negative candidate before admission.
        incomplete = {key: claim for key, claim in original.items() if claim["polarity"]}
        failed = query_release(directory, "incomplete", graph_for(fixture, incomplete, {"c5"}), incomplete, day)
        print("Failure: positive-only extraction; evidence and answer:", *failed)
        print("Diagnosis: retrieved minutes contain a missing negative assertion:", span["locator"], repr(span["text"]))

        # Pass B re-extracts from the same sources and builds a fresh database.
        repaired_candidates, _, _, _ = construct(SOURCE_RECORDS)
        repaired = build_claims(repaired_candidates)
        restored = query_release(directory, "repaired", graph_for(fixture, repaired), repaired, day)
        print("Repair: retain negative candidates; fresh rebuild and rerun:", *restored)

        # Pass C changes the register, then replays the original independently.
        changed, corrected, claims, decisions = correct_register(directory, records, fixture)
        revised = query_release(directory, "corrected", graph_for(corrected, claims), claims, day)
        control = query_release(directory, "original-replay", graph_for(fixture, original), original, day)
        print("Separate hypothetical source correction: c1 end 2024-04-01 -> 2024-03-01")
        print("Fresh correction rebuild and same question:", *revised)

        assert set(original) - set(incomplete) == {"c5"}
        assert repaired == original and control == restored
        verify_release(failed, {"c1": (True, "applicable")}, "supported")
        verify_release(restored, {"c1": (True, "applicable"), "c5": (False, "applicable")},
                       "abstain: conflicting evidence")
        verify_release(revised, {"c1": (True, "outside"), "c5": (False, "applicable")}, "refuted")
        verify_correction(directory, records, changed, fixture, repaired, claims, decisions, prose)
        print("R2 provenance replay: c1, c2 and c6 cite R2:P1-P2; original R1 remains replayable")


def main():
    import duckdb

    source_records_path = Path(os.environ.get("SOURCE_RECORDS_PATH", SOURCE_RECORDS))
    print("Main graph source records:", source_records_path)
    source_texts = named_sources(json.loads(source_records_path.read_text(encoding="utf-8")))
    (data, constructed, differences, curated_ids, candidates,
     refusals, decisions, rejection) = load_graph(source_records_path, source_texts)
    print("Constructed claims:", sorted(constructed), "curated claims:", curated_ids)
    print("Fixture comparison (diagnostic):", differences or "matched")
    print("Extraction refusals:", refusals)
    print("Fixture resolution decisions (generated and checked):", decisions)
    print("Test-only rejection (not a fixture decision):", rejection)

    output_dir = Path(os.environ.get("EXAMPLE_OUT", Path.cwd()))
    output_dir.mkdir(parents=True, exist_ok=True)
    db_path = output_dir / "knowledge_graph.duckdb"
    populate_database(db_path, data, constructed)
    with duckdb.connect(str(db_path), read_only=True) as db:
        direct, two_hop, provenance = query_graph(db)
        print("Undated direct topology:", direct)
        print("Undated two-hop topology:", two_hop)
        print("Provenance:", provenance)
        # Keep the one-day change in the minutes visible beside the policy result.
        for day in ("2024-03-15", "2024-03-16", "2024-04-15"):
            rows = evidence_on(db, day)
            print(day, "evidence:", rows)
            print(day, "answer:", answer_rows(rows))
        for day in ("2024-01-01", "2024-03-01", "2024-04-01"):
            print(day, "path status:", path_status(db, day))

        verify_validation(data)
        verify_storage(db, data, constructed, source_texts, direct, two_hop, provenance)
        verify_continuation(db, data, candidates)
        if differences:
            print("Current-fixture temporal assertions skipped; query the rebuilt source-derived graph explicitly.")
        else:
            verify_temporal_queries(db)

    replay()
    print("Validation and query assertions passed.")


if __name__ == "__main__":
    main()
