# battle_royale.gui.game_control.awards_controller runtime API

- Module: battle_royale.gui.game_control.awards_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:49:09Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### battle_royale.gui.game_control.awards_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "BRProgressionStageHandler", 
    "ISystemMessages", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "_getMessage", 
    "absolute_import", 
    "dependency", 
    "showAwardsView"
  ]
}

### battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_BRProgressionStageHandler__systemMessages", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/awards_controller.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.awards_controller.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.game_control.awards_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 7, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.awards_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 4, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.awards_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages"
}

### battle_royale.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 79, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### battle_royale.gui.game_control.awards_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ISystemMessages", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "type", 
      "priority", 
      "messageData", 
      "savedData"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/system_messages.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.awards_controller.ServiceChannelHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_needToShowAward", 
    "eventsCache", 
    "fini", 
    "init"
  ], 
  "bases": [
    "gui.game_control.AwardController.AwardHandler"
  ]
}

### battle_royale.gui.game_control.awards_controller.ServiceChannelHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ServiceChannelHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AwardController.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.awards_controller.ServiceChannelHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ServiceChannelHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AwardController.py", 
    "first_line": 420, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.awards_controller.ServiceChannelHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.game_control.awards_controller.ServiceChannelHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AwardController.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.awards_controller._getMessage

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "battle_royale/scripts/client/battle_royale/gui/game_control/awards_controller.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### battle_royale.gui.game_control.awards_controller.showAwardsView

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler — DECLARES_METHOD → battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler._showAward (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.BRProgressionStageHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- battle_royale.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → battle_royale.gui.game_control.awards_controller.ISystemMessages.destroy (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → battle_royale.gui.game_control.awards_controller.ISystemMessages.init (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → battle_royale.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → battle_royale.gui.game_control.awards_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ISystemMessages — DECLARES_PROPERTY → battle_royale.gui.game_control.awards_controller.ISystemMessages.proto (Runtime property descriptor)
- battle_royale.gui.game_control.awards_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.game_control.awards_controller.ServiceChannelHandler — DECLARES_METHOD → battle_royale.gui.game_control.awards_controller.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ServiceChannelHandler — DECLARES_METHOD → battle_royale.gui.game_control.awards_controller.ServiceChannelHandler.fini (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ServiceChannelHandler — DECLARES_METHOD → battle_royale.gui.game_control.awards_controller.ServiceChannelHandler.init (Runtime class dictionary)
- battle_royale.gui.game_control.awards_controller.ServiceChannelHandler — INHERITS → gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- battle_royale.gui.game_control.awards_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:49:09Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 13 relationships.
