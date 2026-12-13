# gui runtime API

- Module: gui
- Status: runtime_inspected
- Last researched (UTC): 2026-12-12T22:42:33Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### gui

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 136, 
  "attribute_names": [
    "ALL_NATION_INDEX", 
    "ARENA_PERIOD", 
    "ActiveVehicleSeasonType", 
    "ClientHangarSpace", 
    "ClientUpdateManager", 
    "DEPTH_OF_Aim", 
    "DEPTH_OF_Battle", 
    "DEPTH_OF_BotsMenu", 
    "DEPTH_OF_GunMarker", 
    "DEPTH_OF_PlayerBonusesPanel", 
    "DEPTH_OF_Statistic", 
    "DEPTH_OF_VehicleMarker", 
    "DialogsInterface", 
    "GUI_CTRL_MODE_FLAG", 
    "GUI_NATIONS", 
    "GUI_NATIONS_ORDER_INDEX", 
    "GUI_NATIONS_ORDER_INDEX_REVERSED", 
    "GUI_NATIONS_ORDER_INDICES", 
    "GUI_SETTINGS", 
    "GuiSettings", 
    "HAS_DEV_RESOURCES", 
    "HTML_TEMPLATES_DIR_PATH", 
    "HTML_TEMPLATES_PATH_DELIMITER", 
    "HtmlTemplatesCache", 
    "IS_DEVELOPMENT", 
    "IngameSoundNotifications", 
    "InputHandler", 
    "NONE_NATION_NAME", 
    "Scaleform", 
    "SystemMessages", 
    "TANKMEN_ROLES_ORDER_DICT", 
    "XMLCollection", 
    "_GuiSettings", 
    "_logger", 
    "_nationSortKeyByName", 
    "absolute_import", 
    "achievements", 
    "active_vehicle", 
    "anonymizer", 
    "app_loader", 
    "armor_flashlight", 
    "awards", 
    "badges", 
    "battle_control", 
    "battle_hints", 
    "battle_pass", 
    "battle_results", 
    "browser", 
    "challenges", 
    "clans", 
    "collection", 
    "customization", 
    "defaultdict", 
    "doc_loaders", 
    "dog_tag_composer", 
    "easy_tank_equip", 
    "entitlements", 
    "event_boards", 
    "filters", 
    "g_guiResetters", 
    "g_htmlTemplates", 
    "g_keyEventHandlers", 
    "g_mouseEventHandlers", 
    "g_repeatKeyHandlers", 
    "g_tankActiveCamouflage", 
    "game_control", 
    "game_loading", 
    "getGuiServicesConfig", 
    "getNationIndex", 
    "gift_system", 
    "goodies", 
    "graphics_optimization_controller", 
    "hangar_cam_settings", 
    "hangar_cameras", 
    "hangar_config", 
    "hangar_presets", 
    "hangar_vehicle_appearance", 
    "hangar_vehicle_appearance_system", 
    "i", 
    "impl", 
    "ingame_help", 
    "integrated_auction", 
    "limited_ui", 
    "lobby_context", 
    "lobby_ctx_listener", 
    "lobby_state_machine", 
    "logging", 
    "login", 
    "lootbox_system", 
    "macroses", 
    "makeHtmlString", 
    "mapbox", 
    "marathon", 
    "mods", 
    "n", 
    "nationSortKeyByIndex", 
    "nations", 
    "new_order_list", 
    "offers", 
    "onRepeatKeyEvent", 
    "override_scaleform_views_manager", 
    "periodic_battles", 
    "pet_system", 
    "platform", 
    "prb_control", 
    "prebattle_hints", 
    "prestige", 
    "promo", 
    "ranked_battles", 
    "referral_program", 
    "selectable_reward", 
    "server_events", 
    "shared", 
    "shop", 
    "simple_turret_rotator", 
    "sounds", 
    "subhangar", 
    "tournament", 
    "training_room_external_handlers", 
    "turret_gun_angles", 
    "unicode", 
    "veh_mechanics", 
    "veh_post_progression", 
    "vehicle_view_states", 
    "viewvalues", 
    "wgcg", 
    "wgnc", 
    "winback", 
    "x"
  ]
}

