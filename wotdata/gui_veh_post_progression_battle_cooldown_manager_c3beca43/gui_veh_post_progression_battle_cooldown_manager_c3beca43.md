# gui.veh_post_progression.battle_cooldown_manager runtime API

- Module: gui.veh_post_progression.battle_cooldown_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:48:31Z
- Symbols: 20
- Resources: 0

## Runtime symbols

### gui.veh_post_progression.battle_cooldown_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BattleCooldownManager", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager"
  ]
}

### gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_showSysMessage", 
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

### gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "msg"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/battle_cooldown_manager.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/battle_cooldown_manager.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rqTypeID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/battle_cooldown_manager.py", 
    "first_line": 9, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.veh_post_progression.battle_cooldown_manager.REQUEST_SCOPE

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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager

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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.adjust

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.getCommonCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.getCoolDownMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.getTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.isInProcess

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.reset

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

### gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager", 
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

- gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager._showSysMessage (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager.lookupName (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.BattleCooldownManager — INHERITS → gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- gui.veh_post_progression.battle_cooldown_manager.REQUEST_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.adjust (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.fireEvent (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.getTime (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.isInProcess (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.lookupName (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.process (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.reset (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — DECLARES_METHOD → gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager.validate (Runtime class dictionary)
- gui.veh_post_progression.battle_cooldown_manager.RequestCooldownManager — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:48:31Z | runtime_introspection | Read-only REPL inventory: 20 symbols and 19 relationships.
