# gui.impl.lobby.tank_setup.backports.context_menu runtime API

- Module: gui.impl.lobby.tank_setup.backports.context_menu
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:23:30Z
- Symbols: 10
- Resources: 0

## Runtime symbols

### gui.impl.lobby.tank_setup.backports.context_menu

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "CONTEXT_MENU_HANDLER_TYPE", 
    "HANGAR_TANK_SETUP_SLOT_CM", 
    "NONE_ID", 
    "TANK_SETUP_CARD_CM", 
    "TANK_SETUP_SLOT_CM", 
    "TankSetupConstants", 
    "TankSetupFields", 
    "createContextMenuData", 
    "getContextMenuData", 
    "getHangarContextMenuData"
  ]
}

### gui.impl.lobby.tank_setup.backports.context_menu.CONTEXT_MENU_HANDLER_TYPE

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

### gui.impl.lobby.tank_setup.backports.context_menu.NONE_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.tank_setup.backports.context_menu.TankSetupConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.backports.context_menu.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.context_menu.TankSetupConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_constants.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.context_menu.TankSetupFields

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "AMMO_PANEL_SLOT", 
    "TANK_SETUP_CARD", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.tank_setup.backports.context_menu.TankSetupFields._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.tank_setup.backports.context_menu.TankSetupFields", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/tank_setup/tank_setup_fields.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.context_menu.createContextMenuData

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "contextMenuType", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/backport/backport_context_menu.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.context_menu.getContextMenuData

- Kind: function
- Signature: (event, uniqueID, selectedSetup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "event", 
      "uniqueID", 
      "selectedSetup"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/context_menu.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.tank_setup.backports.context_menu.getHangarContextMenuData

- Kind: function
- Signature: (event, uniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "event", 
      "uniqueID"
    ], 
    "code_flags": 3, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/tank_setup/backports/context_menu.py", 
    "first_line": 60, 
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

- gui.impl.lobby.tank_setup.backports.context_menu.CONTEXT_MENU_HANDLER_TYPE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.context_menu.TankSetupConstants — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.context_menu.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.context_menu.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.backports.context_menu.TankSetupFields — DECLARES_METHOD → gui.impl.lobby.tank_setup.backports.context_menu.TankSetupFields._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.backports.context_menu.TankSetupFields — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:23:30Z | runtime_introspection | Read-only REPL inventory: 10 symbols and 5 relationships.