### gui.ALL_NATION_INDEX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### gui.ActiveVehicleSeasonType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_ActiveVehicleSeasonType__onSetActiveVehSeason", 
    "_ActiveVehicleSeasonType__updateServer", 
    "get"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.ActiveVehicleSeasonType._ActiveVehicleSeasonType__onSetActiveVehSeason

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ActiveVehicleSeasonType"
}

### gui.ActiveVehicleSeasonType._ActiveVehicleSeasonType__updateServer

- Kind: method
- Signature: (self, vehTypeDescr, seasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ActiveVehicleSeasonType"
}

### gui.ActiveVehicleSeasonType.get

- Kind: method
- Signature: (self, vehTypeDescr, defaultSeasonType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.ActiveVehicleSeasonType"
}

### gui.DEPTH_OF_Aim

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.DEPTH_OF_Battle

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.DEPTH_OF_BotsMenu

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.DEPTH_OF_GunMarker

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.DEPTH_OF_PlayerBonusesPanel

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.DEPTH_OF_Statistic

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.DEPTH_OF_VehicleMarker

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.GUI_CTRL_MODE_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.GUI_SETTINGS

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.HAS_DEV_RESOURCES

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.HTML_TEMPLATES_DIR_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.HTML_TEMPLATES_PATH_DELIMITER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.HtmlTemplatesCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "collections.defaultdict"
  ]
}

### gui.IS_DEVELOPMENT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.NONE_NATION_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.XMLCollection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_make", 
    "load"
  ], 
  "bases": [
    "helpers.html.templates.Collection"
  ]
}

### gui.XMLCollection._make

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.XMLCollection"
}

### gui.XMLCollection.load

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.XMLCollection"
}

### gui._GuiSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "_GuiSettings__applyMacros", 
    "_GuiSettings__checkAndReplaceMacros", 
    "checkAndReplaceWebBridgeMacros", 
    "checkAndReplaceWebShopMacros", 
    "isEmpty", 
    "isGuiEnabled", 
    "isShowLanguageBar", 
    "lookup"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui._GuiSettings._GuiSettings__applyMacros

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui._GuiSettings"
}

### gui._GuiSettings._GuiSettings__checkAndReplaceMacros

- Kind: method
- Signature: (self, rootUrlName, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui._GuiSettings"
}

### gui._GuiSettings.checkAndReplaceWebBridgeMacros

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui._GuiSettings"
}

### gui._GuiSettings.checkAndReplaceWebShopMacros

- Kind: method
- Signature: (self, url)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui._GuiSettings"
}

### gui._GuiSettings.isEmpty

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui._GuiSettings"
}

### gui._GuiSettings.isGuiEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui._GuiSettings"
}

### gui._GuiSettings.isShowLanguageBar

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui._GuiSettings"
}

### gui._GuiSettings.lookup

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui._GuiSettings"
}

### gui._logger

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

### gui._nationSortKeyByName

- Kind: function
- Signature: (nation)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.g_htmlTemplates

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.HtmlTemplatesCache"
}

### gui.g_tankActiveCamouflage

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_vehTypeDescrToSeason", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.active_vehicle.ActiveVehicleSeasonType"
}

### gui.getGuiServicesConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.getNationIndex

- Kind: function
- Signature: (nationOrderIndex)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.i

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.makeHtmlString

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.n

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.nationSortKeyByIndex

- Kind: function
- Signature: (index)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.onRepeatKeyEvent

