# comp7_light.gui.game_control.award_controller runtime API

- Module: comp7_light.gui.game_control.award_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T11:58:49Z
- Symbols: 25
- Resources: 0

## Runtime symbols

### comp7_light.gui.game_control.award_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "Comp7LightProgressionStageHandler", 
    "Comp7LightPunishWindowHandler", 
    "ISystemMessages", 
    "PunishWindowHandler", 
    "SCH_CLIENT_MSG_TYPE", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "absolute_import", 
    "dependency", 
    "showBattleQuestAwardsWindow"
  ]
}

### comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_CLIENT_MSG_TYPE", 
    "_Comp7LightProgressionStageHandler__systemMessages", 
    "_getMessage", 
    "_showAward", 
    "_showMessages"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._getMessage

- Kind: method
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/award_controller.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/award_controller.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._showMessages

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/game_control/award_controller.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.PunishWindowHandler"
  ]
}

### comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler.channelType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler"
}

### comp7_light.gui.game_control.award_controller.ISystemMessages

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

### comp7_light.gui.game_control.award_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages", 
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

### comp7_light.gui.game_control.award_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages", 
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

### comp7_light.gui.game_control.award_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages"
}

### comp7_light.gui.game_control.award_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages", 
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

### comp7_light.gui.game_control.award_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.ISystemMessages", 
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

### comp7_light.gui.game_control.award_controller.PunishWindowHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PunishWindowHandler__notificationMgr", 
    "_showAward", 
    "_showBanWindow", 
    "_showPenaltyWindow", 
    "_showWarningWindow", 
    "channelType"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### comp7_light.gui.game_control.award_controller.PunishWindowHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AwardController.py", 
    "first_line": 486, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.award_controller.PunishWindowHandler._showBanWindow

- Kind: method
- Signature: (self, arenaTypeID, arenaTimeStr, banDurationStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "arenaTimeStr", 
      "banDurationStr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AwardController.py", 
    "first_line": 520, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.award_controller.PunishWindowHandler._showPenaltyWindow

- Kind: method
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "arenaTimeStr", 
      "punishmentReason", 
      "isAFKPenalty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AwardController.py", 
    "first_line": 523, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.award_controller.PunishWindowHandler._showWarningWindow

- Kind: method
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "arenaTypeID", 
      "arenaTimeStr", 
      "punishmentReason", 
      "isAFKPenalty"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AwardController.py", 
    "first_line": 526, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### comp7_light.gui.game_control.award_controller.PunishWindowHandler.channelType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.game_control.award_controller.PunishWindowHandler"
}

### comp7_light.gui.game_control.award_controller.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.game_control.award_controller.ServiceChannelHandler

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

### comp7_light.gui.game_control.award_controller.ServiceChannelHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.ServiceChannelHandler", 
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

### comp7_light.gui.game_control.award_controller.ServiceChannelHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.ServiceChannelHandler", 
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

### comp7_light.gui.game_control.award_controller.ServiceChannelHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "comp7_light.gui.game_control.award_controller.ServiceChannelHandler", 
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

### comp7_light.gui.game_control.award_controller.showBattleQuestAwardsWindow

- Kind: function
- Signature: (stage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "stage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "comp7_light/scripts/client/comp7_light/gui/shared/event_dispatcher.py", 
    "first_line": 54, 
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

- comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._getMessage (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._showAward (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler._showMessages (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.Comp7LightProgressionStageHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler — DECLARES_PROPERTY → comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler.channelType (Runtime property descriptor)
- comp7_light.gui.game_control.award_controller.Comp7LightPunishWindowHandler — INHERITS → gui.game_control.AwardController.PunishWindowHandler (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.ISystemMessages — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.ISystemMessages.destroy (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ISystemMessages — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.ISystemMessages.init (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ISystemMessages — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ISystemMessages — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ISystemMessages — DECLARES_PROPERTY → comp7_light.gui.game_control.award_controller.ISystemMessages.proto (Runtime property descriptor)
- comp7_light.gui.game_control.award_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.PunishWindowHandler._showAward (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.PunishWindowHandler._showBanWindow (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.PunishWindowHandler._showPenaltyWindow (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.PunishWindowHandler._showWarningWindow (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler — DECLARES_PROPERTY → comp7_light.gui.game_control.award_controller.PunishWindowHandler.channelType (Runtime property descriptor)
- comp7_light.gui.game_control.award_controller.PunishWindowHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller.ServiceChannelHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ServiceChannelHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.ServiceChannelHandler.fini (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ServiceChannelHandler — DECLARES_METHOD → comp7_light.gui.game_control.award_controller.ServiceChannelHandler.init (Runtime class dictionary)
- comp7_light.gui.game_control.award_controller.ServiceChannelHandler — INHERITS → gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- comp7_light.gui.game_control.award_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T11:58:49Z | runtime_introspection | Read-only REPL inventory: 25 symbols and 25 relationships.
