# gui.battle_control.controllers.spam_protection.cooldown_manager runtime API

- Module: gui.battle_control.controllers.spam_protection.cooldown_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:06:35Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.spam_protection.cooldown_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BigWorld", 
    "DEFAULT_COOLDOWN", 
    "SpamCooldownManager", 
    "absolute_import", 
    "typing"
  ]
}

### gui.battle_control.controllers.spam_protection.cooldown_manager.DEFAULT_COOLDOWN

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "destroy", 
    "isInProcess", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/cooldown_manager.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.isInProcess

- Kind: method
- Signature: (self, eventKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "eventKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/cooldown_manager.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "eventKey", 
      "coolDown"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/battle_control/controllers/spam_protection/cooldown_manager.py", 
    "first_line": 26, 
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

- gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.destroy (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.isInProcess (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager — DECLARES_METHOD → gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.process (Runtime class dictionary)
- gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.spam_protection.cooldown_manager — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.spam_protection.cooldown_manager — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:06:35Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
