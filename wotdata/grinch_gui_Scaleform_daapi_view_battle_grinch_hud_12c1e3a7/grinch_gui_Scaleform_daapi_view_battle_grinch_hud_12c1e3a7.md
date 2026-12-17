# grinch.gui.Scaleform.daapi.view.battle.grinch_hud runtime API

- Module: grinch.gui.Scaleform.daapi.view.battle.grinch_hud
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:04:37Z
- Symbols: 119
- Resources: 0

## Runtime symbols

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BigWorld", 
    "BotNamingType", 
    "GrinchHud", 
    "GrinchHudComponent", 
    "GrinchHudView", 
    "IAbstractPeriodView", 
    "IArenaLoadCtrlListener", 
    "IBattleSessionProvider", 
    "IGuiLoader", 
    "InjectComponentAdaptor", 
    "LocalizableBotName", 
    "R", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getMasterVehicleInfo", 
    "isMastersSlave", 
    "logging"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.ARENA_PERIOD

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "CONFIG_TYPE", 
    "CREW_MEMBER", 
    "CUSTOM", 
    "DEFAULT", 
    "MASTER", 
    "VEHICLE_MODEL", 
    "_descriptions", 
    "_parseDict", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType.parse

- Kind: method
- Signature: (cls, typeString)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "typeString"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4691, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeInjectView", 
    "_sessionProvider", 
    "arenaLoadCompleted", 
    "setPeriod"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor", 
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView", 
    "gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud._makeInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/grinch_hud.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/grinch_hud.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/grinch_hud.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "GRINCH_HUD_R", 
    "gui", 
    "hud"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent.hud

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initDamageIndicatorModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initHomebaseMarkerModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initTeamScoreModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated

- Kind: method
- Signature: (self, presentsDelivered, presentsLost, presentsOnBase)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamScoreUpdated

- Kind: method
- Signature: (self, score)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehiclePointsUpdated

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehicleStateUpdated

- Kind: method
- Signature: (self, state, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setArenaPeriodPanelState

- Kind: method
- Signature: (self, arenaPeriod)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setup

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__teamSortKey

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._hasCapturableBases

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onArenaPeriodChange

- Kind: method
- Signature: (self, arenaPeriod, _, __, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onHomebaseMarkerEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretDeployEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretStacksUpdatedEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._updateHint

- Kind: method
- Signature: (self, text, subtext, hasBanner, countdown, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.addHitDirection

- Kind: method
- Signature: (self, idx, attackerMatrix, isPenetration)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.arenaLoadCompleted

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.haveMissileEquipment

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHint

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHitDirection

- Kind: method
- Signature: (self, idx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.showHint

- Kind: method
- Signature: (self, text, subtext, hasBanner, showCountdown, countdown, icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.updateMarkersCounter

- Kind: method
- Signature: (self, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "hideCountdown", 
    "hideTotalTime", 
    "setAdditionalInfo", 
    "setCountdown", 
    "setPeriod", 
    "setState", 
    "setTotalTime", 
    "updateBattleCtx"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideCountdown

- Kind: method
- Signature: (self, state, speed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "speed"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideTotalTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setAdditionalInfo

- Kind: method
- Signature: (self, additionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "additionalInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setCountdown

- Kind: method
- Signature: (self, state, timeLeft)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "timeLeft"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "period"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setTotalTime

- Kind: method
- Signature: (self, totalTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "totalTime"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.updateBattleCtx

- Kind: method
- Signature: (self, battleCtx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "battleCtx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/period_ctrl.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "arenaLoadCompleted"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener.arenaLoadCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/battle_control/controllers/arena_load_ctrl.py", 
    "first_line": 16, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider", 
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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.entitiesFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.formatters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/impl.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.layoutManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.resourceManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.scale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.systemLocale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.tutorial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.uiLogger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.windowsManager

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_InjectComponentAdaptor__gui", 
    "_InjectComponentAdaptor__injected", 
    "_InjectComponentAdaptor__onViewStatusChanged", 
    "_InjectComponentAdaptor__view", 
    "_addInjectContentListeners", 
    "_createInjectView", 
    "_destroyInjected", 
    "_dispose", 
    "_injectView", 
    "_makeInjectView", 
    "_onPopulate", 
    "_populate", 
    "_removeInjectContentListeners", 
    "getInjectView", 
    "isFlashComponentRegistered", 
    "registerFlashComponent", 
    "unregisterFlashComponent"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged

- Kind: method
- Signature: (self, status)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "status"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._addInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 85, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._createInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 91, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._destroyInjected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._injectView

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor"
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._makeInjectView

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._onPopulate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._removeInjectContentListeners

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 88, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.getInjectView

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 58, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.isFlashComponentRegistered

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 52, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.registerFlashComponent

- Kind: method
- Signature: (self, component, alias, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "alias"
    ], 
    "code_flags": 16455, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.unregisterFlashComponent

- Kind: method
- Signature: (self, alias)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "alias"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/Scaleform/framework/entities/inject_component_adaptor.py", 
    "first_line": 55, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "CONFIGS", 
    "create", 
    "parse"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.create

- Kind: method
- Signature: (namingType, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "namingType"
    ], 
    "code_flags": 24647, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4728, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.parse

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/constants.py", 
    "first_line": 4739, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud._logger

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.getMasterVehicleInfo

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

### grinch.gui.Scaleform.daapi.view.battle.grinch_hud.isMastersSlave

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vInfo", 
      "sessionProvider"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "grinch/scripts/client/grinch/gui/Scaleform/daapi/view/battle/grinch_hud.py", 
    "first_line": 50, 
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

- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType.parse (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.BotNamingType — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent.hud (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudComponent — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initDamageIndicatorModel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initHomebaseMarkerModel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__initTeamScoreModel (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamPresentsPointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onTeamScoreUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehiclePointsUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__onVehicleStateUpdated (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setArenaPeriodPanelState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__setup (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._GrinchHudView__teamSortKey (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._finalize (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getEvents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._getListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._hasCapturableBases (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onArenaPeriodChange (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onHomebaseMarkerEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onLoading (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretDeployEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._onTurretStacksUpdatedEvent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView._updateHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.haveMissileEquipment (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.hideHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.showHint (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.updateMarkersCounter (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView.viewModel (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHudView — INHERITS → gui.shared.utils.MethodsRules.MethodsRules (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud._makeInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud.setPeriod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — INHERITS → gui.Scaleform.framework.entities.inject_component_adaptor.InjectComponentAdaptor (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — INHERITS → gui.battle_control.controllers.arena_load_ctrl.IArenaLoadCtrlListener (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.GrinchHud — INHERITS → gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideCountdown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.hideTotalTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setAdditionalInfo (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setCountdown (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setPeriod (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.setTotalTime (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView.updateBattleCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IAbstractPeriodView — INHERITS → gui.battle_control.controllers.period_ctrl.IPlayersPanelsSwitcher (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener.arenaLoadCompleted (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IArenaLoadCtrlListener — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.exit (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getCtx (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.start (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stop (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.battleCache (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.dynamic (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.invitations (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider.shared (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.fini (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.init (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.entitiesFactory (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.formatters (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.layoutManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.resourceManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.scale (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.systemLocale (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.tutorial (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.uiLogger (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader.windowsManager (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.IGuiLoader — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._InjectComponentAdaptor__onViewStatusChanged (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._addInjectContentListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._createInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._destroyInjected (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._dispose (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._makeInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._onPopulate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._populate (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._removeInjectContentListeners (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.getInjectView (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.isFlashComponentRegistered (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.registerFlashComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor.unregisterFlashComponent (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — DECLARES_PROPERTY → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor._injectView (Runtime property descriptor)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.InjectComponentAdaptor — INHERITS → gui.Scaleform.daapi.view.meta.InjectComponentMeta.InjectComponentMeta (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.create (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName — DECLARES_METHOD → grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName.parse (Runtime class dictionary)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud.LocalizableBotName — INHERITS → __builtin__.object (Runtime class __bases__)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud — IMPORTS → BigWorld (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud — IMPORTS → helpers.dependency (Runtime module namespace reference)
- grinch.gui.Scaleform.daapi.view.battle.grinch_hud — IMPORTS → logging (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:04:37Z | runtime_introspection | Read-only REPL inventory: 119 symbols and 121 relationships.
