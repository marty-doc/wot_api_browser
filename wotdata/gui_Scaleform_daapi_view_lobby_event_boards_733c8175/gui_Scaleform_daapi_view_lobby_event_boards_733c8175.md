# gui.Scaleform.daapi.view.lobby.event_boards runtime API

- Module: gui.Scaleform.daapi.view.lobby.event_boards
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:31:04Z
- Symbols: 31
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.event_boards

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ComponentSettings", 
    "EVENTBOARDS_ALIASES", 
    "EVENT_BUS_SCOPE", 
    "EventBoardsPackageBusinessHandler", 
    "GroupedViewSettings", 
    "PackageBusinessHandler", 
    "ScopeTemplates", 
    "VIEW_ALIAS", 
    "ViewSettings", 
    "WindowLayer", 
    "absolute_import", 
    "app_settings", 
    "browser_in_view_component", 
    "event_boards_award_group", 
    "event_boards_awards_overlay", 
    "event_boards_battle_overlay", 
    "event_boards_browser_overlay", 
    "event_boards_details_container_view", 
    "event_boards_filter_popover", 
    "event_boards_filter_vehicles_popover", 
    "event_boards_maintenance", 
    "event_boards_pagination", 
    "event_boards_table_view", 
    "event_boards_vehicles_overlay", 
    "event_boards_vos", 
    "event_helpers", 
    "event_summary", 
    "formaters", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.ComponentSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.EVENTBOARDS_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "AWARD_STRIPE_RENDERER", 
    "BASE_PLAYER_AWARD_RENDERER", 
    "BASE_PLAYER_BATTLE_RENDERER", 
    "EVENTBOARDS_AWARD_RENDERER_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_ALIAS", 
    "EVENTBOARDS_DETAILS_AWARDS_LINKAGE", 
    "EVENTBOARDS_DETAILS_AWARDS_VIEW", 
    "EVENTBOARDS_DETAILS_BATTLE_ALIAS", 
    "EVENTBOARDS_DETAILS_BATTLE_LINKAGE", 
    "EVENTBOARDS_DETAILS_BATTLE_VIEW", 
    "EVENTBOARDS_DETAILS_BROWSER_ALIAS", 
    "EVENTBOARDS_DETAILS_BROWSER_LINKAGE", 
    "EVENTBOARDS_DETAILS_BROWSER_VIEW", 
    "EVENTBOARDS_DETAILS_CONTAINER_VIEW", 
    "EVENTBOARDS_DETAILS_VEHICLES_ALIAS", 
    "EVENTBOARDS_DETAILS_VEHICLES_LINKAGE", 
    "EVENTBOARDS_DETAILS_VEHICLES_VIEW", 
    "RESULT_FILTER_POPOVER_ALIAS", 
    "RESULT_FILTER_POPOVER_VEHICLES_ALIAS", 
    "TOP_PLAYER_AWARD_RENDERER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.EVENT_BUS_SCOPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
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

### gui.Scaleform.daapi.view.lobby.event_boards.EventBoardsPackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getDAAPIObject", 
    "replaceSettings", 
    "toImmutableSettings"
  ], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/__init__.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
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

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "layer"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "layer", 
      "name"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 80, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "alias", 
      "name", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "alias", 
      "parent"
    ], 
    "code_flags": 16463, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "app"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/package_layout.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.VIEW_ALIAS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 232, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.GroupedViewSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.event_boards.WindowLayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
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

### gui.Scaleform.daapi.view.lobby.event_boards.getBusinessHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/__init__.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.getContextMenuHandlers

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/__init__.py", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.event_boards.getViewSettings

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/event_boards/__init__.py", 
    "first_line": 16, 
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

- gui.Scaleform.daapi.view.lobby.event_boards.ComponentSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.EVENTBOARDS_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.EventBoardsPackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.event_boards.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.browser_in_view_component (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_award_group (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_awards_overlay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_battle_overlay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_browser_overlay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_details_container_view (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_filter_vehicles_popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_maintenance (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_pagination (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_table_view (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vehicles_overlay (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_boards_vos (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_helpers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.event_summary (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards.formaters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.event_boards — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:31:04Z | runtime_introspection | Read-only REPL inventory: 31 symbols and 45 relationships.
