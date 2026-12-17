# gui.shared.formatters.servers runtime API

- Module: gui.shared.formatters.servers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:44:49Z
- Symbols: 6
- Resources: 0

## Runtime symbols

### gui.shared.formatters.servers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "HOST_AVAILABILITY", 
    "PING_STATUSES", 
    "R", 
    "_UNAVAILABLE_DATA_PLACEHOLDER", 
    "absolute_import", 
    "backport", 
    "formatPingStatus", 
    "icons", 
    "makePingStatusIcon", 
    "text_styles"
  ]
}

### gui.shared.formatters.servers.HOST_AVAILABILITY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "IGNORED", 
    "NOT_AVAILABLE", 
    "NOT_RECOMMENDED", 
    "RECOMMENDED", 
    "REQUESTED", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.servers.PING_STATUSES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "NORM", 
    "REQUESTED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.formatters.servers._UNAVAILABLE_DATA_PLACEHOLDER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.formatters.servers.formatPingStatus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "csisStatus", 
      "isColorBlind", 
      "isSelected", 
      "pingStatus", 
      "pingValue", 
      "useBigSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/formatters/servers.py", 
    "first_line": 13, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.formatters.servers.makePingStatusIcon

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "pingStatus", 
      "colorBlindName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/formatters/servers.py", 
    "first_line": 50, 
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

- gui.shared.formatters.servers.HOST_AVAILABILITY — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.servers.PING_STATUSES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.servers — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.formatters.servers — IMPORTS → gui.shared.formatters.icons (Runtime module namespace reference)
- gui.shared.formatters.servers — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:44:49Z | runtime_introspection | Read-only REPL inventory: 6 symbols and 5 relationships.
