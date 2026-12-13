# gui.server_events.personal_progress.storage runtime API

- Module: gui.server_events.personal_progress.storage
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:56Z
- Symbols: 32
- Resources: 0

## Runtime symbols

### gui.server_events.personal_progress.storage

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "BattleProgressStorage", 
    "CONTAINER", 
    "ClientProgressStorage", 
    "LobbyProgressStorage", 
    "PostBattleProgressStorage", 
    "VISIBLE_SCOPE", 
    "builders", 
    "collectors", 
    "quest_progress", 
    "typing", 
    "visitors"
  ]
}

### gui.server_events.personal_progress.storage.BattleProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_getCurrentScope", 
    "_getMetricsVisitors", 
    "_updateLocks", 
    "getBodyProgresses", 
    "getChangedConditions", 
    "getHeaderProgresses", 
    "getTimerConditions", 
    "getUniqueCompletionRequirement"
  ], 
  "bases": [
    "gui.server_events.personal_progress.storage.ClientProgressStorage"
  ]
}

### gui.server_events.personal_progress.storage.BattleProgressStorage._getCurrentScope

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.BattleProgressStorage"
}

### gui.server_events.personal_progress.storage.BattleProgressStorage._getMetricsVisitors

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.BattleProgressStorage"
}

### gui.server_events.personal_progress.storage.BattleProgressStorage._updateLocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.BattleProgressStorage"
}

### gui.server_events.personal_progress.storage.BattleProgressStorage.getBodyProgresses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.BattleProgressStorage"
}

### gui.server_events.personal_progress.storage.BattleProgressStorage.getChangedConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.BattleProgressStorage"
}

### gui.server_events.personal_progress.storage.BattleProgressStorage.getHeaderProgresses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.BattleProgressStorage"
}

### gui.server_events.personal_progress.storage.BattleProgressStorage.getTimerConditions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.BattleProgressStorage"
}

### gui.server_events.personal_progress.storage.BattleProgressStorage.getUniqueCompletionRequirement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.BattleProgressStorage"
}

### gui.server_events.personal_progress.storage.CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BODY", 
    "HEADER"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.storage.ClientProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_createProgress", 
    "_getBuilders", 
    "_getCurrentScope", 
    "_getMetricsVisitors", 
    "_updateLocks", 
    "getBodyProgresses", 
    "getHeaderProgresses", 
    "getUniqueCompletionRequirement", 
    "sortProgresses", 
    "update"
  ], 
  "bases": [
    "quest_progress.ProgressStorage"
  ]
}

### gui.server_events.personal_progress.storage.ClientProgressStorage._createProgress

- Kind: method
- Signature: (self, progressID, configData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.ClientProgressStorage._getBuilders

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.ClientProgressStorage._getCurrentScope

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.ClientProgressStorage._getMetricsVisitors

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.ClientProgressStorage._updateLocks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.ClientProgressStorage.getBodyProgresses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.ClientProgressStorage.getHeaderProgresses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.ClientProgressStorage.getUniqueCompletionRequirement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.ClientProgressStorage.sortProgresses

- Kind: method
- Signature: (self, progresses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.ClientProgressStorage.update

- Kind: method
- Signature: (self, progressesInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.ClientProgressStorage"
}

### gui.server_events.personal_progress.storage.LobbyProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getCurrentScope", 
    "_getMetricsVisitors", 
    "getBodyProgresses", 
    "getHeaderProgresses", 
    "getUniqueCompletionRequirement", 
    "markAsCompleted"
  ], 
  "bases": [
    "gui.server_events.personal_progress.storage.ClientProgressStorage"
  ]
}

### gui.server_events.personal_progress.storage.LobbyProgressStorage._getCurrentScope

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.LobbyProgressStorage"
}

### gui.server_events.personal_progress.storage.LobbyProgressStorage._getMetricsVisitors

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.LobbyProgressStorage"
}

### gui.server_events.personal_progress.storage.LobbyProgressStorage.getBodyProgresses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.LobbyProgressStorage"
}

### gui.server_events.personal_progress.storage.LobbyProgressStorage.getHeaderProgresses

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.LobbyProgressStorage"
}

### gui.server_events.personal_progress.storage.LobbyProgressStorage.getUniqueCompletionRequirement

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.LobbyProgressStorage"
}

