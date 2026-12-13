# helpers runtime API

- Module: helpers
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:14Z
- Symbols: 39
- Resources: 0

## Runtime symbols

### helpers

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 98, 
  "attribute_names": [
    "BigWorld", 
    "CTRL_MODES", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "ClanQuestButtonHandler", 
    "ClanSupplyQuestButtonHandler", 
    "DecalMap", 
    "EdgeDetectColorController", 
    "EffectMaterialCalculation", 
    "EffectsList", 
    "EntityExtra", 
    "ExitCode", 
    "LOC_VERSION_FILE_PATH", 
    "LOG_CURRENT_EXCEPTION", 
    "LightingGenerationMode", 
    "OfflineMode", 
    "PixieBG", 
    "PixieNode", 
    "RSSDownloader", 
    "ReferralButtonHandler", 
    "ResMgr", 
    "SoftException", 
    "StubCollisionComponent", 
    "VERSION_FILE_PATH", 
    "_CLIENT_VERSION", 
    "_g_alphabetOrderExcept", 
    "_getSymOrderIdx", 
    "absolute_import", 
    "aop", 
    "base64_utils", 
    "blueprint_generator", 
    "bots", 
    "bound_effects", 
    "caches", 
    "collisions", 
    "constants", 
    "dependency", 
    "drr_scale", 
    "enum", 
    "epic_game", 
    "events_handler", 
    "feedparser", 
    "fixed_dict", 
    "func_utils", 
    "gEffectsDisabled", 
    "game_mode_emulator", 
    "getClientLanguage", 
    "getClientOverride", 
    "getClientVersion", 
    "getFullClientVersion", 
    "getHelperServicesConfig", 
    "getLanguageCode", 
    "getLocalizedData", 
    "getPreferencesDirPath", 
    "getShortClientVersion", 
    "getVisibilityControllerMask", 
    "gui_utils", 
    "html", 
    "http", 
    "i18n", 
    "ingame_tournament_helper", 
    "int2roman", 
    "isPlayerAccount", 
    "isPlayerAvatar", 
    "isPlayerExist", 
    "isShowingKillCam", 
    "laser_sight_matrix_provider", 
    "local_cache", 
    "log", 
    "newFakeModel", 
    "os", 
    "platform", 
    "prefab_effects", 
    "rest_bonus", 
    "ro_property", 
    "round_py2_style_int", 
    "server_settings", 
    "setHangarVisibility", 
    "statistics", 
    "strcmp", 
    "threads", 
    "time_utils", 
    "tips", 
    "trajectory_drawer", 
    "unicode", 
    "unicodeToStr", 
    "unicode_from_utf8", 
    "uniprof", 
    "version", 
    "viewitems", 
    "web"
  ]
}

### helpers.CTRL_MODE_NAME

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.ClanQuestButtonHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.ClanQuestButtonHandler.invoke

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.ClanQuestButtonHandler"
}

### helpers.ClanSupplyQuestButtonHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.ClanSupplyQuestButtonHandler.invoke

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.ClanSupplyQuestButtonHandler"
}

### helpers.ExitCode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "FAILED", 
    "SUCCESS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### helpers.LOC_VERSION_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.ReferralButtonHandler

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "invoke"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### helpers.ReferralButtonHandler.invoke

- Kind: method
- Signature: (cls, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "helpers.ReferralButtonHandler"
}

### helpers.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### helpers.VERSION_FILE_PATH

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers._CLIENT_VERSION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### helpers._getSymOrderIdx

- Kind: function
- Signature: (symbol)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.gEffectsDisabled

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getClientLanguage

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getClientOverride

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getClientVersion

- Kind: function
- Signature: (force=True)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getFullClientVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getHelperServicesConfig

- Kind: function
- Signature: (manager)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getLanguageCode

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getLocalizedData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getPreferencesDirPath

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getShortClientVersion

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.getVisibilityControllerMask

