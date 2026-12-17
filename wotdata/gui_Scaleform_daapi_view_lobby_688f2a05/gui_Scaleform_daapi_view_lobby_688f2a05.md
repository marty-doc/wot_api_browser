# gui.Scaleform.daapi.view.lobby runtime API

- Module: gui.Scaleform.daapi.view.lobby
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:30:00Z
- Symbols: 92
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 97, 
  "attribute_names": [
    "AwardWindow", 
    "BadgesPage", 
    "BoosterInfoWindow", 
    "Browser", 
    "BrowserView", 
    "BrowserWindow", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "ClanSupplyInfoView", 
    "ComponentSettings", 
    "ContainerSettings", 
    "DemonstratorWindow", 
    "EVENT_BUS_SCOPE", 
    "GoodieInfoWindow", 
    "GroupedViewSettings", 
    "ImageView", 
    "LegalInfoWindow", 
    "LobbyDialogsHandler", 
    "LobbyMenu", 
    "LobbyPackageBusinessHandler", 
    "LobbySelectableView", 
    "LobbyView", 
    "MinimapGrid", 
    "MinimapLobby", 
    "ModuleInfoWindow", 
    "PackageBusinessHandler", 
    "PromoPremiumIgrWindow", 
    "ScopeTemplates", 
    "SendInvitesWindow", 
    "ServerStats", 
    "ShowDialogEvent", 
    "UseAwardSheetWindow", 
    "VIEW_ALIAS", 
    "VehicleInfoWindow", 
    "ViewSettings", 
    "WindowLayer", 
    "WotPlusInfoView", 
    "absolute_import", 
    "app_settings", 
    "award_window_base", 
    "battle_queue", 
    "boosters", 
    "clans", 
    "components", 
    "containers", 
    "crewOperations", 
    "customization", 
    "cyberSport", 
    "epicBattle", 
    "event_boards", 
    "exchange", 
    "formatters", 
    "fortifications", 
    "getBusinessHandlers", 
    "getContextMenuHandlers", 
    "getViewSettings", 
    "goodie_info_window", 
    "hangar", 
    "header", 
    "hof", 
    "image_view", 
    "lobby_constants", 
    "lobby_vehicle_marker_view", 
    "manual", 
    "mapbox", 
    "messengerBar", 
    "missions", 
    "notifications", 
    "popover", 
    "prb_windows", 
    "prime_time_servers_data_provider", 
    "prime_time_view_base", 
    "profile", 
    "rally", 
    "rankedBattles", 
    "referral_program", 
    "server_events", 
    "session_stats", 
    "shared", 
    "shop", 
    "storage", 
    "store", 
    "strongholds", 
    "tank_setup", 
    "techtree", 
    "telecom_rentals", 
    "trade_in", 
    "trainings", 
    "user_cm_handlers", 
    "user_missions", 
    "veh_post_progression", 
    "vehicle_compare", 
    "vehicle_obtain_windows", 
    "vehicle_preview", 
    "vehicle_selector_base", 
    "vehicle_sell_dialog", 
    "wgnc", 
    "wot_plus"
  ]
}

