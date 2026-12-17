# gui.anonymizer.battle_cooldown_manager runtime API

- Module: gui.anonymizer.battle_cooldown_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:39Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.anonymizer.battle_cooldown_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BattleCooldownManager", 
    "I18nActionID", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager"
  ]
}

### gui.anonymizer.battle_cooldown_manager.BattleCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.anonymizer.battle_cooldown_manager.BattleCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/battle_cooldown_manager.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.BattleCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/anonymizer/battle_cooldown_manager.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.I18nActionID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "actionID", 
    "getI18nName", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.anonymizer.battle_cooldown_manager.I18nActionID.getI18nName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.I18nActionID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.I18nActionID.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.I18nActionID", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_errors.py", 
    "first_line": 43, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.REQUEST_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_RequestCooldownManager__getCommonCooldownTimeLeft", 
    "_showSysMessage", 
    "adjust", 
    "fireEvent", 
    "getCommonCooldown", 
    "getCoolDownMessage", 
    "getDefaultCoolDown", 
    "getTime", 
    "isInProcess", 
    "lookupName", 
    "process", 
    "reset", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 211, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 206, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.adjust

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 179, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCommonCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCoolDownMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.isInProcess

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.reset

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "rqTypeID", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/rq_cooldown.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.anonymizer.battle_cooldown_manager.BattleCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.BattleCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.BattleCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.BattleCooldownManager.lookupName (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.BattleCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.anonymizer.battle_cooldown_manager.I18nActionID — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.I18nActionID.getI18nName (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.I18nActionID — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.I18nActionID.getName (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.I18nActionID — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.anonymizer.battle_cooldown_manager.REQUEST_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.adjust (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.fireEvent (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getTime (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.isInProcess (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.lookupName (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.process (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.reset (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.validate (Runtime class dictionary)
- gui.anonymizer.battle_cooldown_manager.RequestCooldownManager — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:39Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
