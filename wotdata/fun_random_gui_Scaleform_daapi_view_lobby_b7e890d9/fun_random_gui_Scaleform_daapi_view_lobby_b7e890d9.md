# fun_random.gui.Scaleform.daapi.view.lobby runtime API

- Module: fun_random.gui.Scaleform.daapi.view.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:18:12Z
- Symbols: 28
- Resources: 0

## Runtime symbols

### fun_random.gui.Scaleform.daapi.view.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "EVENT_BUS_SCOPE", 
    "FUNRANDOM_ALIASES", 
    "FunRandomLobbyBusinessHandler", 
    "HANGAR_ALIASES", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "battle_queue", 
    "feature", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getStateMachineRegistrators", 
    "getViewSettings", 
    "header", 
    "server_events", 
    "states"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.APP_NAME_SPACE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "RANGE", 
    "SF_BATTLE", 
    "SF_LOBBY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.FUNRANDOM_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "FUN_POST_BATTLE_RESULTS", 
    "FUN_PROGRESSION", 
    "FUN_RANDOM_ENTRY_POINT", 
    "FUN_RANDOM_HANGAR", 
    "FUN_RANDOM_PRIME_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.FunRandomLobbyBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 56, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_PackageBusinessHandler__counter", 
    "_PackageBusinessHandler__getContainer", 
    "_PackageBusinessHandler__loadViewHandler", 
    "_app", 
    "_appNS", 
    "_listeners", 
    "_scope", 
    "bringViewToFront", 
    "findViewByAlias", 
    "findViewByName", 
    "fini", 
    "getAppNS", 
    "getScope", 
    "init", 
    "loadView", 
    "loadViewByCtxEvent", 
    "loadViewBySharedEvent", 
    "loadViewWithDefName", 
    "loadViewWithGenName", 
    "setApp"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### fun_random.gui.Scaleform.daapi.view.lobby.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### fun_random.gui.Scaleform.daapi.view.lobby.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.getStateMachineRegistrators

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### fun_random.gui.Scaleform.daapi.view.lobby.getViewSettings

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

- fun_random.gui.Scaleform.daapi.view.lobby.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.FUNRANDOM_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.FunRandomLobbyBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- fun_random.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.Scaleform.daapi.view.lobby — IMPORTS → fun_random.gui.Scaleform.daapi.view.lobby.battle_queue (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.lobby — IMPORTS → fun_random.gui.Scaleform.daapi.view.lobby.feature (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.lobby — IMPORTS → fun_random.gui.Scaleform.daapi.view.lobby.header (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.lobby — IMPORTS → fun_random.gui.Scaleform.daapi.view.lobby.server_events (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.lobby — IMPORTS → fun_random.gui.Scaleform.daapi.view.lobby.states (Runtime module namespace reference)
- fun_random.gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:41:30Z | runtime_introspection | Read-only REPL inventory: 28 symbols and 29 relationships.
