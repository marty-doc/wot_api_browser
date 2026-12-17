# gui.prb_control.entities.base.legacy.listener runtime API

- Module: gui.prb_control.entities.base.legacy.listener
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:50Z
- Symbols: 19
- Resources: 0

## Runtime symbols

### gui.prb_control.entities.base.legacy.listener

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ILegacyIntroListener", 
    "ILegacyListener", 
    "IPrbListener"
  ]
}

### gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "onLegacyListReceived", 
    "onLegacyRosterReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener.onLegacyListReceived

- Kind: method
- Signature: (self, prebattles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "prebattles"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener.onLegacyRosterReceived

- Kind: method
- Signature: (self, prebattleID, iterator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "prebattleID", 
      "iterator"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerAdded

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerRemoved

- Kind: method
- Signature: (self, entity, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerRosterChanged

- Kind: method
- Signature: (self, entity, actorInfo, playerInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "actorInfo", 
      "playerInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerStateChanged

- Kind: method
- Signature: (self, entity, roster, accountInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "roster", 
      "accountInfo"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerTeamNumberChanged

- Kind: method
- Signature: (self, entity, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "entity", 
      "team"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPropertyUpdated

- Kind: method
- Signature: (self, entity, propertyName, propertyValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "propertyName", 
      "propertyValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onRostersChanged

- Kind: method
- Signature: (self, entity, rosters, full)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "rosters", 
      "full"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onSettingUpdated

- Kind: method
- Signature: (self, entity, settingName, settingValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "settingName", 
      "settingValue"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.ILegacyListener.onTeamStatesReceived

- Kind: method
- Signature: (self, entity, team1State, team2State)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "entity", 
      "team1State", 
      "team2State"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/legacy/listener.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.IPrbListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "prbDispatcher", 
    "prbEntity", 
    "startPrbListening", 
    "stopPrbListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.prb_control.entities.base.legacy.listener.IPrbListener.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.legacy.listener.IPrbListener"
}

### gui.prb_control.entities.base.legacy.listener.IPrbListener.prbEntity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.entities.base.legacy.listener.IPrbListener"
}

### gui.prb_control.entities.base.legacy.listener.IPrbListener.startPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.prb_control.entities.base.legacy.listener.IPrbListener.stopPrbListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.prb_control.entities.base.legacy.listener.IPrbListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/prb_control/entities/base/listener.py", 
    "first_line": 23, 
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

- gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener.onLegacyListReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener.onLegacyRosterReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener — INHERITS → gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.ILegacyListener — INHERITS → gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.prb_control.entities.base.legacy.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.IPrbListener.startPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.IPrbListener — DECLARES_METHOD → gui.prb_control.entities.base.legacy.listener.IPrbListener.stopPrbListening (Runtime class dictionary)
- gui.prb_control.entities.base.legacy.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.base.legacy.listener.IPrbListener.prbDispatcher (Runtime property descriptor)
- gui.prb_control.entities.base.legacy.listener.IPrbListener — DECLARES_PROPERTY → gui.prb_control.entities.base.legacy.listener.IPrbListener.prbEntity (Runtime property descriptor)
- gui.prb_control.entities.base.legacy.listener.IPrbListener — INHERITS → __builtin__.object (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:50Z | runtime_introspection | Read-only REPL inventory: 19 symbols and 18 relationships.
