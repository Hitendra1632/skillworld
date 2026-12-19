# Architecture
- Module `pantry.store.Store`: deep module, 3-method interface (add, list, expiring); hides file format and sorting. Seam = Store interface (single test seam).
- Module `pantry.cli.main(argv)`: adapter, parses args, prints `expiry name`. Returns exit code, so it is testable without a subprocess.
## Interface contract (api-and-interface-design: contract first)
- add(name:str, expiry:date) -> None; ValueError on blank name.
- list() -> list[{"name","expiry"(ISO str)}] sorted by expiry.
- expiring(days:int, today:date|None) -> same shape; includes already-expired. `today` injectable for tests (Hyrum's law: output format `expiry name` is now a contract).
## Data flow
argv -> cli -> Store -> JSON file.