### gui.server_events.personal_progress.storage.LobbyProgressStorage.markAsCompleted

- Kind: method
- Signature: (self, isCompleted, isFullCompleted)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.LobbyProgressStorage"
}

### gui.server_events.personal_progress.storage.PostBattleProgressStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getMetricsVisitors"
  ], 
  "bases": [
    "gui.server_events.personal_progress.storage.LobbyProgressStorage"
  ]
}

### gui.server_events.personal_progress.storage.PostBattleProgressStorage._getMetricsVisitors

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.storage.PostBattleProgressStorage"
}

### gui.server_events.personal_progress.storage.VISIBLE_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE", 
    "HANGAR"
  ], 
  "bases": []
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.personal_progress.storage.BattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.BattleProgressStorage._getCurrentScope (Runtime class dictionary)
- gui.server_events.personal_progress.storage.BattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.BattleProgressStorage._getMetricsVisitors (Runtime class dictionary)
- gui.server_events.personal_progress.storage.BattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.BattleProgressStorage._updateLocks (Runtime class dictionary)
- gui.server_events.personal_progress.storage.BattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.BattleProgressStorage.getBodyProgresses (Runtime class dictionary)
- gui.server_events.personal_progress.storage.BattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.BattleProgressStorage.getChangedConditions (Runtime class dictionary)
- gui.server_events.personal_progress.storage.BattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.BattleProgressStorage.getHeaderProgresses (Runtime class dictionary)
- gui.server_events.personal_progress.storage.BattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.BattleProgressStorage.getTimerConditions (Runtime class dictionary)
- gui.server_events.personal_progress.storage.BattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.BattleProgressStorage.getUniqueCompletionRequirement (Runtime class dictionary)
- gui.server_events.personal_progress.storage.BattleProgressStorage — INHERITS → gui.server_events.personal_progress.storage.ClientProgressStorage (Runtime class __bases__)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage._createProgress (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage._getBuilders (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage._getCurrentScope (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage._getMetricsVisitors (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage._updateLocks (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage.getBodyProgresses (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage.getHeaderProgresses (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage.getUniqueCompletionRequirement (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage.sortProgresses (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.ClientProgressStorage.update (Runtime class dictionary)
- gui.server_events.personal_progress.storage.ClientProgressStorage — INHERITS → quest_progress.ProgressStorage (Runtime class __bases__)
- gui.server_events.personal_progress.storage.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.LobbyProgressStorage._getCurrentScope (Runtime class dictionary)
- gui.server_events.personal_progress.storage.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.LobbyProgressStorage._getMetricsVisitors (Runtime class dictionary)
- gui.server_events.personal_progress.storage.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.LobbyProgressStorage.getBodyProgresses (Runtime class dictionary)
- gui.server_events.personal_progress.storage.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.LobbyProgressStorage.getHeaderProgresses (Runtime class dictionary)
- gui.server_events.personal_progress.storage.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.LobbyProgressStorage.getUniqueCompletionRequirement (Runtime class dictionary)
- gui.server_events.personal_progress.storage.LobbyProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.LobbyProgressStorage.markAsCompleted (Runtime class dictionary)
- gui.server_events.personal_progress.storage.LobbyProgressStorage — INHERITS → gui.server_events.personal_progress.storage.ClientProgressStorage (Runtime class __bases__)
- gui.server_events.personal_progress.storage.PostBattleProgressStorage — DECLARES_METHOD → gui.server_events.personal_progress.storage.PostBattleProgressStorage._getMetricsVisitors (Runtime class dictionary)
- gui.server_events.personal_progress.storage.PostBattleProgressStorage — INHERITS → gui.server_events.personal_progress.storage.LobbyProgressStorage (Runtime class __bases__)
- gui.server_events.personal_progress.storage — IMPORTS → gui.server_events.personal_progress.builders (Runtime module namespace reference)
- gui.server_events.personal_progress.storage — IMPORTS → gui.server_events.personal_progress.collectors (Runtime module namespace reference)
- gui.server_events.personal_progress.storage — IMPORTS → gui.server_events.personal_progress.visitors (Runtime module namespace reference)
- gui.server_events.personal_progress.storage — IMPORTS → quest_progress (Runtime module namespace reference)
- gui.server_events.personal_progress.storage — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:56Z | runtime_introspection | Read-only REPL inventory: 32 symbols and 34 relationships.
