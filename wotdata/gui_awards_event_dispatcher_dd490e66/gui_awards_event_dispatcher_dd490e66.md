# gui.awards.event_dispatcher runtime API

- Module: gui.awards.event_dispatcher
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:05:45Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.awards.event_dispatcher

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "DynamicRewardWindow", 
    "showAwardWindow", 
    "showBoosterAward", 
    "showClanJoinAward", 
    "showDynamicAward", 
    "showRecruiterAward", 
    "showTelecomAward", 
    "showVehicleCollectorAward", 
    "showVehicleCollectorOfEverythingAward", 
    "specialAwards"
  ]
}

### gui.awards.event_dispatcher.DynamicRewardWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_eventName", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

### gui.awards.event_dispatcher.DynamicRewardWindow._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.awards.event_dispatcher.DynamicRewardWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/reward_window.py", 
    "first_line": 306, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.awards.event_dispatcher.showAwardWindow

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "award", 
      "isUniqueName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/event_dispatcher.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.awards.event_dispatcher.showBoosterAward

- Kind: function
- Signature: (booster)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "booster"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/awards/event_dispatcher.py", 
    "first_line": 6, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.awards.event_dispatcher.showClanJoinAward

- Kind: function
- Signature: (clanAbbrev, clanName, clanDbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "clanAbbrev", 
      "clanName", 
      "clanDbID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/awards/event_dispatcher.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.awards.event_dispatcher.showDynamicAward

- Kind: function
- Signature: (eventName, bonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "eventName", 
      "bonuses"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/awards/event_dispatcher.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.awards.event_dispatcher.showRecruiterAward

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/awards/event_dispatcher.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.awards.event_dispatcher.showTelecomAward

- Kind: function
- Signature: (vehicleDesrs, bundleID, hasCrew, hasBrotherhood)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicleDesrs", 
      "bundleID", 
      "hasCrew", 
      "hasBrotherhood"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/awards/event_dispatcher.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.awards.event_dispatcher.showVehicleCollectorAward

- Kind: function
- Signature: (nationID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "nationID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/awards/event_dispatcher.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.awards.event_dispatcher.showVehicleCollectorOfEverythingAward

- Kind: function
- Signature: (*args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 71, 
    "defaults": [], 
    "filename": "scripts/client/gui/awards/event_dispatcher.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.awards.event_dispatcher.DynamicRewardWindow — DECLARES_METHOD → gui.awards.event_dispatcher.DynamicRewardWindow._initialize (Runtime class dictionary)
- gui.awards.event_dispatcher.DynamicRewardWindow — INHERITS → gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.awards.event_dispatcher — IMPORTS → gui.awards.special_achievement_awards (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:05:45Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 3 relationships.
