---
seo_title: "Using PyExtrusion with JSON and the Command Line"
description: "Validate a case file, run an extrusion study or production plan, and select results using PyExtrusion's command-line workflows."
---

# JSON and command line use

PyExtrusion can be used without writing a full Python application.

Use the [canonical JSON examples](../api-reference/json.md) for 0.20.0. `trim_total_per_billet_m` is total rejection per incoming billet. Legacy files retain their old meaning and require [explicit Python migration](trim-topology.md#legacy-api-and-json-migration), not just renaming a key. Canonical trim plus any non-null legacy trim (including zero) is rejected.

## Command line identity

```bash
pyextrusion --version
pyextrusion info
```

## Validate an input file

```bash
pyextrusion validate press.json
pyextrusion validate planning_case.json --kind planning
pyextrusion validate production_sequence.json --kind sequence
```

Invalid values return controlled PX error codes.

## Calculate a process or study from the CLI

```bash
pyextrusion calculate case.json --press press.json
```

JSON output:

```bash
pyextrusion calculate case.json --press press.json --format json --pretty
```

Inspect actual-order events separately from commercial cuts:

```bash
pyextrusion calculate case.json --press press.json --fields geometry.cuts production.final_saw_events production.internal_billet_transitions production.puller_saw_events production.billet_saw_events --format json --pretty
```

These selectors belong to `calculate`. In planning JSON, order counters are in `calculation.production`, when a concrete calculation exists.

## Planning from the CLI

```bash
pyextrusion plan planning_case.json --press press.json --bars 300
pyextrusion plan planning_case.json --press press.json --kg 2500
pyextrusion plan planning_case.json --press press.json --metres 1800
pyextrusion plan planning_case.json --press press.json --billets 20
pyextrusion plan planning_case.json --press press.json --hours 2
```

## Production sequence from the CLI

```bash
pyextrusion sequence production_sequence.json
pyextrusion sequence production_sequence.json --format json --pretty
```

## Compare presses from the CLI

Process:

```bash
pyextrusion compare-process planning_case.json press_a.json press_b.json press_c.json
```

Planning:

```bash
pyextrusion compare-planning planning_case.json press_a.json press_b.json --bars 300
```

Sequence:

```bash
pyextrusion compare-sequence production_sequence.json press_a.json press_b.json press_c.json
```

## JSON input is strict

PyExtrusion intentionally rejects ambiguous or unsafe input forms.

Examples that are rejected:

```json
{"exits": 2.5}
```

```json
{"exits": true}
```

```json
{"cut_length_mm": "7000"}
```

```json
{"cut_length_mm": 7}
```

The last example is rejected because `7` means 7 mm; PyExtrusion does not guess that the user intended 7 m.

Non-finite values such as `NaN` and `Infinity` are also rejected.

## Discover result fields

```bash
pyextrusion fields
pyextrusion fields --section scrap
pyextrusion field production.bars_manufactured
```

## Discover error codes

```bash
pyextrusion errors
pyextrusion error PX1003
```

These commands are useful for software integrations because they expose the public identifiers instead of relying on guessed field names.

---
