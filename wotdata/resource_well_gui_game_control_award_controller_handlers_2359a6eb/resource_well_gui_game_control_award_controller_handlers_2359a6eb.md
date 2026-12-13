# resource_well.gui.game_control.award_controller_handlers runtime API

- Module: resource_well.gui.game_control.award_controller_handlers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:35:38Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### resource_well.gui.game_control.award_controller_handlers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "ResourceWellRewardHandler", 
    "SYS_MESSAGE_TYPE", 
    "ServiceChannelHandler", 
    "_logger", 
    "absolute_import", 
    "logging", 
    "showResourceWellAwardWindow"
  ]
}

### resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_needToShowAward", 
    "_showAward"
  ], 
  "bases": [
    "gui.game_control.AwardController.ServiceChannelHandler"
  ]
}

### resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler"
}

### resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler._showAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler"
}

### resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler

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

### resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler._needToShowAward

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler"
}

### resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler"
}

### resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler"
}

### resource_well.gui.game_control.award_controller_handlers._logger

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

### resource_well.gui.game_control.award_controller_handlers.showResourceWellAwardWindow

- Kind: function
- Signature: (*args, **kwargs)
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

- resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler — DECLARES_METHOD → resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler._needToShowAward (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler — DECLARES_METHOD → resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler._showAward (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers.ResourceWellRewardHandler — INHERITS → gui.game_control.AwardController.ServiceChannelHandler (Runtime class __bases__)
- resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler — DECLARES_METHOD → resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler._needToShowAward (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler — DECLARES_METHOD → resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler.fini (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler — DECLARES_METHOD → resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler.init (Runtime class dictionary)
- resource_well.gui.game_control.award_controller_handlers.ServiceChannelHandler — INHERITS → gui.game_control.AwardController.AwardHandler (Runtime class __bases__)
- resource_well.gui.game_control.award_controller_handlers — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- resource_well.gui.game_control.award_controller_handlers — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:35:38Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 9 relationships.
