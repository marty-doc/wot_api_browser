# LSKafkaLoggingComponent runtime API

- Module: LSKafkaLoggingComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:33:56Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### LSKafkaLoggingComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "DynamicScriptComponent", 
    "LSKafkaLoggingComponent", 
    "absolute_import"
  ]
}

### LSKafkaLoggingComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_DynamicScriptComponent__onAvatarReady", 
    "_isAvatarReady", 
    "_isValid", 
    "_onAvatarReady", 
    "keyName", 
    "onDestroy", 
    "onLeaveWorld", 
    "spaceID"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### LSKafkaLoggingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

### LSKafkaLoggingComponent.DynamicScriptComponent._isAvatarReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

### LSKafkaLoggingComponent.DynamicScriptComponent._isValid

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

### LSKafkaLoggingComponent.DynamicScriptComponent._onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

### LSKafkaLoggingComponent.DynamicScriptComponent.keyName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

### LSKafkaLoggingComponent.DynamicScriptComponent.onDestroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

### LSKafkaLoggingComponent.DynamicScriptComponent.onLeaveWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

### LSKafkaLoggingComponent.DynamicScriptComponent.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "LSKafkaLoggingComponent.DynamicScriptComponent"
}

### LSKafkaLoggingComponent.LSKafkaLoggingComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- LSKafkaLoggingComponent.DynamicScriptComponent — DECLARES_METHOD → LSKafkaLoggingComponent.DynamicScriptComponent._DynamicScriptComponent__onAvatarReady (Runtime class dictionary)
- LSKafkaLoggingComponent.DynamicScriptComponent — DECLARES_METHOD → LSKafkaLoggingComponent.DynamicScriptComponent._onAvatarReady (Runtime class dictionary)
- LSKafkaLoggingComponent.DynamicScriptComponent — DECLARES_METHOD → LSKafkaLoggingComponent.DynamicScriptComponent.onDestroy (Runtime class dictionary)
- LSKafkaLoggingComponent.DynamicScriptComponent — DECLARES_METHOD → LSKafkaLoggingComponent.DynamicScriptComponent.onLeaveWorld (Runtime class dictionary)
- LSKafkaLoggingComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSKafkaLoggingComponent.DynamicScriptComponent._isAvatarReady (Runtime property descriptor)
- LSKafkaLoggingComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSKafkaLoggingComponent.DynamicScriptComponent._isValid (Runtime property descriptor)
- LSKafkaLoggingComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSKafkaLoggingComponent.DynamicScriptComponent.keyName (Runtime property descriptor)
- LSKafkaLoggingComponent.DynamicScriptComponent — DECLARES_PROPERTY → LSKafkaLoggingComponent.DynamicScriptComponent.spaceID (Runtime property descriptor)
- LSKafkaLoggingComponent.DynamicScriptComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- LSKafkaLoggingComponent.LSKafkaLoggingComponent — INHERITS → script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:33:56Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
