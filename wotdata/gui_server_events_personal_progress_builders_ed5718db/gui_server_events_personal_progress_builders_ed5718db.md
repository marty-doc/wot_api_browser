# gui.server_events.personal_progress.builders runtime API

- Module: gui.server_events.personal_progress.builders
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:29:56Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### gui.server_events.personal_progress.builders

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "BiathlonProgressBuilder", 
    "BinaryProgressBuilder", 
    "CONTAINER", 
    "ClientProgressBuilder", 
    "DESCRIPTIONS", 
    "DISPLAY_TYPE", 
    "ValueProgressBuilder", 
    "VehicleTypesProgressBuilder", 
    "progress", 
    "quest_progress", 
    "strategy", 
    "typing"
  ]
}

### gui.server_events.personal_progress.builders.BiathlonProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createHeaderProgress", 
    "_getCommonProgress", 
    "_getValuesStrategy"
  ], 
  "bases": [
    "gui.server_events.personal_progress.builders.ClientProgressBuilder", 
    "quest_progress.BattlesSeriesProgressBuilder"
  ]
}

### gui.server_events.personal_progress.builders.BiathlonProgressBuilder._createHeaderProgress

- Kind: method
- Signature: (cls, commonProgress, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.BiathlonProgressBuilder"
}

### gui.server_events.personal_progress.builders.BiathlonProgressBuilder._getCommonProgress

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.BiathlonProgressBuilder"
}

### gui.server_events.personal_progress.builders.BiathlonProgressBuilder._getValuesStrategy

- Kind: method
- Signature: (cls, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.BiathlonProgressBuilder"
}

### gui.server_events.personal_progress.builders.BinaryProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getCommonProgress", 
    "_getValuesStrategy"
  ], 
  "bases": [
    "gui.server_events.personal_progress.builders.ClientProgressBuilder", 
    "quest_progress.BinaryProgressBuilder"
  ]
}

### gui.server_events.personal_progress.builders.BinaryProgressBuilder._getCommonProgress

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.BinaryProgressBuilder"
}

### gui.server_events.personal_progress.builders.BinaryProgressBuilder._getValuesStrategy

- Kind: method
- Signature: (cls, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.BinaryProgressBuilder"
}

### gui.server_events.personal_progress.builders.CONTAINER

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BODY", 
    "HEADER"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.builders.ClientProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_createBodyProgress", 
    "_createHeaderProgress", 
    "_getCommonProgress", 
    "_getHeaderLabelsStrategy", 
    "_getValuesStrategy", 
    "build"
  ], 
  "bases": [
    "quest_progress.IProgressBuilder"
  ]
}

### gui.server_events.personal_progress.builders.ClientProgressBuilder._createBodyProgress

- Kind: method
- Signature: (cls, commonProgress, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

### gui.server_events.personal_progress.builders.ClientProgressBuilder._createHeaderProgress

- Kind: method
- Signature: (cls, commonProgress, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

### gui.server_events.personal_progress.builders.ClientProgressBuilder._getCommonProgress

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

### gui.server_events.personal_progress.builders.ClientProgressBuilder._getHeaderLabelsStrategy

- Kind: method
- Signature: (cls, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

### gui.server_events.personal_progress.builders.ClientProgressBuilder._getValuesStrategy

- Kind: method
- Signature: (cls, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

### gui.server_events.personal_progress.builders.ClientProgressBuilder.build

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.ClientProgressBuilder"
}

### gui.server_events.personal_progress.builders.DESCRIPTIONS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AVERAGE", 
    "HEADER", 
    "REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.server_events.personal_progress.builders.DISPLAY_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BIATHLON", 
    "COUNTER", 
    "LIMITED", 
    "NONE", 
    "SERIES", 
    "SIMPLE"
  ], 
  "bases": []
}

### gui.server_events.personal_progress.builders.ValueProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createBodyProgress", 
    "_getCommonProgress", 
    "_getValuesStrategy"
  ], 
  "bases": [
    "gui.server_events.personal_progress.builders.ClientProgressBuilder", 
    "quest_progress.ValueProgressBuilder"
  ]
}

### gui.server_events.personal_progress.builders.ValueProgressBuilder._createBodyProgress

- Kind: method
- Signature: (cls, commonProgress, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.ValueProgressBuilder"
}

### gui.server_events.personal_progress.builders.ValueProgressBuilder._getCommonProgress

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.ValueProgressBuilder"
}

### gui.server_events.personal_progress.builders.ValueProgressBuilder._getValuesStrategy

- Kind: method
- Signature: (cls, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.ValueProgressBuilder"
}

### gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_createBodyProgress", 
    "_getCommonProgress", 
    "_getValuesStrategy"
  ], 
  "bases": [
    "gui.server_events.personal_progress.builders.ClientProgressBuilder", 
    "quest_progress.CounterProgressBuilder"
  ]
}

### gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._createBodyProgress

- Kind: method
- Signature: (cls, commonProgress, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder"
}

### gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._getCommonProgress

- Kind: method
- Signature: (cls, progressID, progressData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder"
}

### gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._getValuesStrategy

- Kind: method
- Signature: (cls, clientData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.server_events.personal_progress.builders.BiathlonProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.BiathlonProgressBuilder._createHeaderProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.BiathlonProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.BiathlonProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.BiathlonProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.BiathlonProgressBuilder._getValuesStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders.BiathlonProgressBuilder — INHERITS → gui.server_events.personal_progress.builders.ClientProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.BiathlonProgressBuilder — INHERITS → quest_progress.BattlesSeriesProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.BinaryProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.BinaryProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.BinaryProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.BinaryProgressBuilder._getValuesStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders.BinaryProgressBuilder — INHERITS → gui.server_events.personal_progress.builders.ClientProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.BinaryProgressBuilder — INHERITS → quest_progress.BinaryProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.ClientProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.ClientProgressBuilder._createBodyProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.ClientProgressBuilder._createHeaderProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.ClientProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.ClientProgressBuilder._getHeaderLabelsStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.ClientProgressBuilder._getValuesStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.ClientProgressBuilder.build (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ClientProgressBuilder — INHERITS → quest_progress.IProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.DESCRIPTIONS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.server_events.personal_progress.builders.ValueProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.ValueProgressBuilder._createBodyProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ValueProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.ValueProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ValueProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.ValueProgressBuilder._getValuesStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders.ValueProgressBuilder — INHERITS → gui.server_events.personal_progress.builders.ClientProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.ValueProgressBuilder — INHERITS → quest_progress.ValueProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._createBodyProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._getCommonProgress (Runtime class dictionary)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder — DECLARES_METHOD → gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder._getValuesStrategy (Runtime class dictionary)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder — INHERITS → gui.server_events.personal_progress.builders.ClientProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders.VehicleTypesProgressBuilder — INHERITS → quest_progress.CounterProgressBuilder (Runtime class __bases__)
- gui.server_events.personal_progress.builders — IMPORTS → gui.server_events.personal_progress.progress (Runtime module namespace reference)
- gui.server_events.personal_progress.builders — IMPORTS → gui.server_events.personal_progress.strategy (Runtime module namespace reference)
- gui.server_events.personal_progress.builders — IMPORTS → quest_progress (Runtime module namespace reference)
- gui.server_events.personal_progress.builders — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:29:56Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 31 relationships.
