# websocket.constants runtime API

- Module: websocket.constants
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:38:27Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### websocket.constants

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "CloseStatus", 
    "ConnectionStatus", 
    "Enum", 
    "OpCode", 
    "absolute_import", 
    "unique"
  ]
}

### websocket.constants.CloseStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "AbnormalClose", 
    "BadGateway", 
    "ExtensionRequired", 
    "ForceTcpDrop", 
    "GoingWay", 
    "InternalEndpointRrror", 
    "InvalidPayload", 
    "InvalidSubprotocolData", 
    "MessageTooBig", 
    "NoStatus", 
    "Normal", 
    "OmitHandshake", 
    "PolicyViolation", 
    "ProtocolError", 
    "SubprotocolError", 
    "TlsHandshake", 
    "TryAgainLater", 
    "Undefined", 
    "UnsupportedData", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### websocket.constants.ConnectionStatus

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "Closed", 
    "Closing", 
    "Failed", 
    "Opened", 
    "Opening", 
    "Undefined", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### websocket.constants.Enum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Generic enumeration.

    Derive from this class to define new enumerations.



Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### websocket.constants.Enum._convert

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "websocket.constants.Enum"
}

### websocket.constants.OpCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "Binary", 
    "Close", 
    "Continuation", 
    "ControlRsvb", 
    "ControlRsvc", 
    "ControlRsvd", 
    "ControlRsve", 
    "ControlRsvf", 
    "Ping", 
    "Pong", 
    "Rsv3", 
    "Rsv4", 
    "Rsv5", 
    "Rsv6", 
    "Rsv7", 
    "Text", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### websocket.constants.unique

- Kind: function
- Signature: (enumeration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- websocket.constants.CloseStatus — INHERITS → enum.Enum (Runtime class __bases__)
- websocket.constants.ConnectionStatus — INHERITS → enum.Enum (Runtime class __bases__)
- websocket.constants.Enum — DECLARES_METHOD → websocket.constants.Enum._convert (Runtime class dictionary)
- websocket.constants.Enum — INHERITS → __builtin__.object (Runtime class __bases__)
- websocket.constants.OpCode — INHERITS → enum.Enum (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:38:27Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 5 relationships.
