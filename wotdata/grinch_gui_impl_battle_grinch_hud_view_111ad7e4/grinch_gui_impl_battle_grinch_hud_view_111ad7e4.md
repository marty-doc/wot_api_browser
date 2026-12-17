# grinch.gui.impl.battle.grinch_hud_view runtime API

- Module: grinch.gui.impl.battle.grinch_hud_view
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:14Z
- Symbols: 311
- Resources: 0

## Runtime symbols

### grinch.gui.impl.battle.grinch_hud_view

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 50, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "AbilitiesPanelCtrl", 
    "AnnouncementIconEnum", 
    "BigWorld", 
    "BotOwnershipEvent", 
    "CAPTURABLE_BASE_MAP_GEOMETRY_ID", 
    "CapturablePointsCtrl", 
    "DamageIndicatorTypeEnum", 
    "EVENT_BUS_SCOPE", 
    "EventPriority", 
    "GUI", 
    "GrinchDamageIndicatorModel", 
    "GrinchHitDamagePull", 
    "GrinchHudView", 
    "GrinchHudViewModel", 
    "GrinchMarkerModel", 
    "HomebaseMarkerEvent", 
    "IBattleSessionProvider", 
    "MISSILE_ABILITY_EQUIPMENT_ID", 
    "MethodsRules", 
    "MissileHudCtrl", 
    "PLAYER_TEAMS", 
    "PlayersPanelCtrl", 
    "R", 
    "StackableEquipmentUpdateEvent", 
    "TYPE_CHECKING", 
    "TankPanelCtrl", 
    "TeamScoreModel", 
    "Teams", 
    "VEHICLE_VIEW_STATE", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "_generateTeamGuiOrder", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "fillBoolsArray", 
    "fillIntsArray", 
    "g_playerEvents", 
    "getHomebaseMarkerTransform", 
    "getMarkerTypeModelData", 
    "getScoreComponent", 
    "getTeamColorModelData", 
    "logging", 
    "replace_none_kwargs", 
    "splitVehiclePresentPoints", 
    "time", 
    "weakref"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_getAmmoIdx", 
    "_getEquipmentIdx", 
    "_getEvents", 
    "_getKeyString", 
    "_initModel", 
    "_onClearEquipmentTimers", 
    "_onEquipmentAdded", 
    "_onEquipmentUpdated", 
    "_onGunReloadTimeSet", 
    "_onMappingChanged", 
    "_onShellsAdded", 
    "_updateAbilityModel", 
    "dispose", 
    "sessionProvider", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getAmmoIdx

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getEquipmentIdx

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getKeyString

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._initModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onClearEquipmentTimers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onEquipmentAdded

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onEquipmentUpdated

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onGunReloadTimeSet

- Kind: method
- Signature: (self, intCD, state, skipAutoLoader)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCD", 
      "state", 
      "skipAutoLoader"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onMappingChanged

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onShellsAdded

- Kind: method
- Signature: (self, intCD, descriptor, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "descriptor"
    ], 
    "code_flags": 16391, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._updateAbilityModel