- Kind: function
- Signature: (controlModes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.int2roman

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.isPlayerAccount

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.isPlayerExist

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.isShowingKillCam

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.newFakeModel

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.setHangarVisibility

- Kind: function
- Signature: (isVisible)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.strcmp

- Kind: function
- Signature: (word1, word2)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.unicode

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

### helpers.unicodeToStr

- Kind: function
- Signature: (data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.unicode_from_utf8

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### helpers.viewitems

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

- helpers.CTRL_MODE_NAME — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.ClanQuestButtonHandler — DECLARES_METHOD → helpers.ClanQuestButtonHandler.invoke (Runtime class dictionary)
- helpers.ClanQuestButtonHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.ClanSupplyQuestButtonHandler — DECLARES_METHOD → helpers.ClanSupplyQuestButtonHandler.invoke (Runtime class dictionary)
- helpers.ClanSupplyQuestButtonHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.ExitCode — INHERITS → enum.IntEnum (Runtime class __bases__)
- helpers.ReferralButtonHandler — DECLARES_METHOD → helpers.ReferralButtonHandler.invoke (Runtime class dictionary)
- helpers.ReferralButtonHandler — INHERITS → __builtin__.object (Runtime class __bases__)
- helpers.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- helpers.unicode — INHERITS → __builtin__.basestring (Runtime class __bases__)
- helpers — IMPORTS → BigWorld (Runtime module namespace reference)
- helpers — IMPORTS → ResMgr (Runtime module namespace reference)
- helpers — IMPORTS → constants (Runtime module namespace reference)
- helpers — IMPORTS → enum (Runtime module namespace reference)
- helpers — IMPORTS → helpers.CallbackDelayer (Runtime module namespace reference)
- helpers — IMPORTS → helpers.DecalMap (Runtime module namespace reference)
- helpers — IMPORTS → helpers.EdgeDetectColorController (Runtime module namespace reference)
- helpers — IMPORTS → helpers.EffectMaterialCalculation (Runtime module namespace reference)
- helpers — IMPORTS → helpers.EffectsList (Runtime module namespace reference)
- helpers — IMPORTS → helpers.EntityExtra (Runtime module namespace reference)
- helpers — IMPORTS → helpers.LightingGenerationMode (Runtime module namespace reference)
- helpers — IMPORTS → helpers.OfflineMode (Runtime module namespace reference)
- helpers — IMPORTS → helpers.PixieBG (Runtime module namespace reference)
- helpers — IMPORTS → helpers.PixieNode (Runtime module namespace reference)
- helpers — IMPORTS → helpers.RSSDownloader (Runtime module namespace reference)
- helpers — IMPORTS → helpers.StubCollisionComponent (Runtime module namespace reference)
- helpers — IMPORTS → helpers.aop (Runtime module namespace reference)
- helpers — IMPORTS → helpers.base64_utils (Runtime module namespace reference)
- helpers — IMPORTS → helpers.blueprint_generator (Runtime module namespace reference)
- helpers — IMPORTS → helpers.bots (Runtime module namespace reference)
- helpers — IMPORTS → helpers.bound_effects (Runtime module namespace reference)
- helpers — IMPORTS → helpers.caches (Runtime module namespace reference)
- helpers — IMPORTS → helpers.collisions (Runtime module namespace reference)
- helpers — IMPORTS → helpers.dependency (Runtime module namespace reference)
- helpers — IMPORTS → helpers.drr_scale (Runtime module namespace reference)
- helpers — IMPORTS → helpers.epic_game (Runtime module namespace reference)
- helpers — IMPORTS → helpers.events_handler (Runtime module namespace reference)
- helpers — IMPORTS → helpers.feedparser (Runtime module namespace reference)
- helpers — IMPORTS → helpers.fixed_dict (Runtime module namespace reference)
- helpers — IMPORTS → helpers.func_utils (Runtime module namespace reference)
- helpers — IMPORTS → helpers.game_mode_emulator (Runtime module namespace reference)
- helpers — IMPORTS → helpers.gui_utils (Runtime module namespace reference)
- helpers — IMPORTS → helpers.html (Runtime module namespace reference)
- helpers — IMPORTS → helpers.http (Runtime module namespace reference)
- helpers — IMPORTS → helpers.i18n (Runtime module namespace reference)
- helpers — IMPORTS → helpers.ingame_tournament_helper (Runtime module namespace reference)
- helpers — IMPORTS → helpers.laser_sight_matrix_provider (Runtime module namespace reference)
- helpers — IMPORTS → helpers.local_cache (Runtime module namespace reference)
- helpers — IMPORTS → helpers.log (Runtime module namespace reference)
- helpers — IMPORTS → helpers.platform (Runtime module namespace reference)
- helpers — IMPORTS → helpers.prefab_effects (Runtime module namespace reference)
- helpers — IMPORTS → helpers.rest_bonus (Runtime module namespace reference)
- helpers — IMPORTS → helpers.ro_property (Runtime module namespace reference)
- helpers — IMPORTS → helpers.server_settings (Runtime module namespace reference)
- helpers — IMPORTS → helpers.statistics (Runtime module namespace reference)
- helpers — IMPORTS → helpers.threads (Runtime module namespace reference)
- helpers — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- helpers — IMPORTS → helpers.tips (Runtime module namespace reference)
- helpers — IMPORTS → helpers.trajectory_drawer (Runtime module namespace reference)
- helpers — IMPORTS → helpers.uniprof (Runtime module namespace reference)
- helpers — IMPORTS → helpers.version (Runtime module namespace reference)
- helpers — IMPORTS → helpers.web (Runtime module namespace reference)
- helpers — IMPORTS → os (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:14Z | runtime_introspection | Read-only REPL inventory: 39 symbols and 63 relationships.
