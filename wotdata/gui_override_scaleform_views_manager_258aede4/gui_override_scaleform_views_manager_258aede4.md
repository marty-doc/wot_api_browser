# gui.override_scaleform_views_manager runtime API

- Module: gui.override_scaleform_views_manager
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:26:05Z
- Symbols: 11
- Resources: 0

## Runtime symbols

### gui.override_scaleform_views_manager

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "SoftException", 
    "_OverrideScaleFormViewsManager", 
    "absolute_import", 
    "g_overrideScaleFormViewsConfig", 
    "importlib"
  ]
}

### gui.override_scaleform_views_manager.ARENA_GUI_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 42, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

### gui.override_scaleform_views_manager.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_OverrideScaleFormViewsManager__initHandlers", 
    "_activeContextMenuAliases", 
    "_activeViewAliases", 
    "_battlePackages", 
    "_lobbyPackages", 
    "activeExtensionsCMAliases", 
    "activeExtensionsViewAliases", 
    "battlePackages", 
    "initExtensionBattlePackages", 
    "initExtensionLobbyPackages", 
    "lobbyPackages"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager._OverrideScaleFormViewsManager__initHandlers

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "paths", 
      "extensionName", 
      "guiType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/override_scaleform_views_manager.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.activeExtensionsCMAliases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.activeExtensionsViewAliases

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.battlePackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.initExtensionBattlePackages

- Kind: method
- Signature: (self, extensionName, battlePackages, arenaGUIType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "extensionName", 
      "battlePackages", 
      "arenaGUIType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/override_scaleform_views_manager.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.initExtensionLobbyPackages

- Kind: method
- Signature: (self, extensionName, lobbyPackages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "extensionName", 
      "lobbyPackages"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/override_scaleform_views_manager.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.lobbyPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.override_scaleform_views_manager._OverrideScaleFormViewsManager"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.override_scaleform_views_manager.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager — DECLARES_METHOD → gui.override_scaleform_views_manager._OverrideScaleFormViewsManager._OverrideScaleFormViewsManager__initHandlers (Runtime class dictionary)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager — DECLARES_METHOD → gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.initExtensionBattlePackages (Runtime class dictionary)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager — DECLARES_METHOD → gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.initExtensionLobbyPackages (Runtime class dictionary)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager — DECLARES_PROPERTY → gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.activeExtensionsCMAliases (Runtime property descriptor)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager — DECLARES_PROPERTY → gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.activeExtensionsViewAliases (Runtime property descriptor)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager — DECLARES_PROPERTY → gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.battlePackages (Runtime property descriptor)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager — DECLARES_PROPERTY → gui.override_scaleform_views_manager._OverrideScaleFormViewsManager.lobbyPackages (Runtime property descriptor)
- gui.override_scaleform_views_manager._OverrideScaleFormViewsManager — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.override_scaleform_views_manager — IMPORTS → importlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:26:05Z | runtime_introspection | Read-only REPL inventory: 11 symbols and 10 relationships.
