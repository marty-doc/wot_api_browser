# messenger.formatters.personal_reserves runtime API

- Module: messenger.formatters.personal_reserves
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:05:06Z
- Symbols: 14
- Resources: 0

## Runtime symbols

### messenger.formatters.personal_reserves

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "GeneralFormatter", 
    "IPersonalReservesExpirableFormatter", 
    "IPersonalReservesFormatter", 
    "PersonalReservesSoonExpirationFormatter", 
    "R", 
    "ReleaseFormatter", 
    "absolute_import", 
    "backport", 
    "g_settings", 
    "html"
  ]
}

### messenger.formatters.personal_reserves.GeneralFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "getCtx", 
    "getText", 
    "getTitle", 
    "getValues"
  ], 
  "bases": [
    "messenger.formatters.service_channel.SimpleFormatter"
  ]
}

### messenger.formatters.personal_reserves.GeneralFormatter.getCtx

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_reserves.GeneralFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.personal_reserves.GeneralFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_reserves.GeneralFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 581, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.personal_reserves.GeneralFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_reserves.GeneralFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.personal_reserves.GeneralFormatter.getValues

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_reserves.GeneralFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 147527, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/service_channel.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.personal_reserves.IPersonalReservesExpirableFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.personal_reserves.IPersonalReservesFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "messenger.formatters.service_channel.GeneralFormatter"
  ]
}

### messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.personal_reserves.IPersonalReservesExpirableFormatter"
  ]
}

### messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_reserves.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_reserves.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.personal_reserves.ReleaseFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getText", 
    "getTitle"
  ], 
  "bases": [
    "messenger.formatters.personal_reserves.IPersonalReservesFormatter"
  ]
}

### messenger.formatters.personal_reserves.ReleaseFormatter.getText

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_reserves.ReleaseFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_reserves.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### messenger.formatters.personal_reserves.ReleaseFormatter.getTitle

- Kind: method
- Signature: (self, message, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "messenger.formatters.personal_reserves.ReleaseFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "message"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/messenger/formatters/personal_reserves.py", 
    "first_line": 22, 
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

- messenger.formatters.personal_reserves.GeneralFormatter — DECLARES_METHOD → messenger.formatters.personal_reserves.GeneralFormatter.getCtx (Runtime class dictionary)
- messenger.formatters.personal_reserves.GeneralFormatter — DECLARES_METHOD → messenger.formatters.personal_reserves.GeneralFormatter.getText (Runtime class dictionary)
- messenger.formatters.personal_reserves.GeneralFormatter — DECLARES_METHOD → messenger.formatters.personal_reserves.GeneralFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.personal_reserves.GeneralFormatter — DECLARES_METHOD → messenger.formatters.personal_reserves.GeneralFormatter.getValues (Runtime class dictionary)
- messenger.formatters.personal_reserves.GeneralFormatter — INHERITS → messenger.formatters.service_channel.SimpleFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves.IPersonalReservesExpirableFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves.IPersonalReservesFormatter — INHERITS → messenger.formatters.service_channel.GeneralFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter — DECLARES_METHOD → messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter.getText (Runtime class dictionary)
- messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter — DECLARES_METHOD → messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.personal_reserves.PersonalReservesSoonExpirationFormatter — INHERITS → messenger.formatters.personal_reserves.IPersonalReservesExpirableFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves.ReleaseFormatter — DECLARES_METHOD → messenger.formatters.personal_reserves.ReleaseFormatter.getText (Runtime class dictionary)
- messenger.formatters.personal_reserves.ReleaseFormatter — DECLARES_METHOD → messenger.formatters.personal_reserves.ReleaseFormatter.getTitle (Runtime class dictionary)
- messenger.formatters.personal_reserves.ReleaseFormatter — INHERITS → messenger.formatters.personal_reserves.IPersonalReservesFormatter (Runtime class __bases__)
- messenger.formatters.personal_reserves — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- messenger.formatters.personal_reserves — IMPORTS → helpers.html (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:05:06Z | runtime_introspection | Read-only REPL inventory: 14 symbols and 15 relationships.
