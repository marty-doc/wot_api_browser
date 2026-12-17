# last_stand.gui.impl.lobby.crew.ls_crew_presenter runtime API

- Module: last_stand.gui.impl.lobby.crew.ls_crew_presenter
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T13:00:27Z
- Symbols: 48
- Resources: 0

## Runtime symbols

### last_stand.gui.impl.lobby.crew.ls_crew_presenter

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "CrewPresenter", 
    "LSCrewPresenter", 
    "MAX_SKILL_LEVEL", 
    "absolute_import", 
    "checkForTags", 
    "g_currentVehicle"
  ]
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
  "attribute_names": [
    "_CrewPresenter__addBonusSkills", 
    "_CrewPresenter__addMajorSkills", 
    "_CrewPresenter__addPerkModel", 
    "_CrewPresenter__addSkills", 
    "_CrewPresenter__buildConfirmationMessage", 
    "_CrewPresenter__calcOptDeviceBonuses", 
    "_CrewPresenter__calcVehicleBonusDetails", 
    "_CrewPresenter__calcVehicleBooster", 
    "_CrewPresenter__createVehicleBonusDetail", 
    "_CrewPresenter__findLessMasteredTman", 
    "_CrewPresenter__getIdleCrewState", 
    "_CrewPresenter__getPerkState", 
    "_CrewPresenter__getVehicleCrewBoosters", 
    "_CrewPresenter__idleCrewXPUpdated", 
    "_CrewPresenter__isTankmanTrainedForVehicle", 
    "_CrewPresenter__itemsCache", 
    "_CrewPresenter__lobbyContext", 
    "_CrewPresenter__onAccelerateCrewTrainingConfirmed", 
    "_CrewPresenter__onCacheResync", 
    "_CrewPresenter__onDogMoreInfoClick", 
    "_CrewPresenter__onOpenBarracks", 
    "_CrewPresenter__onOpenCrew", 
    "_CrewPresenter__onToggleAcceleratedTraining", 
    "_CrewPresenter__onToggleIntensiveTraining", 
    "_CrewPresenter__onVehicleChanged", 
    "_CrewPresenter__onWotPlusStatusChanged", 
    "_CrewPresenter__setBrotherhoodBonus", 
    "_CrewPresenter__setCommanderBonus", 
    "_CrewPresenter__setEquipmentsBonuses", 
    "_CrewPresenter__updateAcceleratedTraining", 
    "_CrewPresenter__updateCrewModel", 
    "_CrewPresenter__updateIntensiveTraining", 
    "_CrewPresenter__updateModel", 
    "_CrewPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createTankmanModel", 
    "_getCallbacks", 
    "_getCrewPanelState", 
    "_getEvents", 
    "_onConfigModelUpdated", 
    "_onLoading", 
    "appLoader", 
    "createToolTip", 
    "createToolTipContent", 
    "finalize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addBonusSkills

- Kind: method
- Signature: (self, tman, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tman", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 599, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addMajorSkills

- Kind: method
- Signature: (self, tman, model)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "tman", 
      "model"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addPerkModel

- Kind: method
- Signature: (self, skill, state, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "skill", 
      "state", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addSkills

- Kind: method
- Signature: (self, tman, skills, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "tman", 
      "skills", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__buildConfirmationMessage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 300, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcOptDeviceBonuses

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 543, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBonusDetails

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBooster

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__createVehicleBonusDetail

- Kind: method
- Signature: (self, name, bonusType, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "name", 
      "bonusType", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 644, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__findLessMasteredTman

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 434, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getIdleCrewState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getPerkState

- Kind: method
- Signature: (skill, tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "skill", 
      "tman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getVehicleCrewBoosters

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 503, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__idleCrewXPUpdated

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle

- Kind: method
- Signature: (tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed

- Kind: method
- Signature: (*kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16415, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/decorators.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onCacheResync

- Kind: method
- Signature: (self, reason, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "reason", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onDogMoreInfoClick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onOpenBarracks

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onOpenCrew

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 392, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onToggleIntensiveTraining

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 24607, 
    "defaults": [], 
    "filename": "scripts/common/wg_async.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onVehicleChanged

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onWotPlusStatusChanged

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 343, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setBrotherhoodBonus

- Kind: method
- Signature: (self, model, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 651, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setCommanderBonus

- Kind: method
- Signature: (self, model, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "model", 
      "tankman"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 662, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setEquipmentsBonuses

- Kind: method
- Signature: (self, man, tankman, battleBoosterBonus, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "man", 
      "tankman", 
      "battleBoosterBonus", 
      "vehicleBonusDetails", 
      "vehicleCrewBoosterBonusDetails", 
      "optDeviceBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 669, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateAcceleratedTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateCrewModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateIntensiveTraining

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._createTankmanModel

- Kind: method
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tman", 
      "battleBoosterBonus", 
      "isQuickTrainingEnabled", 
      "vehicleBonusDetails", 
      "vehicleCrewBoosterBonusDetails", 
      "optDeviceBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 195, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getCrewPanelState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 203, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._onConfigModelUpdated

- Kind: method
- Signature: (self, gpKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "gpKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 410, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "event"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 115, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "event", 
      "contentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/hangar/presenters/crew_presenter.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter"
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createTankmanModel"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter"
  ]
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter._createTankmanModel

- Kind: method
- Signature: (self, tman, battleBoosterBonus, isQuickTrainingEnabled, vehicleBonusDetails, vehicleCrewBoosterBonusDetails, optDeviceBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "tman", 
      "battleBoosterBonus", 
      "isQuickTrainingEnabled", 
      "vehicleBonusDetails", 
      "vehicleCrewBoosterBonusDetails", 
      "optDeviceBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "last_stand/scripts/client/last_stand/gui/impl/lobby/crew/ls_crew_presenter.py", 
    "first_line": 11, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.checkForTags

- Kind: function
- Signature: (vTags, tags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vTags", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 399, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### last_stand.gui.impl.lobby.crew.ls_crew_presenter.g_currentVehicle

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

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addBonusSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addMajorSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addPerkModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__addSkills (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__buildConfirmationMessage (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcOptDeviceBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBonusDetails (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__calcVehicleBooster (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__createVehicleBonusDetail (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__findLessMasteredTman (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getIdleCrewState (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getPerkState (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__getVehicleCrewBoosters (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__idleCrewXPUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__isTankmanTrainedForVehicle (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onAccelerateCrewTrainingConfirmed (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onCacheResync (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onDogMoreInfoClick (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onOpenBarracks (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onOpenCrew (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onToggleAcceleratedTraining (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onToggleIntensiveTraining (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onVehicleChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setBrotherhoodBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setCommanderBonus (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__setEquipmentsBonuses (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateAcceleratedTraining (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateCrewModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateIntensiveTraining (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._CrewPresenter__updateModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._createTankmanModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getCallbacks (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getCrewPanelState (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._getEvents (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._onConfigModelUpdated (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter._onLoading (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.createToolTip (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.createToolTipContent (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.finalize (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — DECLARES_PROPERTY → last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter.viewModel (Runtime property descriptor)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.CrewPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter — DECLARES_METHOD → last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter._createTankmanModel (Runtime class dictionary)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter.LSCrewPresenter — INHERITS → gui.impl.lobby.hangar.presenters.crew_presenter.CrewPresenter (Runtime class __bases__)
- last_stand.gui.impl.lobby.crew.ls_crew_presenter — EXPOSES_RUNTIME_INSTANCE → CurrentVehicle._CurrentVehicle (Instance found in module global namespace)

## Unknowns and follow-up


## Evidence

- 2026-12-17T13:00:27Z | runtime_introspection | Read-only REPL inventory: 48 symbols and 45 relationships.
