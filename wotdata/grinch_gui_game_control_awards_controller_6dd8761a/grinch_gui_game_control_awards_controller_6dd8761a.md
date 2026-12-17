# grinch.gui.game_control.awards_controller runtime API

- Module: grinch.gui.game_control.awards_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:09Z
- Symbols: 26
- Resources: 0

## Runtime symbols

### grinch.gui.game_control.awards_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "GrinchPunishWindowHandler", 
    "GrinchRewardsHandler", 
    "ISystemMessages", 
    "MultiTypeServiceChannelHandler", 
    "PunishWindowHandler", 
    "SCH_CLIENT_MSG_TYPE", 
    "SYS_MESSAGE_TYPE", 
    "_getMessage", 
    "absolute_import", 
    "dependency", 
    "isGrinchRandom", 
    "isGrinchWeekendQuestID", 
    "isSpecialQuestQuest"
  ]
}

### grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler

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

### grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler.channelType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler"
}

### grinch.gui.game_control.awards_controller.GrinchRewardsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_CLIENT_MSG_TYPE", 
    "_GrinchRewardsHandler__systemMessages", 
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.MultiTypeServiceChannelHandler"
  ]
}

### grinch.gui.game_control.awards_controller.GrinchRewardsHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.GrinchRewardsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/game_control/awards_controller.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.awards_controller.GrinchRewardsHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.GrinchRewardsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/game_control/awards_controller.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.awards_controller.ISystemMessages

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

### grinch.gui.game_control.awards_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages", 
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

### grinch.gui.game_control.awards_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages", 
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

### grinch.gui.game_control.awards_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages"
}

### grinch.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages", 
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

### grinch.gui.game_control.awards_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.ISystemMessages", 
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

### grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AwardController.py", 
    "first_line": 441, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/game_control/AwardController.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.awards_controller.PunishWindowHandler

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

### grinch.gui.game_control.awards_controller.PunishWindowHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler", 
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

### grinch.gui.game_control.awards_controller.PunishWindowHandler._showBanWindow

- Kind: method
- Signature: (self, arenaTypeID, arenaTimeStr, banDurationStr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler", 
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

### grinch.gui.game_control.awards_controller.PunishWindowHandler._showPenaltyWindow

- Kind: method
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler", 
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

### grinch.gui.game_control.awards_controller.PunishWindowHandler._showWarningWindow

- Kind: method
- Signature: (self, arenaTypeID, arenaTimeStr, punishmentReason, isAFKPenalty)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler", 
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

### grinch.gui.game_control.awards_controller.PunishWindowHandler.channelType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.game_control.awards_controller.PunishWindowHandler"
}

### grinch.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### grinch.gui.game_control.awards_controller._getMessage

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
    "filename": "grinch/scripts/client/grinch/gui/game_control/awards_controller.py", 
    "first_line": 18, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.awards_controller.isGrinchRandom

- Kind: function
- Signature: (token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.awards_controller.isGrinchWeekendQuestID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "questID", 
      "neededRole"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.game_control.awards_controller.isSpecialQuestQuest

- Kind: function
- Signature: (questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "questID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch_progression/scripts/client/grinch_progression/gui/impl/lobby/views/quests_helper.py", 
    "first_line": 70, 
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

- grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler — DECLARES_PROPERTY → grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler.channelType (Runtime property descriptor)
- grinch.gui.game_control.awards_controller.GrinchPunishWindowHandler — INHERITS → gui.game_control.AwardController.PunishWindowHandler (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.GrinchRewardsHandler — DECLARES_METHOD → grinch.gui.game_control.awards_controller.GrinchRewardsHandler._needToShowAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.GrinchRewardsHandler — DECLARES_METHOD → grinch.gui.game_control.awards_controller.GrinchRewardsHandler._showAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.GrinchRewardsHandler — INHERITS → gui.game_control.AwardController.MultiTypeServiceChannelHandler (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → grinch.gui.game_control.awards_controller.ISystemMessages.destroy (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → grinch.gui.game_control.awards_controller.ISystemMessages.init (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → grinch.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → grinch.gui.game_control.awards_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.ISystemMessages — DECLARES_PROPERTY → grinch.gui.game_control.awards_controller.ISystemMessages.proto (Runtime property descriptor)
- grinch.gui.game_control.awards_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler — DECLARES_METHOD → grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler._needToShowAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler — DECLARES_METHOD → grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler._showAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.MultiTypeServiceChannelHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.PunishWindowHandler — DECLARES_METHOD → grinch.gui.game_control.awards_controller.PunishWindowHandler._showAward (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.PunishWindowHandler — DECLARES_METHOD → grinch.gui.game_control.awards_controller.PunishWindowHandler._showBanWindow (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.PunishWindowHandler — DECLARES_METHOD → grinch.gui.game_control.awards_controller.PunishWindowHandler._showPenaltyWindow (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.PunishWindowHandler — DECLARES_METHOD → grinch.gui.game_control.awards_controller.PunishWindowHandler._showWarningWindow (Runtime class dictionary)
- grinch.gui.game_control.awards_controller.PunishWindowHandler — DECLARES_PROPERTY → grinch.gui.game_control.awards_controller.PunishWindowHandler.channelType (Runtime property descriptor)
- grinch.gui.game_control.awards_controller.PunishWindowHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- grinch.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- grinch.gui.game_control.awards_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:09Z | runtime_introspection | Read-only REPL inventory: 26 symbols and 23 relationships.