- Kind: method
- Signature: (self, idx, updateFunc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "idx", 
      "updateFunc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/abilities_panel_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.AnnouncementIconEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "BASECAPTUREDA", 
    "BASECAPTUREDB", 
    "BASECAPTUREDC", 
    "BASES", 
    "BIGGIFT", 
    "FIRST", 
    "GIFT", 
    "NONE", 
    "SECOND", 
    "SOMEONEISCAPTURING", 
    "THIRD", 
    "YOUARECAPTURING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.BotOwnershipEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "OWNERSHIP_STATE_CHANGED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.CAPTURABLE_BASE_MAP_GEOMETRY_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_getListeners", 
    "_initCapturablePointMarker", 
    "_sessionProvider", 
    "capturablePointsArray", 
    "dispose", 
    "fillCapturablePointsArray", 
    "getCapturablePointModel", 
    "initCapturablePoint", 
    "updateCapturablePointModel", 
    "updateMarkersCounter", 
    "updateProgressBar"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl._initCapturablePointMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.capturablePointsArray

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.py", 
    "first_line": 64, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.fillCapturablePointsArray

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.getCapturablePointModel

- Kind: method
- Signature: (self, capturablePointName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "capturablePointName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.initCapturablePoint

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateCapturablePointModel

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateMarkersCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateProgressBar

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/capturable_points_ctrl.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.DamageIndicatorTypeEnum

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "NONE", 
    "PENETRATION", 
    "RICOCHET", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.EVENT_BUS_SCOPE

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

### grinch.gui.impl.battle.grinch_hud_view.EventPriority

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "DEFAULT", 
    "HIGH", 
    "LOW", 
    "VERY_LOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize", 
    "getAngle", 
    "getType", 
    "setAngle", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_damage_indicator_model.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.getAngle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_damage_indicator_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_damage_indicator_model.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.setAngle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_damage_indicator_model.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_damage_indicator_model.py", 
    "first_line": 40, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_MAX_INDICATORS", 
    "maxIndicators"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull.maxIndicators

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/battle_control/controllers/hit_direction_control.py", 
    "first_line": 10, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "_GrinchHudView__abilitiesPanelCtrl", 
    "_GrinchHudView__capturablePointsCtrl", 
    "_GrinchHudView__initDamageIndicatorModel", 
    "_GrinchHudView__initHomebaseMarkerModel", 
    "_GrinchHudView__initTeamScoreModel", 
    "_GrinchHudView__missileHudCtrl", 
    "_GrinchHudView__onTeamPresentsPointsUpdated", 
    "_GrinchHudView__onTeamScoreUpdated", 
    "_GrinchHudView__onVehiclePointsUpdated", 
    "_GrinchHudView__onVehicleStateUpdated", 
    "_GrinchHudView__playersPanelCtrl", 
    "_GrinchHudView__setArenaPeriodPanelState", 
    "_GrinchHudView__setup", 
    "_GrinchHudView__tankPanelCtrl", 
    "_GrinchHudView__teamGuiOrder", 
    "_GrinchHudView__teamSortKey", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_getListeners", 
    "_hasCapturableBases", 
    "_onArenaPeriodChange", 
    "_onHomebaseMarkerEvent", 
    "_onLoading", 
    "_onTurretDeployEvent", 
    "_onTurretStacksUpdatedEvent", 
    "_updateHint", 
    "addHitDirection", 
    "arenaLoadCompleted", 
    "haveMissileEquipment", 
    "hideHint", 
    "hideHitDirection", 
    "sessionProvider", 
    "showHint", 
    "updateMarkersCounter", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "gui.shared.utils.MethodsRules.MethodsRules"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initDamageIndicatorModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initHomebaseMarkerModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initTeamScoreModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated

- Kind: method
- Signature: (self, presentsDelivered, presentsLost, presentsOnBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "presentsDelivered", 
      "presentsLost", 
      "presentsOnBase"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 364, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onTeamScoreUpdated

- Kind: method
- Signature: (self, score)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "score"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onVehiclePointsUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__setArenaPeriodPanelState

- Kind: method
- Signature: (self, arenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaPeriod"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__setup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__teamSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 440, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._hasCapturableBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onArenaPeriodChange

- Kind: method
- Signature: (self, arenaPeriod, _, __, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "arenaPeriod", 
      "_", 
      "__"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onHomebaseMarkerEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onTurretDeployEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onTurretStacksUpdatedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 229, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._updateHint

- Kind: method
- Signature: (self, text, subtext, hasBanner, countdown, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "text", 
      "subtext", 
      "hasBanner", 
      "countdown", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.addHitDirection

- Kind: method
- Signature: (self, idx, attackerMatrix, isPenetration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "idx", 
      "attackerMatrix", 
      "isPenetration"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.arenaLoadCompleted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.haveMissileEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 288, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "idx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.showHint

- Kind: method
- Signature: (self, text, subtext, hasBanner, showCountdown, countdown, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "text", 
      "subtext", 
      "hasBanner", 
      "showCountdown", 
      "countdown", 
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.updateMarkersCounter

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/grinch_hud_view.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudView"
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 68, 
  "attribute_names": [
    "_initialize", 
    "allies", 
    "enemies1", 
    "enemies2", 
    "getAbilities", 
    "getAbilitiesType", 
    "getAlliesType", 
    "getAnnouncementCountdownTargetTime", 
    "getAnnouncementHeading", 
    "getAnnouncementHeadingAbove", 
    "getAnnouncementIcon", 
    "getBaseMarkers", 
    "getBaseMarkersType", 
    "getBasesCapturing", 
    "getBasesCapturingType", 
    "getCarryingBigItems", 
    "getCarryingItems", 
    "getCarryingPresents", 
    "getCarryingPresentsType", 
    "getDamageIndicators", 
    "getDamageIndicatorsType", 
    "getDeployedTurrets", 
    "getEnemies1Type", 
    "getEnemies2Type", 
    "getHasHeadingBanner", 
    "getIsAnnouncementVisible", 
    "getIsGameStarting", 
    "getIsRespawning", 
    "getItemsLimit", 
    "getMissileHudType", 
    "getScoreLimit", 
    "getShowCapturingBaseIndex", 
    "getTankPanelType", 
    "getTeamScore", 
    "getTeamScoreType", 
    "getTurretLimit", 
    "getTurretStackReloadTime", 
    "getTurretStackReloadTimeLeft", 
    "getTurretsAvailable", 
    "getUpdateMarkersCounterType", 
    "missileHud", 
    "onMockUpdate", 
    "setAbilities", 
    "setAnnouncementCountdownTargetTime", 
    "setAnnouncementHeading", 
    "setAnnouncementHeadingAbove", 
    "setAnnouncementIcon", 
    "setBaseMarkers", 
    "setBasesCapturing", 
    "setCarryingBigItems", 
    "setCarryingItems", 
    "setCarryingPresents", 
    "setDamageIndicators", 
    "setDeployedTurrets", 
    "setHasHeadingBanner", 
    "setIsAnnouncementVisible", 
    "setIsGameStarting", 
    "setIsRespawning", 
    "setItemsLimit", 
    "setScoreLimit", 
    "setShowCapturingBaseIndex", 
    "setTeamScore", 
    "setTurretLimit", 
    "setTurretStackReloadTime", 
    "setTurretStackReloadTimeLeft", 
    "setTurretsAvailable", 
    "tankPanel", 
    "updateMarkersCounter"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.allies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.enemies1

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.enemies2

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAbilities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAbilitiesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAlliesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementCountdownTargetTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 189, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementHeading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementHeadingAbove

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementIcon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBaseMarkers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 335, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBaseMarkersType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBasesCapturing

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 347, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBasesCapturingType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingBigItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingPresents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingPresentsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDamageIndicators

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 253, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDamageIndicatorsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDeployedTurrets

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getEnemies1Type

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getEnemies2Type

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getHasHeadingBanner

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 217, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsAnnouncementVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsGameStarting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsRespawning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getItemsLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getMissileHudType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getScoreLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getShowCapturingBaseIndex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTankPanelType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTeamScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTeamScoreType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretStackReloadTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 321, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretStackReloadTimeLeft

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretsAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getUpdateMarkersCounterType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.missileHud

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAbilities

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 167, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementCountdownTargetTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 196, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementHeading

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementHeadingAbove

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 238, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementIcon

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setBaseMarkers

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 339, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setBasesCapturing

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 351, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingBigItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingItems

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingPresents

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setDamageIndicators

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setDeployedTurrets

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 286, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setHasHeadingBanner

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 224, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsAnnouncementVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsGameStarting

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsRespawning

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setItemsLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setScoreLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setShowCapturingBaseIndex

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTeamScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 155, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretStackReloadTime

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretStackReloadTimeLeft

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretsAvailable

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_hud_view_model.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.tankPanel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.updateMarkersCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel"
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getAngle", 
    "getDistance", 
    "getIsEnemy", 
    "getIsVisible", 
    "getPosx", 
    "getPosy", 
    "getScale", 
    "getScore", 
    "getTeam", 
    "getType", 
    "setAngle", 
    "setDistance", 
    "setIsEnemy", 
    "setIsVisible", 
    "setPosx", 
    "setPosy", 
    "setScale", 
    "setScore", 
    "setTeam", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getAngle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getIsEnemy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getIsVisible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getPosx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getPosy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getScale

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 74, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setAngle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setDistance

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setIsEnemy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setIsVisible

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setPosx

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setPosy

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setScale

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setTeam

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setType

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/grinch_marker_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.HomebaseMarkerEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "HOMEBASE_MARKER_UPDATE"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1018, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 9, 
    "argument_names": [
      "self", 
      "hitDirYaw", 
      "attackerID", 
      "damage", 
      "isBlocked", 
      "critFlags", 
      "isHighExplosive", 
      "damagedID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1087, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "componentID", 
      "component"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1034, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1046, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1014, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 998, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1042, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "key"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "state", 
      "value", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1071, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1067, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1030, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1026, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "controller"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1022, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "componentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "repairPointIndex", 
      "action", 
      "nextActionTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "ctx", 
      "callback", 
      "allowDelay"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1002, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "vDesc"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1006, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "isPlayerVehicle", 
      "vehicleID", 
      "newHealth", 
      "attackerID", 
      "attackReasonID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1075, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider"
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setup"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vProxy", 
      "isImmediate"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1092, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1055, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicleID", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1096, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "noRespawnPossible", 
      "respawnAvailable"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1059, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1010, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stats"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1083, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vID", 
      "extraData"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1112, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isActive"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/battle_session.py", 
    "first_line": 1063, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MISSILE_ABILITY_EQUIPMENT_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "delay", 
    "delayable", 
    "isDelayerProcessed", 
    "isSkipable", 
    "processDelayer", 
    "skip", 
    "skipListenerNotification"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.clear

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "leave"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.delay

- Kind: method
- Signature: (self, delayerName, notification, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "delayerName", 
      "notification"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.isDelayerProcessed

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.isSkipable

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.processDelayer

- Kind: method
- Signature: (self, delayerName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "delayerName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.skip

- Kind: method
- Signature: (self, listener)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "listener"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MethodsRules.skipListenerNotification

- Kind: method
- Signature: (self, wrapper)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MethodsRules", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "wrapper"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/MethodsRules.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_disableLostMarker", 
    "_getEvents", 
    "_initEvents", 
    "_initMissileModel", 
    "_onEquipmentUpdated", 
    "_onTargetAcquired", 
    "_onTargetAcquiring", 
    "_onTargetLost", 
    "_onVehicleStateUpdated", 
    "_resetModels", 
    "_sessionProvider", 
    "dispose", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._disableLostMarker

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._initEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._initMissileModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onEquipmentUpdated

- Kind: method
- Signature: (self, stage, prevStage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stage", 
      "prevStage"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetAcquired

- Kind: method
- Signature: (self, targetVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetAcquiring

- Kind: method
- Signature: (self, targetVehicleID, lockTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "targetVehicleID", 
      "lockTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetLost

- Kind: method
- Signature: (self, targetVehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "targetVehicleID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 136, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onVehicleStateUpdated

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._resetModels

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/missile_hud_ctrl.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_PlayersPanelCtrl__createPlayerModel", 
    "_PlayersPanelCtrl__getTeamPropName", 
    "_PlayersPanelCtrl__init", 
    "_PlayersPanelCtrl__onVehiclePointsUpdated", 
    "_PlayersPanelCtrl__onVehiclesTotalScoreUpdated", 
    "_PlayersPanelCtrl__updateAllTeams", 
    "_PlayersPanelCtrl__updateByDict", 
    "_PlayersPanelCtrl__updateByVoSet", 
    "_PlayersPanelCtrl__updateModelWithPlayers", 
    "_PlayersPanelCtrl__updateTeam", 
    "_PlayersPanelCtrl__updateTeamInfo", 
    "addVehicleInfo", 
    "dispose", 
    "invalidateArenaInfo", 
    "invalidateVehicleStatus", 
    "sessionProvider", 
    "updateVehiclesInfo"
  ], 
  "bases": [
    "gui.battle_control.arena_info.interfaces.IArenaVehiclesController"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__createPlayerModel

- Kind: method
- Signature: (self, vInfo, playerVehicleID, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vInfo", 
      "playerVehicleID", 
      "arenaDP"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 154, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__getTeamPropName

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 227, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclePointsUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclesTotalScoreUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateAllTeams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateByDict

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateByVoSet

- Kind: method
- Signature: (self, vInfos)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vInfos"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateModelWithPlayers

- Kind: method
- Signature: (self, propName, playerModels)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "propName", 
      "playerModels"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateTeam

- Kind: method
- Signature: (self, team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 110, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateTeamInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 219, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.addVehicleInfo

- Kind: method
- Signature: (self, vo, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vo", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.invalidateArenaInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.invalidateVehicleStatus

- Kind: method
- Signature: (self, flags, vInfoVO, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "flags", 
      "vInfoVO", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.updateVehiclesInfo

- Kind: method
- Signature: (self, updated, arenaDP)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "updated", 
      "arenaDP"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/players_panel_ctrl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.StackableEquipmentUpdateEvent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "STACKABLE_EQUIPMENT_UPDATED"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_TankPanelCtrl__onEquipmentUpdated", 
    "_TankPanelCtrl__onRageVehicleStatusUpdate", 
    "_TankPanelCtrl__onVehicleStateUpdated", 
    "_TankPanelCtrl__updateMaxHealth", 
    "_TankPanelCtrl__vehicleRespawnHandler", 
    "_getListeners", 
    "_sessionProvider", 
    "_updateDeviceState", 
    "_updateHealth", 
    "_updateHealthFromServer", 
    "_updateSpeed", 
    "dispose", 
    "updateVehicleParams", 
    "viewModel"
  ], 
  "bases": [
    "helpers.events_handler.EventsHandler"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onEquipmentUpdated

- Kind: method
- Signature: (self, intCD, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCD", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onRageVehicleStatusUpdate

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__updateMaxHealth

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__vehicleRespawnHandler

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateDeviceState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateHealth

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateHealthFromServer

- Kind: method
- Signature: (self, health)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "health"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateSpeed

- Kind: method
- Signature: (self, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.updateVehicleParams

- Kind: method
- Signature: (self, vehicle, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/tank_panel_ctrl.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl"
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_initialize", 
    "getDeliveredPresents", 
    "getDeliveredPresentsType", 
    "getPresentsOnBase", 
    "getPresentsOnBaseType", 
    "getPresentsUpdateCounter", 
    "getScore", 
    "getScoreLimit", 
    "getTakenPresents", 
    "getTakenPresentsType", 
    "getTeam", 
    "getTeamColor", 
    "setDeliveredPresents", 
    "setPresentsOnBase", 
    "setPresentsUpdateCounter", 
    "setScore", 
    "setScoreLimit", 
    "setTakenPresents", 
    "setTeam", 
    "setTeamColor"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 129, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getDeliveredPresents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getDeliveredPresentsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsOnBase

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 97, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsOnBaseType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsUpdateCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getScore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getScoreLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTakenPresents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTakenPresentsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTeam

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTeamColor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setDeliveredPresents

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setPresentsOnBase

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setPresentsUpdateCounter

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setScore

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setScoreLimit

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTakenPresents

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTeam

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTeamColor

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/gen/view_models/views/battle/team_score_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.Teams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "BOTS", 
    "CYAN", 
    "MGNT", 
    "NONE", 
    "YELL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.VEHICLE_VIEW_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 79, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.ViewFlags

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.ViewFlags.getViewType

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewFlags", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "flags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/gui_constants.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 213, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Kind: method
- Signature: (self, event, parentWindow)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "parentWindow"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._getPopOverLayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 183, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createContextMenu

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createContextMenuContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createPopOver

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 131, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createPopOverContent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.prepareBackportPopOverArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewImpl.prepareBackportTooltipArgs

- Kind: method
- Signature: (self, args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewImpl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "args"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/pub/view_impl.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/view.py", 
    "first_line": 98, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.flags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.layoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.model

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.proxy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_hud_view.ViewSettings.sharedLayoutID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "grinch.gui.impl.battle.grinch_hud_view.ViewSettings"
}

### grinch.gui.impl.battle.grinch_hud_view._generateTeamGuiOrder

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/helpers/dependency.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### grinch.gui.impl.battle.grinch_hud_view._logger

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

### grinch.gui.impl.battle.grinch_hud_view.fillBoolsArray

- Kind: function
- Signature: (bools, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bools", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.fillIntsArray

- Kind: function
- Signature: (numbers, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "numbers", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 302, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.g_playerEvents

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### grinch.gui.impl.battle.grinch_hud_view.getHomebaseMarkerTransform

- Kind: function
- Signature: (team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/cgf/ui.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.getMarkerTypeModelData

- Kind: function
- Signature: (team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/__init__.py", 
    "first_line": 19, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.getScoreComponent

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
    "filename": "grinch/scripts/client/grinch/cgf/presents.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.getTeamColorModelData

- Kind: function
- Signature: (team)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "team"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/impl/battle/__init__.py", 
    "first_line": 8, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.impl.battle.grinch_hud_view.replace_none_kwargs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.impl.battle.grinch_hud_view.splitVehiclePresentPoints

- Kind: function
- Signature: (presents)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "presents"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/common/grinch_common/shared_helpers.py", 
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

- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getAmmoIdx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getEquipmentIdx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._getKeyString (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._initModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onClearEquipmentTimers (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onEquipmentAdded (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onGunReloadTimeSet (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onMappingChanged (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._onShellsAdded (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl._updateAbilityModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.AbilitiesPanelCtrl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.AnnouncementIconEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.BotOwnershipEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl._initCapturablePointMarker (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.fillCapturablePointsArray (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.getCapturablePointModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.initCapturablePoint (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateCapturablePointModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateMarkersCounter (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.updateProgressBar (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl.capturablePointsArray (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.CapturablePointsCtrl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.DamageIndicatorTypeEnum — INHERITS → enum.Enum (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.EVENT_BUS_SCOPE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.EventPriority — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.getAngle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.getType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.setAngle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel.setType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchDamageIndicatorModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull.maxIndicators (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHitDamagePull — INHERITS → gui.battle_control.controllers.hit_direction_ctrl.pulls.HitDamagePull (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAbilities (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAbilitiesType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAlliesType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementCountdownTargetTime (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementHeading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementHeadingAbove (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getAnnouncementIcon (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBaseMarkers (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBaseMarkersType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBasesCapturing (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getBasesCapturingType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingBigItems (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingItems (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getCarryingPresentsType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDamageIndicators (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDamageIndicatorsType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getDeployedTurrets (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getEnemies1Type (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getEnemies2Type (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getHasHeadingBanner (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsAnnouncementVisible (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsGameStarting (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getIsRespawning (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getItemsLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getMissileHudType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getScoreLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getShowCapturingBaseIndex (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTankPanelType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTeamScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTeamScoreType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretStackReloadTime (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretStackReloadTimeLeft (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getTurretsAvailable (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.getUpdateMarkersCounterType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAbilities (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementCountdownTargetTime (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementHeading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementHeadingAbove (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setAnnouncementIcon (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setBaseMarkers (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setBasesCapturing (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingBigItems (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingItems (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setCarryingPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setDamageIndicators (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setDeployedTurrets (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setHasHeadingBanner (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsAnnouncementVisible (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsGameStarting (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setIsRespawning (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setItemsLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setScoreLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setShowCapturingBaseIndex (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTeamScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretStackReloadTime (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretStackReloadTimeLeft (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.setTurretsAvailable (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.allies (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.enemies1 (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.enemies2 (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.missileHud (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.tankPanel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel.updateMarkersCounter (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudViewModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initDamageIndicatorModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initHomebaseMarkerModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__initTeamScoreModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onTeamScoreUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__setArenaPeriodPanelState (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__setup (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._GrinchHudView__teamSortKey (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._finalize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._hasCapturableBases (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onArenaPeriodChange (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onHomebaseMarkerEvent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onLoading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onTurretDeployEvent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._onTurretStacksUpdatedEvent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView._updateHint (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.haveMissileEquipment (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.hideHint (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.hideHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.showHint (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.updateMarkersCounter (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.GrinchHudView.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchHudView — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getAngle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getDistance (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getIsEnemy (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getIsVisible (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getPosx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getPosy (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getScale (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.getType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setAngle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setDistance (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setIsEnemy (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setIsVisible (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setPosx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setPosy (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setScale (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel.setType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.GrinchMarkerModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.HomebaseMarkerEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MethodsRules.clear (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MethodsRules.delay (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MethodsRules.isDelayerProcessed (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MethodsRules.isSkipable (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MethodsRules.processDelayer (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MethodsRules.skip (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MethodsRules.skipListenerNotification (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MethodsRules — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._disableLostMarker (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._getEvents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._initEvents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._initMissileModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetAcquired (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetAcquiring (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onTargetLost (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl._resetModels (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.MissileHudCtrl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__createPlayerModel (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__getTeamPropName (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__init (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__onVehiclesTotalScoreUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateAllTeams (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateByDict (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateByVoSet (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateModelWithPlayers (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl._PlayersPanelCtrl__updateTeamInfo (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.addVehicleInfo (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.invalidateArenaInfo (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.invalidateVehicleStatus (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl.updateVehiclesInfo (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.PlayersPanelCtrl — INHERITS → gui.battle_control.arena_info.interfaces.IArenaVehiclesController (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.StackableEquipmentUpdateEvent — INHERITS → gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onEquipmentUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onRageVehicleStatusUpdate (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__updateMaxHealth (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._TankPanelCtrl__vehicleRespawnHandler (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._getListeners (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateDeviceState (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateHealth (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateHealthFromServer (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl._updateSpeed (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.dispose (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.updateVehicleParams (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl.viewModel (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.TankPanelCtrl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel._initialize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getDeliveredPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getDeliveredPresentsType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsOnBase (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsOnBaseType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getPresentsUpdateCounter (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getScoreLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTakenPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTakenPresentsType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.getTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setDeliveredPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setPresentsOnBase (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setPresentsUpdateCounter (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setScore (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setScoreLimit (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTakenPresents (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTeam (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel.setTeamColor (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.TeamScoreModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.Teams — INHERITS → enum.IntEnum (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.VEHICLE_VIEW_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewFlags — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewFlags.getViewType (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewFlags — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl._finalize (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl._onLoading (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createContextMenu (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createPopOver (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createToolTip (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — INHERITS → frameworks.wulf.view.view.View (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — INHERITS → helpers.events_handler.EventsHandler (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewImpl — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings — DECLARES_METHOD → grinch.gui.impl.battle.grinch_hud_view.ViewSettings.clear (Runtime class dictionary)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.ViewSettings.flags (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.ViewSettings.layoutID (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.ViewSettings.model (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.ViewSettings.proxy (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings — DECLARES_PROPERTY → grinch.gui.impl.battle.grinch_hud_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- grinch.gui.impl.battle.grinch_hud_view.ViewSettings — INHERITS → py2to3.patched_typing.Generic (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view.replace_none_kwargs — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.impl.battle.grinch_hud_view — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.impl.battle.grinch_hud_view — EXPOSES_RUNTIME_INSTANCE → PlayerEvents._PlayerEvents (Instance found in module global namespace)
- grinch.gui.impl.battle.grinch_hud_view — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view — IMPORTS → GUI (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view — IMPORTS → gui.battle_control.avatar_getter (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view — IMPORTS → logging (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view — IMPORTS → time (Runtime module namespace reference)
- grinch.gui.impl.battle.grinch_hud_view — IMPORTS → weakref (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:14Z | runtime_introspection | Read-only REPL inventory: 311 symbols and 308 relationships.