- Kind: function
- Signature: (event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.unicode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

### gui.viewvalues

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

- gui.ActiveVehicleSeasonType — DECLARES_METHOD → gui.ActiveVehicleSeasonType._ActiveVehicleSeasonType__onSetActiveVehSeason (Runtime class dictionary)
- gui.ActiveVehicleSeasonType — DECLARES_METHOD → gui.ActiveVehicleSeasonType._ActiveVehicleSeasonType__updateServer (Runtime class dictionary)
- gui.ActiveVehicleSeasonType — DECLARES_METHOD → gui.ActiveVehicleSeasonType.get (Runtime class dictionary)
- gui.ActiveVehicleSeasonType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.GUI_CTRL_MODE_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.HtmlTemplatesCache — INHERITS → collections.defaultdict (Runtime class __bases__)
- gui.XMLCollection — DECLARES_METHOD → gui.XMLCollection._make (Runtime class dictionary)
- gui.XMLCollection — DECLARES_METHOD → gui.XMLCollection.load (Runtime class dictionary)
- gui.XMLCollection — INHERITS → helpers.html.templates.Collection (Runtime class __bases__)
- gui._GuiSettings — DECLARES_METHOD → gui._GuiSettings._GuiSettings__applyMacros (Runtime class dictionary)
- gui._GuiSettings — DECLARES_METHOD → gui._GuiSettings._GuiSettings__checkAndReplaceMacros (Runtime class dictionary)
- gui._GuiSettings — DECLARES_METHOD → gui._GuiSettings.checkAndReplaceWebBridgeMacros (Runtime class dictionary)
- gui._GuiSettings — DECLARES_METHOD → gui._GuiSettings.checkAndReplaceWebShopMacros (Runtime class dictionary)
- gui._GuiSettings — DECLARES_METHOD → gui._GuiSettings.isEmpty (Runtime class dictionary)
- gui._GuiSettings — DECLARES_METHOD → gui._GuiSettings.isGuiEnabled (Runtime class dictionary)
- gui._GuiSettings — DECLARES_METHOD → gui._GuiSettings.lookup (Runtime class dictionary)
- gui._GuiSettings — DECLARES_PROPERTY → gui._GuiSettings.isShowLanguageBar (Runtime property descriptor)
- gui._GuiSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- gui — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui — EXPOSES_RUNTIME_INSTANCE → gui.HtmlTemplatesCache (Instance found in module global namespace)
- gui — EXPOSES_RUNTIME_INSTANCE → gui.active_vehicle.ActiveVehicleSeasonType (Instance found in module global namespace)
- gui — IMPORTS → gui.ClientHangarSpace (Runtime module namespace reference)
- gui — IMPORTS → gui.ClientUpdateManager (Runtime module namespace reference)
- gui — IMPORTS → gui.DialogsInterface (Runtime module namespace reference)
- gui — IMPORTS → gui.GuiSettings (Runtime module namespace reference)
- gui — IMPORTS → gui.IngameSoundNotifications (Runtime module namespace reference)
- gui — IMPORTS → gui.InputHandler (Runtime module namespace reference)
- gui — IMPORTS → gui.Scaleform (Runtime module namespace reference)
- gui — IMPORTS → gui.SystemMessages (Runtime module namespace reference)
- gui — IMPORTS → gui.achievements (Runtime module namespace reference)
- gui — IMPORTS → gui.active_vehicle (Runtime module namespace reference)
- gui — IMPORTS → gui.anonymizer (Runtime module namespace reference)
- gui — IMPORTS → gui.app_loader (Runtime module namespace reference)
- gui — IMPORTS → gui.armor_flashlight (Runtime module namespace reference)
- gui — IMPORTS → gui.awards (Runtime module namespace reference)
- gui — IMPORTS → gui.badges (Runtime module namespace reference)
- gui — IMPORTS → gui.battle_control (Runtime module namespace reference)
- gui — IMPORTS → gui.battle_hints (Runtime module namespace reference)
- gui — IMPORTS → gui.battle_pass (Runtime module namespace reference)
- gui — IMPORTS → gui.battle_results (Runtime module namespace reference)
- gui — IMPORTS → gui.browser (Runtime module namespace reference)
- gui — IMPORTS → gui.challenges (Runtime module namespace reference)
- gui — IMPORTS → gui.clans (Runtime module namespace reference)
- gui — IMPORTS → gui.collection (Runtime module namespace reference)
- gui — IMPORTS → gui.customization (Runtime module namespace reference)
- gui — IMPORTS → gui.doc_loaders (Runtime module namespace reference)
- gui — IMPORTS → gui.dog_tag_composer (Runtime module namespace reference)
- gui — IMPORTS → gui.easy_tank_equip (Runtime module namespace reference)
- gui — IMPORTS → gui.entitlements (Runtime module namespace reference)
- gui — IMPORTS → gui.event_boards (Runtime module namespace reference)
- gui — IMPORTS → gui.filters (Runtime module namespace reference)
- gui — IMPORTS → gui.game_control (Runtime module namespace reference)
- gui — IMPORTS → gui.game_loading (Runtime module namespace reference)
- gui — IMPORTS → gui.gift_system (Runtime module namespace reference)
- gui — IMPORTS → gui.goodies (Runtime module namespace reference)
- gui — IMPORTS → gui.graphics_optimization_controller (Runtime module namespace reference)
- gui — IMPORTS → gui.hangar_cam_settings (Runtime module namespace reference)
- gui — IMPORTS → gui.hangar_cameras (Runtime module namespace reference)
- gui — IMPORTS → gui.hangar_config (Runtime module namespace reference)
- gui — IMPORTS → gui.hangar_presets (Runtime module namespace reference)
- gui — IMPORTS → gui.hangar_vehicle_appearance (Runtime module namespace reference)
- gui — IMPORTS → gui.hangar_vehicle_appearance_system (Runtime module namespace reference)
- gui — IMPORTS → gui.impl (Runtime module namespace reference)
- gui — IMPORTS → gui.ingame_help (Runtime module namespace reference)
- gui — IMPORTS → gui.integrated_auction (Runtime module namespace reference)
- gui — IMPORTS → gui.limited_ui (Runtime module namespace reference)
- gui — IMPORTS → gui.lobby_context (Runtime module namespace reference)
- gui — IMPORTS → gui.lobby_ctx_listener (Runtime module namespace reference)
- gui — IMPORTS → gui.lobby_state_machine (Runtime module namespace reference)
- gui — IMPORTS → gui.login (Runtime module namespace reference)
- gui — IMPORTS → gui.lootbox_system (Runtime module namespace reference)
- gui — IMPORTS → gui.macroses (Runtime module namespace reference)
- gui — IMPORTS → gui.mapbox (Runtime module namespace reference)
- gui — IMPORTS → gui.marathon (Runtime module namespace reference)
- gui — IMPORTS → gui.mods (Runtime module namespace reference)
- gui — IMPORTS → gui.offers (Runtime module namespace reference)
- gui — IMPORTS → gui.override_scaleform_views_manager (Runtime module namespace reference)
- gui — IMPORTS → gui.periodic_battles (Runtime module namespace reference)
- gui — IMPORTS → gui.pet_system (Runtime module namespace reference)
- gui — IMPORTS → gui.platform (Runtime module namespace reference)
- gui — IMPORTS → gui.prb_control (Runtime module namespace reference)
- gui — IMPORTS → gui.prebattle_hints (Runtime module namespace reference)
- gui — IMPORTS → gui.prestige (Runtime module namespace reference)
- gui — IMPORTS → gui.promo (Runtime module namespace reference)
- gui — IMPORTS → gui.ranked_battles (Runtime module namespace reference)
- gui — IMPORTS → gui.referral_program (Runtime module namespace reference)
- gui — IMPORTS → gui.selectable_reward (Runtime module namespace reference)
- gui — IMPORTS → gui.server_events (Runtime module namespace reference)
- gui — IMPORTS → gui.shared (Runtime module namespace reference)
- gui — IMPORTS → gui.shop (Runtime module namespace reference)
- gui — IMPORTS → gui.simple_turret_rotator (Runtime module namespace reference)
- gui — IMPORTS → gui.sounds (Runtime module namespace reference)
- gui — IMPORTS → gui.subhangar (Runtime module namespace reference)
- gui — IMPORTS → gui.tournament (Runtime module namespace reference)
- gui — IMPORTS → gui.training_room_external_handlers (Runtime module namespace reference)
- gui — IMPORTS → gui.turret_gun_angles (Runtime module namespace reference)
- gui — IMPORTS → gui.veh_mechanics (Runtime module namespace reference)
- gui — IMPORTS → gui.veh_post_progression (Runtime module namespace reference)
- gui — IMPORTS → gui.vehicle_view_states (Runtime module namespace reference)
- gui — IMPORTS → gui.wgcg (Runtime module namespace reference)
- gui — IMPORTS → gui.wgnc (Runtime module namespace reference)
- gui — IMPORTS → gui.winback (Runtime module namespace reference)
- gui — IMPORTS → logging (Runtime module namespace reference)
- gui — IMPORTS → nations (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:42:33Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 107 relationships.
