# fun_random.gui.game_control runtime API

- Module: fun_random.gui.game_control
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:17:56Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### fun_random.gui.game_control

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "FunProgressionQuestsHandler", 
    "FunRandomLootBoxAutoOpenHandler", 
    "absolute_import", 
    "awards_controller", 
    "fun_random_controller", 
    "registerAwardControllerHandler", 
    "registerFunRandomAwardControllers"
  ]
}

### fun_random.gui.game_control.FunProgressionQuestsHandler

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

### fun_random.gui.game_control.FunProgressionQuestsHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.FunProgressionQuestsHandler"
}

### fun_random.gui.game_control.FunProgressionQuestsHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.FunProgressionQuestsHandler"
}

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler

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

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted

- Kind: method
- Signature: (self, *_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler"
}

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__showAward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler"
}

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler"
}

### fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler"
}

### fun_random.gui.game_control.registerAwardControllerHandler

- Kind: function
- Signature: (handler)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.game_control.registerFunRandomAwardControllers

- Kind: function
- Signature: ()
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

- fun_random.gui.game_control.FunProgressionQuestsHandler — DECLARES_METHOD → fun_random.gui.game_control.FunProgressionQuestsHandler._needToShowAward (Runtime class dictionary)
- fun_random.gui.game_control.FunProgressionQuestsHandler — DECLARES_METHOD → fun_random.gui.game_control.FunProgressionQuestsHandler._showAward (Runtime class dictionary)
- fun_random.gui.game_control.FunProgressionQuestsHandler — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.game_control.FunProgressionQuestsHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler — DECLARES_METHOD → fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__onItemCacheSyncCompleted (Runtime class dictionary)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler — DECLARES_METHOD → fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._FunRandomLootBoxAutoOpenHandler__showAward (Runtime class dictionary)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler — DECLARES_METHOD → fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler._showAward (Runtime class dictionary)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler — DECLARES_METHOD → fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler.fini (Runtime class dictionary)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler — INHERITS → fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.game_control.FunRandomLootBoxAutoOpenHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- fun_random.gui.game_control — IMPORTS → fun_random.gui.game_control.awards_controller (Runtime module namespace reference)
- fun_random.gui.game_control — IMPORTS → fun_random.gui.game_control.fun_random_controller (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:10Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 12 relationships.
