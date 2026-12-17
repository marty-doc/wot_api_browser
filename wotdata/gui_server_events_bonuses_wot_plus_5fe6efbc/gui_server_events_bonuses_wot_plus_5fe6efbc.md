# gui.server_events.bonuses_wot_plus runtime API

- Module: gui.server_events.bonuses_wot_plus
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:43:54Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.server_events.bonuses_wot_plus

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "Features", 
    "WotPlusTier", 
    "_FEATURE_TO_BONUS_ORDER_LIST", 
    "_baseArgsProvider", 
    "_getAvailableBonusesForTier", 
    "_updateBonusList", 
    "_updateList", 
    "getAvailableCoreBonuses", 
    "getAvailableProBonuses", 
    "getSubscriptionAvailableBonuses", 
    "getUniqueAvailableProBonuses", 
    "typing", 
    "wotp_b"
  ]
}

### gui.server_events.bonuses_wot_plus.Features

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "ADDITIONAL_XP", 
    "ALL", 
    "BADGES", 
    "BATTLE_BONUSES", 
    "BATTLE_PASS", 
    "CREW_ASSISTANT", 
    "DAILY_ATTENDANCE", 
    "EXCLUDED_MAP", 
    "EXCLUSIVE_VEHICLE", 
    "FREE_EQUIPMENT_DEMOUNTING", 
    "GOLD_RESERVE", 
    "OPTIONAL_DEVICES_ASSISTANT", 
    "PASSIVE_CREW_XP", 
    "PRO_BOOST", 
    "SERVICE_RECORD_CUSTOMIZATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.bonuses_wot_plus.WotPlusTier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "CORE", 
    "NONE", 
    "PRO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.bonuses_wot_plus._baseArgsProvider

- Kind: function
- Signature: (storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "storage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.bonuses_wot_plus._getAvailableBonusesForTier

- Kind: function
- Signature: (storage, tierID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "storage", 
      "tierID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.bonuses_wot_plus._updateBonusList

- Kind: function
- Signature: (bonusList, featureIDList, storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonusList", 
      "featureIDList", 
      "storage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.bonuses_wot_plus._updateList

- Kind: function
- Signature: (bonusList, bunusClass, bonusArguments)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonusList", 
      "bunusClass", 
      "bonusArguments"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.bonuses_wot_plus.getAvailableCoreBonuses

- Kind: function
- Signature: (storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "storage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.bonuses_wot_plus.getAvailableProBonuses

- Kind: function
- Signature: (storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "storage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.bonuses_wot_plus.getSubscriptionAvailableBonuses

- Kind: function
- Signature: (storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "storage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.server_events.bonuses_wot_plus.getUniqueAvailableProBonuses

- Kind: function
- Signature: (storage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "storage"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/server_events/bonuses_wot_plus.py", 
    "first_line": 71, 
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

- gui.server_events.bonuses_wot_plus.Features — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.bonuses_wot_plus.WotPlusTier — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.bonuses_wot_plus — IMPORTS → gui.server_events.bonuses (Runtime module namespace reference)
- gui.server_events.bonuses_wot_plus — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:43:54Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 4 relationships.
