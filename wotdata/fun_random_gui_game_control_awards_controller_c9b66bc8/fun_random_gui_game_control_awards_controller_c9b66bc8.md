# fun_random.gui.game_control.awards_controller runtime API

- Module: fun_random.gui.game_control.awards_controller
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:56Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### fun_random.gui.game_control.awards_controller

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "FEP_CATEGORY", 
    "FunProgressionQuestsHandler", 
    "FunProgressionWatcher", 
    "FunRandomLootBoxAutoOpenHandler", 
    "FunRandomLootBoxTypes", 
    "ISystemMessages", 
    "SCH_CLIENT_MSG_TYPE", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "_getMessage", 
    "absolute_import", 
    "dependency", 
    "getMergedCompensatedBonuses", 
    "showFunRandomLootBoxAwardWindow", 
    "viewitems"
  ]
}

### fun_random.gui.game_control.awards_controller.FEP_CATEGORY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_CLIENT_MSG_TYPE", 
    "_FunProgressionQuestsHandler__systemMessages", 
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler"
}

### fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler"
}

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher.getActiveProgression

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionWatcher"
}

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher.showActiveProgressionPage

- Kind: method
- Signature: (progressionWatcher, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionWatcher"
}

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher.startProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionWatcher"
}

### fun_random.gui.game_control.awards_controller.FunProgressionWatcher.stopProgressionListening

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunProgressionWatcher"
}

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted", 
    "_FunRandomLootBoxAutoOpenHandler__showAward", 
    "_FunRandomLootBoxAutoOpenHandler__systemMessages", 
    "_showAward", 
    "fini"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler"
}

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__showAward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler"
}

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler"
}

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler"
}

### fun_random.gui.game_control.awards_controller.FunRandomLootBoxTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "EPIC", 
    "LEGENDARY", 
    "ORDERED", 
    "ORDINARY", 
    "RARE", 
    "UNUSUAL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.game_control.awards_controller.ISystemMessages

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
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

### fun_random.gui.game_control.awards_controller.ISystemMessages.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

### fun_random.gui.game_control.awards_controller.ISystemMessages.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

### fun_random.gui.game_control.awards_controller.ISystemMessages.proto

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

### fun_random.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage

- Kind: method
- Signature: (self, key, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

### fun_random.gui.game_control.awards_controller.ISystemMessages.pushMessage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.ISystemMessages"
}

### fun_random.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "_extra_attrs"
  ], 
  "bases": [
    "messenger.m_constants.SCH_CLIENT_MSG_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

### fun_random.gui.game_control.awards_controller.ServiceChannelHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### fun_random.gui.game_control.awards_controller.ServiceChannelHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.ServiceChannelHandler"
}

### fun_random.gui.game_control.awards_controller.ServiceChannelHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.ServiceChannelHandler"
}

### fun_random.gui.game_control.awards_controller.ServiceChannelHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.awards_controller.ServiceChannelHandler"
}

### fun_random.gui.game_control.awards_controller._getMessage

- Kind: function
- Signature: (ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.game_control.awards_controller.getMergedCompensatedBonuses

- Kind: function
- Signature: (rewardsDicts)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.game_control.awards_controller.showFunRandomLootBoxAwardWindow

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.game_control.awards_controller.viewitems

- Kind: function
- Signature: (obj, **kwargs)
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

- fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler._needToShowAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler._showAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunProgressionQuestsHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunProgressionWatcher — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__showAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler._showAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler.fini (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxAutoOpenHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.FunRandomLootBoxTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.ISystemMessages.destroy (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.ISystemMessages.init (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ISystemMessages — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ISystemMessages — DECLARES_PROPERTY → fun_random.gui.game_control.awards_controller.ISystemMessages.proto (Runtime property descriptor)
- fun_random.gui.game_control.awards_controller.ISystemMessages — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.SCH_CLIENT_MSG_TYPE — INHERITS → messenger.m_constants.SCH_CLIENT_MSG_TYPE (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller.ServiceChannelHandler — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ServiceChannelHandler — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.ServiceChannelHandler.fini (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ServiceChannelHandler — DECLARES_METHOD → fun_random.gui.game_control.awards_controller.ServiceChannelHandler.init (Runtime class dictionary)
- fun_random.gui.game_control.awards_controller.ServiceChannelHandler — INHERITS → gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- fun_random.gui.game_control.awards_controller — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:10Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 29 relationships.
