# gui.battle_control.controllers.spam_protection.cooldown_manager runtime API

- Module: gui.battle_control.controllers.spam_protection.cooldown_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:43:13Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.battle_control.controllers.spam_protection.cooldown_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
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
  "attribute_count": 8, 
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
  "owner_class": "gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager"
}

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.isInProcess

- Kind: method
- Signature: (self, eventKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager"
}

### gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_control.controllers.spam_protection.cooldown_manager.SpamCooldownManager"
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

- 2026-12-12T22:43:13Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 6 relationships.
