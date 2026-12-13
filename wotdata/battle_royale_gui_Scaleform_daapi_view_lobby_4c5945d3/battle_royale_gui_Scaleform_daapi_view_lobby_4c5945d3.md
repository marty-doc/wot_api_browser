# battle_royale.gui.Scaleform.daapi.view.lobby runtime API

- Module: battle_royale.gui.Scaleform.daapi.view.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:14:56Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### battle_royale.gui.Scaleform.daapi.view.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 33, 
  "attribute_names": [
    "APP_NAME_SPACE", 
    "BATTLEROYALE_ALIASES", 
    "BRBattleResultContextMenu", 
    "BRVehicleContextMenuHandler", 
    "BattleRoyalePackageBusinessHandler", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "ComponentSettings", 
    "EVENT_BUS_SCOPE", 
    "HANGAR_ALIASES", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "battle_queue_provider", 
    "battle_royale_browser_view", 
    "battle_royale_prime_time", 
    "battle_royale_sounds", 
    "footer", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "hangar", 
    "hangar_constants", 
    "hangar_vehicle_info_view", 
    "header"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.APP_NAME_SPACE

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

### battle_royale.gui.Scaleform.daapi.view.lobby.BATTLEROYALE_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE_BROWSER_VIEW", 
    "BATTLE_ROYALE_PRIME_TIME", 
    "BR_BATTLE_RESULTS", 
    "BR_HANGAR_VIEW", 
    "BR_PROGRESSION", 
    "BR_TOURNAMENT_BATTLE_QUEUE", 
    "HANGAR_VEH_INFO_VIEW", 
    "VEH_MODULES_CONFIGURATOR_CMP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_BRBattleResultContextMenu__isEnabledInRoaming", 
    "_BRBattleResultContextMenu__lobbyContext", 
    "_generateOptions", 
    "addToFriend", 
    "addToIgnored", 
    "copyToClipBoard", 
    "createBRSquad", 
    "createPrivetChannel", 
    "proto", 
    "removeFromFriends", 
    "removeFromIgnored", 
    "showUserInfo", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu._BRBattleResultContextMenu__isEnabledInRoaming

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.addToFriend

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.addToIgnored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.copyToClipBoard

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.createBRSquad

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.createPrivetChannel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.removeFromFriends

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.removeFromIgnored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.showUserInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_clearFlashValues", 
    "_generateOptions", 
    "_initFlashValues", 
    "getVehCD", 
    "getVehInvID", 
    "prbDispatcher", 
    "showVehicleStats"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler._clearFlashValues

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler._generateOptions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler._initFlashValues

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler.getVehCD

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler.getVehInvID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler.prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler.showVehicleStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.BattleRoyalePackageBusinessHandler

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

### battle_royale.gui.Scaleform.daapi.view.lobby.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### battle_royale.gui.Scaleform.daapi.view.lobby.ComponentSettings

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

### battle_royale.gui.Scaleform.daapi.view.lobby.EVENT_BUS_SCOPE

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

### battle_royale.gui.Scaleform.daapi.view.lobby.HANGAR_ALIASES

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

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler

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

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler"
}

### battle_royale.gui.Scaleform.daapi.view.lobby.ViewSettings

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

### battle_royale.gui.Scaleform.daapi.view.lobby.WindowLayer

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

### battle_royale.gui.Scaleform.daapi.view.lobby.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.Scaleform.daapi.view.lobby.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### battle_royale.gui.Scaleform.daapi.view.lobby.getViewSettings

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

- battle_royale.gui.Scaleform.daapi.view.lobby.APP_NAME_SPACE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.BATTLEROYALE_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu._BRBattleResultContextMenu__isEnabledInRoaming (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu._generateOptions (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.addToFriend (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.addToIgnored (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.copyToClipBoard (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.createBRSquad (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.createPrivetChannel (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.removeFromFriends (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.removeFromIgnored (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu.showUserInfo (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRBattleResultContextMenu — INHERITS → gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler._clearFlashValues (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler._generateOptions (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler._initFlashValues (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler.getVehCD (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler.getVehInvID (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler.showVehicleStats (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler — DECLARES_PROPERTY → battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler.prbDispatcher (Runtime property descriptor)
- battle_royale.gui.Scaleform.daapi.view.lobby.BRVehicleContextMenuHandler — INHERITS → gui.Scaleform.daapi.view.lobby.hangar.hangar_cm_handlers.SimpleVehicleCMHandler (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.BattleRoyalePackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.ComponentSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- battle_royale.gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → battle_royale.gui.Scaleform.daapi.view.lobby.battle_queue_provider (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_browser_view (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_prime_time (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → battle_royale.gui.Scaleform.daapi.view.lobby.battle_royale_sounds (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → battle_royale.gui.Scaleform.daapi.view.lobby.footer (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → battle_royale.gui.Scaleform.daapi.view.lobby.hangar (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_constants (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → battle_royale.gui.Scaleform.daapi.view.lobby.hangar_vehicle_info_view (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → battle_royale.gui.Scaleform.daapi.view.lobby.header (Runtime module namespace reference)
- battle_royale.gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:38:11Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 54 relationships.
