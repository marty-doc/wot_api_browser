# gui.shared.utils.requesters.badges_requester runtime API

- Module: gui.shared.utils.requesters.badges_requester
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:47:25Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### gui.shared.utils.requesters.badges_requester

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BadgesRequester", 
    "BigWorld", 
    "IBadgesRequester", 
    "absolute_import", 
    "getAvailableBadges", 
    "typing"
  ]
}

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester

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

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester._getDefaultDataValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester._preprocessValidData

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester.getCacheValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester.getCacheValueByPath

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester", 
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

### gui.shared.utils.requesters.badges_requester.BadgesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_requestCache", 
    "available", 
    "selected"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IBadgesRequester"
  ]
}

### gui.shared.utils.requesters.badges_requester.BadgesRequester._requestCache

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.utils.requesters.badges_requester.BadgesRequester", 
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
    "filename": "scripts/client/gui/shared/utils/requesters/badges_requester.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.utils.requesters.badges_requester.BadgesRequester.available

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.badges_requester.BadgesRequester"
}

### gui.shared.utils.requesters.badges_requester.BadgesRequester.selected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.badges_requester.BadgesRequester"
}

### gui.shared.utils.requesters.badges_requester.IBadgesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "available", 
    "selected"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.shared.utils.requesters.badges_requester.IBadgesRequester.available

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.badges_requester.IBadgesRequester"
}

### gui.shared.utils.requesters.badges_requester.IBadgesRequester.selected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.badges_requester.IBadgesRequester"
}

### gui.shared.utils.requesters.badges_requester.getAvailableBadges

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/doc_loaders/badges_loader.py", 
    "first_line": 86, 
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

- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester — DECLARES_METHOD → gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester.AbstractSyncDataRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.badges_requester.BadgesRequester — DECLARES_METHOD → gui.shared.utils.requesters.badges_requester.BadgesRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.badges_requester.BadgesRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.badges_requester.BadgesRequester.available (Runtime property descriptor)
- gui.shared.utils.requesters.badges_requester.BadgesRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.badges_requester.BadgesRequester.selected (Runtime property descriptor)
- gui.shared.utils.requesters.badges_requester.BadgesRequester — INHERITS → gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.badges_requester.BadgesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IBadgesRequester (Runtime class __bases__)
- gui.shared.utils.requesters.badges_requester.IBadgesRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.badges_requester.IBadgesRequester.available (Runtime property descriptor)
- gui.shared.utils.requesters.badges_requester.IBadgesRequester — DECLARES_PROPERTY → gui.shared.utils.requesters.badges_requester.IBadgesRequester.selected (Runtime property descriptor)
- gui.shared.utils.requesters.badges_requester.IBadgesRequester — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.badges_requester — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.badges_requester — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:47:25Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
