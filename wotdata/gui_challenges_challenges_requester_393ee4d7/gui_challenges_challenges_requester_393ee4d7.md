# gui.challenges.challenges_requester runtime API

- Module: gui.challenges.challenges_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:07:37Z
- Symbols: 13
- Resources: 0

## Runtime symbols

### gui.challenges.challenges_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BigWorld", 
    "CHALLENGES_PDATA_KEY", 
    "ChallengesRequester", 
    "IChallengesRequester", 
    "absolute_import"
  ]
}

### gui.challenges.challenges_requester.AbstractSyncDataRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

### gui.challenges.challenges_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "key", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_requester.AbstractSyncDataRequester", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "path", 
      "defaultValue"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/utils/requesters/abstract.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_requester.CHALLENGES_PDATA_KEY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.challenges.challenges_requester.ChallengesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_preprocessValidData", 
    "_requestCache", 
    "getUsedFreeRestarts"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IChallengesRequester"
  ]
}

### gui.challenges.challenges_requester.ChallengesRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_requester.ChallengesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "data"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_requester.py", 
    "first_line": 14, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_requester.ChallengesRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_requester.ChallengesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/challenges/challenges_requester.py", 
    "first_line": 17, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_requester.ChallengesRequester.getUsedFreeRestarts

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_requester.ChallengesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/challenges/challenges_requester.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.challenges.challenges_requester.IChallengesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getUsedFreeRestarts"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.challenges.challenges_requester.IChallengesRequester.getUsedFreeRestarts

- Kind: method
- Signature: (self, challengeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.challenges.challenges_requester.IChallengesRequester", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "challengeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/utils/requesters.py", 
    "first_line": 2014, 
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

- gui.challenges.challenges_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.challenges.challenges_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.challenges.challenges_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.challenges.challenges_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.challenges.challenges_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.challenges.challenges_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.challenges.challenges_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.challenges.challenges_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.challenges.challenges_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.challenges.challenges_requester.ChallengesRequester — DECLARES_METHOD → gui.challenges.challenges_requester.ChallengesRequester._preprocessValidData (Runtime class dictionary)
- gui.challenges.challenges_requester.ChallengesRequester — DECLARES_METHOD → gui.challenges.challenges_requester.ChallengesRequester._requestCache (Runtime class dictionary)
- gui.challenges.challenges_requester.ChallengesRequester — DECLARES_METHOD → gui.challenges.challenges_requester.ChallengesRequester.getUsedFreeRestarts (Runtime class dictionary)
- gui.challenges.challenges_requester.ChallengesRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.challenges.challenges_requester.ChallengesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IChallengesRequester (Runtime class __bases__)
- gui.challenges.challenges_requester.IChallengesRequester — DECLARES_METHOD → gui.challenges.challenges_requester.IChallengesRequester.getUsedFreeRestarts (Runtime class dictionary)
- gui.challenges.challenges_requester.IChallengesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.challenges.challenges_requester — IMPORTS → BigWorld (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:07:37Z | runtime_introspection | Read-only REPL inventory: 13 symbols and 13 relationships.
