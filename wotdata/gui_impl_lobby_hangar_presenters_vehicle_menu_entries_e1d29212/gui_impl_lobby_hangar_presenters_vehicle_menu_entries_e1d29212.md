# gui.impl.lobby.hangar.presenters.vehicle_menu_entries runtime API

- Module: gui.impl.lobby.hangar.presenters.vehicle_menu_entries
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:21:23Z
- Symbols: 3
- Resources: 0

## Runtime symbols

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "about_vehicle_entry_sub_presenter", 
    "absolute_import", 
    "armor_inspector_entry_sub_presenter", 
    "base_menu_entry_sub_presenter", 
    "compare_entry_sub_presenter", 
    "crew_auto_return_entry_sub_presenter", 
    "crew_back_entry_sub_presenter", 
    "crew_out_entry_sub_presenter", 
    "crew_retrain_entry_sub_presenter", 
    "customization_entry_sub_presenter", 
    "easy_equip_entry_sub_presenter", 
    "field_modification_entry_sub_presenter", 
    "g_currentVehicle", 
    "isVehicleUnavailable", 
    "nation_change_entry_sub_presenter", 
    "quick_training_entry_sub_presenter", 
    "repairs_entry_sub_presenter", 
    "research_entry_sub_presenter", 
    "vehicle_menu_helper", 
    "vehicle_skill_tree_entry_sub_presenter", 
    "wot_plus_entry_sub_presenter"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.g_currentVehicle

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.impl.lobby.hangar.presenters.vehicle_menu_entries.isVehicleUnavailable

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
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/vehicle_menu_entries/__init__.py", 
    "first_line": 6, 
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

- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.about_vehicle_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.armor_inspector_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.base_menu_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.compare_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_auto_return_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_back_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_out_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.crew_retrain_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.customization_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.easy_equip_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.field_modification_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.nation_change_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.quick_training_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.repairs_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.research_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_menu_helper (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.vehicle_skill_tree_entry_sub_presenter (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_menu_entries — IMPORTS → gui.impl.lobby.hangar.presenters.vehicle_menu_entries.wot_plus_entry_sub_presenter (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:21:23Z | runtime_introspection | Read-only REPL inventory: 3 symbols and 19 relationships.
