# gui.anonymizer.battle_cooldown_manager runtime API

- Module: gui.anonymizer.battle_cooldown_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:03Z
- Symbols: 22
- Resources: 0

## Runtime symbols

### gui.anonymizer.battle_cooldown_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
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
  "attribute_count": 5, 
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
  "owner_class": "gui.anonymizer.battle_cooldown_manager.BattleCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.BattleCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.BattleCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.I18nActionID

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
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
  "owner_class": "gui.anonymizer.battle_cooldown_manager.I18nActionID"
}

### gui.anonymizer.battle_cooldown_manager.I18nActionID.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.I18nActionID"
}

### gui.anonymizer.battle_cooldown_manager.REQUEST_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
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
  "attribute_count": 18, 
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
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager._showSysMessage

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.adjust

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.fireEvent

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCommonCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getCoolDownMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getDefaultCoolDown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.getTime

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.isInProcess

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.lookupName

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.process

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.reset

- Kind: method
- Signature: (self, rqTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
}

### gui.anonymizer.battle_cooldown_manager.RequestCooldownManager.validate

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.anonymizer.battle_cooldown_manager.RequestCooldownManager"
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

- 2026-12-12T22:42:35Z | runtime_introspection | Read-only REPL inventory: 22 symbols and 21 relationships.