### gui.Scaleform.daapi.view.lobby.BoosterInfoWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_populate", 
    "goodiesCache", 
    "onCancelClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.BoosterInfoWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BoosterInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/BoosterInfoWindow.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BoosterInfoWindow.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BoosterInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/BoosterInfoWindow.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BoosterInfoWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BoosterInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/BoosterInfoWindow.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "_BROWSER_SOUND_SPACE", 
    "_BrowserView__configureBrowser", 
    "_BrowserView__getFromCtx", 
    "_BrowserView__initSoundSpace", 
    "_BrowserView__loadBrowser", 
    "_BrowserView__navigateTo", 
    "_BrowserView__onError", 
    "_BrowserView__onServerSettingChanged", 
    "_BrowserView__showBrowser", 
    "_BrowserView__updateSkipEscape", 
    "_dispose", 
    "_invalidate", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "browserCtrl", 
    "lobbyContext", 
    "onCloseBtnClick", 
    "onCloseView", 
    "onEscapePress", 
    "onFocusChange", 
    "updateCtx", 
    "viewSize"
  ], 
  "bases": [
    "gui.Scaleform.daapi.LobbySubView", 
    "gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__configureBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__getFromCtx

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "name", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__initSoundSpace

- Kind: method
- Signature: (cls, soundSpaceID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "soundSpaceID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__loadBrowser

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client_common/adisp.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__navigateTo

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "url"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__onError

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__onServerSettingChanged

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__showBrowser

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__updateSkipEscape

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._invalidate

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._onRegisterFlashComponent

- Kind: method
- Signature: (self, viewPy, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "viewPy", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView.onCloseBtnClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView.onCloseView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView.onEscapePress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView.onFocusChange

- Kind: method
- Signature: (self, hasFocus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "hasFocus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView.updateCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.BrowserView.viewSize

- Kind: method
- Signature: (self, width, height)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.BrowserView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "width", 
      "height"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/hangar/BrowserView.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.CONTEXT_MENU_HANDLER_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 60, 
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

### gui.Scaleform.daapi.view.lobby.ClanSupplyInfoView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.Scaleform.daapi.view.lobby.ComponentSettings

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

### gui.Scaleform.daapi.view.lobby.ContainerSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.ContainerSettings"
  ]
}

### gui.Scaleform.daapi.view.lobby.EVENT_BUS_SCOPE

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

### gui.Scaleform.daapi.view.lobby.GoodieInfoWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_populate", 
    "goodiesCache", 
    "onCancelClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.GoodieInfoWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.GoodieInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/goodie_info_window.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.GoodieInfoWindow.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.GoodieInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/goodie_info_window.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.GoodieInfoWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.GoodieInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/goodie_info_window.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.GroupedViewSettings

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

### gui.Scaleform.daapi.view.lobby.GroupedViewSettings.getDAAPIObject

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.GroupedViewSettings", 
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

### gui.Scaleform.daapi.view.lobby.GroupedViewSettings.replaceSettings

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.GroupedViewSettings", 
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

### gui.Scaleform.daapi.view.lobby.GroupedViewSettings.toImmutableSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.GroupedViewSettings", 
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

### gui.Scaleform.daapi.view.lobby.ImageView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_populate", 
    "onClose", 
    "setBgPath"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ImageViewMeta.ImageViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.ImageView._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ImageView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/image_view/image_view.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.ImageView.onClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ImageView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/image_view/image_view.py", 
    "first_line": 20, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.ImageView.setBgPath

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.ImageView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/image_view/image_view.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LegalInfoWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LegalInfoWindow__handleLIWindowHide", 
    "_dispose", 
    "_populate", 
    "getLegalInfo", 
    "onCancelClick", 
    "onWindowClose", 
    "startListening", 
    "stopListening"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.LegalInfoWindow._LegalInfoWindow__handleLIWindowHide

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 31, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LegalInfoWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LegalInfoWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LegalInfoWindow.getLegalInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LegalInfoWindow.onCancelClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 66, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LegalInfoWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 70, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LegalInfoWindow.startListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LegalInfoWindow.stopListening

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LegalInfoWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/login/LegalInfoWindow.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyDialogsHandler__checkBoxDialogHandler", 
    "_LobbyDialogsHandler__confirmModuleHandler", 
    "_LobbyDialogsHandler__iconDialogHandler", 
    "_LobbyDialogsHandler__iconPriceDialogHandler", 
    "_LobbyDialogsHandler__pmConfirmationDialogHandler", 
    "_LobbyDialogsHandler__showFreeXPInfoWindow", 
    "_LobbyDialogsHandler__systemMsgDialogHandler", 
    "_LobbyDialogsHandler__useAwardSheetDialogHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__checkBoxDialogHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 361, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__confirmModuleHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__iconDialogHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__iconPriceDialogHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__pmConfirmationDialogHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 367, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__showFreeXPInfoWindow

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__systemMsgDialogHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__useAwardSheetDialogHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 376, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.LobbyPackageBusinessHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_LobbyPackageBusinessHandler__moduleWindowHandler"
  ], 
  "bases": [
    "gui.Scaleform.framework.package_layout.PackageBusinessHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.LobbyPackageBusinessHandler._LobbyPackageBusinessHandler__moduleWindowHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.LobbyPackageBusinessHandler", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler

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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer

- Kind: method
- Signature: (self, layer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias

- Kind: method
- Signature: (self, layer, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName

- Kind: method
- Signature: (self, layer, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getScope

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadView

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.setApp

- Kind: method
- Signature: (self, app)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.PackageBusinessHandler", 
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

### gui.Scaleform.daapi.view.lobby.ShowDialogEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "SHOW_BUTTON_DLG", 
    "SHOW_CHECK_BOX_DIALOG", 
    "SHOW_CONFIRM_BOOSTER", 
    "SHOW_CONFIRM_C11N_BUY_DIALOG", 
    "SHOW_CONFIRM_C11N_SELL_DIALOG", 
    "SHOW_CONFIRM_MODULE", 
    "SHOW_CONFIRM_ORDER_DIALOG", 
    "SHOW_CYBER_SPORT_DIALOG", 
    "SHOW_EXCHANGE_DIALOG", 
    "SHOW_EXCHANGE_DIALOG_MODAL", 
    "SHOW_ICON_DIALOG", 
    "SHOW_ICON_PRICE_DIALOG", 
    "SHOW_PM_CONFIRMATION_DIALOG", 
    "SHOW_SIMPLE_DLG", 
    "SHOW_SYSTEM_MESSAGE_DIALOG", 
    "SHOW_USE_AWARD_SHEET_DIALOG"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "_populate", 
    "accept", 
    "cancel", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/missions_dialogs.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/missions_dialogs.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow.accept

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/missions_dialogs.py", 
    "first_line": 47, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow.cancel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/missions_dialogs.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow.onWindowClose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/daapi/view/dialogs/missions_dialogs.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.VIEW_ALIAS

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

### gui.Scaleform.daapi.view.lobby.ViewSettings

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

### gui.Scaleform.daapi.view.lobby.WindowLayer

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

### gui.Scaleform.daapi.view.lobby.WotPlusInfoView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.web_view.WebView"
  ]
}

### gui.Scaleform.daapi.view.lobby.getBusinessHandlers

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 285, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.getContextMenuHandlers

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.Scaleform.daapi.view.lobby.getViewSettings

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
    "filename": "scripts/client/gui/Scaleform/daapi/view/lobby/__init__.py", 
    "first_line": 35, 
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

- gui.Scaleform.daapi.view.lobby.BoosterInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BoosterInfoWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BoosterInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BoosterInfoWindow.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BoosterInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BoosterInfoWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BoosterInfoWindow — INHERITS → gui.Scaleform.daapi.view.meta.BoosterInfoMeta.BoosterInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__configureBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__getFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__initSoundSpace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__loadBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__navigateTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__onError (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__showBrowser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._BrowserView__updateSkipEscape (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView.onCloseBtnClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView.onCloseView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView.onEscapePress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView.onFocusChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView.updateCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.BrowserView.viewSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.BrowserView — INHERITS → gui.Scaleform.daapi.LobbySubView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.BrowserView — INHERITS → gui.Scaleform.daapi.view.meta.BrowserScreenMeta.BrowserScreenMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ClanSupplyInfoView — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ComponentSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ContainerSettings — INHERITS → gui.Scaleform.framework.ContainerSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.GoodieInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.GoodieInfoWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.GoodieInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.GoodieInfoWindow.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.GoodieInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.GoodieInfoWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.GoodieInfoWindow — INHERITS → gui.Scaleform.daapi.view.meta.GoodieInfoMeta.GoodieInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.GroupedViewSettings.getDAAPIObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.GroupedViewSettings.replaceSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.GroupedViewSettings — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.GroupedViewSettings.toImmutableSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.GroupedViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ImageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ImageView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ImageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ImageView.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ImageView — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.ImageView.setBgPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.ImageView — INHERITS → gui.Scaleform.daapi.view.meta.ImageViewMeta.ImageViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LegalInfoWindow._LegalInfoWindow__handleLIWindowHide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LegalInfoWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LegalInfoWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LegalInfoWindow.getLegalInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LegalInfoWindow.onCancelClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LegalInfoWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LegalInfoWindow.startListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LegalInfoWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LegalInfoWindow.stopListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LegalInfoWindow — INHERITS → gui.Scaleform.daapi.view.meta.LegalInfoWindowMeta.LegalInfoWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__checkBoxDialogHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__confirmModuleHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__iconDialogHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__iconPriceDialogHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__pmConfirmationDialogHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__showFreeXPInfoWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__systemMsgDialogHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler._LobbyDialogsHandler__useAwardSheetDialogHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyDialogsHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.LobbyPackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.LobbyPackageBusinessHandler._LobbyPackageBusinessHandler__moduleWindowHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.LobbyPackageBusinessHandler — INHERITS → gui.Scaleform.framework.package_layout.PackageBusinessHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__getContainer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler._PackageBusinessHandler__loadViewHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.bringViewToFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.findViewByName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getAppNS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.getScope (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewByCtxEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewBySharedEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithDefName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.loadViewWithGenName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.PackageBusinessHandler.setApp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.PackageBusinessHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ShowDialogEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow.accept (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow.cancel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.UseAwardSheetWindow — INHERITS → gui.Scaleform.daapi.view.meta.UseAwardSheetWindowMeta.UseAwardSheetWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.VIEW_ALIAS — INHERITS → gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.ViewSettings — INHERITS → gui.Scaleform.framework.GroupedViewSettings (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.WindowLayer — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.WotPlusInfoView — INHERITS → gui.Scaleform.daapi.view.lobby.shared.web_view.WebView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.AwardWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.BadgesPage (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.Browser (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.BrowserWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.DemonstratorWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.LobbyMenu (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.LobbySelectableView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.LobbyView (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.MinimapGrid (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.MinimapLobby (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.ModuleInfoWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.PromoPremiumIgrWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.SendInvitesWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.ServerStats (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.VehicleInfoWindow (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.award_window_base (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.battle_queue (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.boosters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.clans (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.components (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.crewOperations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.customization (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.cyberSport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.epicBattle (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.event_boards (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.exchange (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.fortifications (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.goodie_info_window (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.hangar (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.header (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.hof (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.image_view (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.lobby_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.lobby_vehicle_marker_view (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.manual (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.mapbox (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.messengerBar (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.missions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.notifications (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.popover (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.prb_windows (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.prime_time_servers_data_provider (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.prime_time_view_base (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.profile (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.rally (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.rankedBattles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.referral_program (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.server_events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.session_stats (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.shared (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.shop (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.storage (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.store (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.strongholds (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.tank_setup (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.techtree (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.telecom_rentals (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.trade_in (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.trainings (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.user_cm_handlers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.user_missions (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.veh_post_progression (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_compare (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_preview (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_selector_base (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.vehicle_sell_dialog (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.wgnc (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.daapi.view.lobby.wot_plus (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.Scaleform.framework.managers.containers (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby — IMPORTS → gui.app_loader.settings (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:30:00Z | runtime_introspection | Read-only REPL inventory: 92 symbols and 162 relationships.
