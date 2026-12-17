# gui.server_events.personal_progress.collectors runtime API

- Module: gui.server_events.personal_progress.collectors
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:23Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.server_events.personal_progress.collectors

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "BattleBodyProgressCollector", 
    "BattleHeaderProgressCollector", 
    "BattleProgressCollector", 
    "BattleUniqueProgressCollector", 
    "BodyProgressCollector", 
    "CONTAINER", 
    "ChangedProgressCollector", 
    "ClientProgressCollector", 
    "HeaderProgressCollector", 
    "LobbyBodyProgressCollector", 
    "LobbyHeaderProgressCollector", 
    "LobbyProgressCollector", 
    "ProgressWithTimerCollector", 
    "QUEST_PROGRESS_STATE", 
    "SubQuestProgressCollector", 
    "UniqueProgressCollector", 
    "VISIBLE_SCOPE", 
    "quest_progress", 
    "typing"
  ]
}

### gui.server_events.personal_progress.collectors.BattleBodyProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.BattleBodyProgressCollector.validate

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.BattleBodyProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector.validate

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.BattleProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.BattleProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.BattleProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector.validate

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.BodyProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.BodyProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.BodyProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "BODY", 
    "HEADER"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.collectors.ChangedProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.BattleBodyProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.ChangedProgressCollector.validate

- Kind: method
- Signature: (self, condProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.ChangedProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.ClientProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "collect", 
    "validate"
  ], 
  "bases": [
    "quest_progress.IDataCollector"
  ]
}

### gui.server_events.personal_progress.collectors.ClientProgressCollector.collect

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.ClientProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.ClientProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.ClientProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.HeaderProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.HeaderProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.HeaderProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector.validate

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.SubQuestProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector.validate

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.LobbyProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.LobbyProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.LobbyProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.ProgressWithTimerCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.BattleBodyProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.ProgressWithTimerCollector.validate

- Kind: method
- Signature: (self, condProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.ProgressWithTimerCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "condProgress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.QUEST_PROGRESS_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "COMPLETED", 
    "COMPLETED_STATES", 
    "FAILED", 
    "FINISHED_STATES", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "PRELIMINARY_COMPLETED", 
    "PRELIMINARY_FAILED"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.collectors.SubQuestProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_isMain", 
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.SubQuestProgressCollector.validate

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.SubQuestProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.UniqueProgressCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "validate"
  ], 
  "bases": [
    "gui.server_events.personal_progress.collectors.ClientProgressCollector"
  ]
}

### gui.server_events.personal_progress.collectors.UniqueProgressCollector.validate

- Kind: method
- Signature: (cls, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.collectors.UniqueProgressCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "progress"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/personal_progress/collectors.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.personal_progress.collectors.VISIBLE_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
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

- gui.server_events.personal_progress.collectors.BattleBodyProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.BattleBodyProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.BattleBodyProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.BattleHeaderProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.BattleProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.BattleProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.BattleProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.BattleUniqueProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.BodyProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.BodyProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.BodyProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.ChangedProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.ChangedProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.ChangedProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.BattleBodyProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.ClientProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.ClientProgressCollector.collect (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.ClientProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.ClientProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.ClientProgressCollector — INHERITS → quest_progress.IDataCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.HeaderProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.HeaderProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.HeaderProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.LobbyBodyProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.LobbyHeaderProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.SubQuestProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.LobbyProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.LobbyProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.LobbyProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.ProgressWithTimerCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.ProgressWithTimerCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.ProgressWithTimerCollector — INHERITS → gui.server_events.personal_progress.collectors.BattleBodyProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.SubQuestProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.SubQuestProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.SubQuestProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors.UniqueProgressCollector — DECLARES_METHOD → gui.server_events.personal_progress.collectors.UniqueProgressCollector.validate (Runtime class dictionary)
- gui.server_events.personal_progress.collectors.UniqueProgressCollector — INHERITS → gui.server_events.personal_progress.collectors.ClientProgressCollector (Runtime class __bases__)
- gui.server_events.personal_progress.collectors — IMPORTS → quest_progress (Runtime module namespace reference)
- gui.server_events.personal_progress.collectors — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:23Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 31 relationships.
