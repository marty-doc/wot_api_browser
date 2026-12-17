# AvatarFairplayMessageComponent runtime API

- Module: AvatarFairplayMessageComponent
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:47:49Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### AvatarFairplayMessageComponent

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "AFK_WARNING_MESSAGE_SOUND", 
    "AvatarFairplayMessageComponent", 
    "ClientActionTemplateMessage", 
    "DynamicScriptComponent", 
    "SoundGroups", 
    "_logger", 
    "absolute_import", 
    "g_messengerEvents", 
    "logging", 
    "showAFKWarningInWindowsBar"
  ]
}

### AvatarFairplayMessageComponent.ACTION_MESSAGE_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### AvatarFairplayMessageComponent.AFK_WARNING_MESSAGE_SOUND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### AvatarFairplayMessageComponent.AvatarFairplayMessageComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "showWarningMessage"
  ], 
  "bases": [
    "BigWorld.DynamicScriptComponent"
  ]
}

### AvatarFairplayMessageComponent.AvatarFairplayMessageComponent.showWarningMessage

- Kind: method
- Signature: (self, templateKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarFairplayMessageComponent.AvatarFairplayMessageComponent", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "templateKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/AvatarFairplayMessageComponent.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarFairplayMessageComponent.ClientActionTemplateMessage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "getTemplateKey"
  ], 
  "bases": [
    "messenger.proto.shared_messages.ClientActionMessage"
  ]
}

### AvatarFairplayMessageComponent.ClientActionTemplateMessage.getTemplateKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "AvatarFairplayMessageComponent.ClientActionTemplateMessage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/messenger/proto/shared_messages.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### AvatarFairplayMessageComponent.DynamicScriptComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "cell", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.PyDynamicComponent"
  ]
}

### AvatarFairplayMessageComponent._logger

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### AvatarFairplayMessageComponent.showAFKWarningInWindowsBar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/__init__.py", 
    "first_line": 511, 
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

- AvatarFairplayMessageComponent.ACTION_MESSAGE_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- AvatarFairplayMessageComponent.AvatarFairplayMessageComponent — DECLARES_METHOD → AvatarFairplayMessageComponent.AvatarFairplayMessageComponent.showWarningMessage (Runtime class dictionary)
- AvatarFairplayMessageComponent.AvatarFairplayMessageComponent — INHERITS → BigWorld.DynamicScriptComponent (Runtime class __bases__)
- AvatarFairplayMessageComponent.ClientActionTemplateMessage — DECLARES_METHOD → AvatarFairplayMessageComponent.ClientActionTemplateMessage.getTemplateKey (Runtime class dictionary)
- AvatarFairplayMessageComponent.ClientActionTemplateMessage — INHERITS → messenger.proto.shared_messages.ClientActionMessage (Runtime class __bases__)
- AvatarFairplayMessageComponent.DynamicScriptComponent — INHERITS → __builtin__.PyDynamicComponent (Runtime class __bases__)
- AvatarFairplayMessageComponent — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- AvatarFairplayMessageComponent — IMPORTS → SoundGroups (Runtime module namespace reference)
- AvatarFairplayMessageComponent — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:47:49Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
