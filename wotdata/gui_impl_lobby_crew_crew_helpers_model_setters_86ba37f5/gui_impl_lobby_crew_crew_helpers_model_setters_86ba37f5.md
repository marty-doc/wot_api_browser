# gui.impl.lobby.crew.crew_helpers.model_setters runtime API

- Module: gui.impl.lobby.crew.crew_helpers.model_setters
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:19:49Z
- Symbols: 86
- Resources: 0

## Runtime symbols

### gui.impl.lobby.crew.crew_helpers.model_setters

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 39, 
  "attribute_names": [
    "BARRACK_RECRUIT_BG_DYN", 
    "CrewConstants", 
    "CrewSkillListModel", 
    "CrewSkillModel", 
    "IItemsCache", 
    "ISpecialSoundCtrl", 
    "MAX_SKILLS_EFFICIENCY", 
    "MAX_SKILL_LEVEL", 
    "NPS", 
    "R", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SkillLvlFormatter", 
    "SkillProgressionModel", 
    "TYPE_CHECKING", 
    "TankmanCardState", 
    "TankmanKind", 
    "TankmanLocation", 
    "TankmanRole", 
    "chain", 
    "defaultdict", 
    "dependency", 
    "fillVehicleInfo", 
    "getCrewWidgetTmanSkillModelNPS", 
    "getIconBackground", 
    "getNewSkillCrewWidgetTmanSkillModelNPS", 
    "getTankmanSkill", 
    "getTmanNewSkillCount", 
    "ifWGMAvailableButtonUpdate", 
    "math", 
    "setRecruitTankmanModel", 
    "setReplacedTankmanModel", 
    "setSkillProgressionModel", 
    "setTankmanModel", 
    "setTankmanRestoreInfo", 
    "setTmanBonusSkillsModel", 
    "setTmanMajorSkillsModel", 
    "setTmanSkillsModel", 
    "skillModelSetup", 
    "time_utils"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "DONT_SHOW_LEVEL", 
    "MAX_BONUS_SKILLS_AMOUNT", 
    "MAX_FULL_SKILLS_FOR_DISCOUNT", 
    "MAX_MAJOR_SKILLS_AMOUNT", 
    "NEW_SKILL", 
    "NO_TANKMAN", 
    "SKILL_EFFICIENCY_MAX_LEVEL", 
    "SKILL_EFFICIENCY_UNTRAINED", 
    "SKILL_MAX_LEVEL", 
    "SKILL_MIN_LEVEL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/crew_constants.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBonusSkills", 
    "getBonusSkillsType", 
    "getMajorSkills", 
    "getMajorSkillsType", 
    "getSkillsEfficiency", 
    "setBonusSkills", 
    "setMajorSkills", 
    "setSkillsEfficiency"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_list_model.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getBonusSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_list_model.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getBonusSkillsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_list_model.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getMajorSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_list_model.py", 
    "first_line": 22, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getMajorSkillsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_list_model.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getSkillsEfficiency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_list_model.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setBonusSkills

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_list_model.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setMajorSkills

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_list_model.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setSkillsEfficiency

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_list_model.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_initialize", 
    "getCustomName", 
    "setCustomName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_model.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel.getCustomName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel.setCustomName

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/crew_skill_model.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "updateReason", 
      "diff", 
      "notify", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "True", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/__init__.py", 
    "first_line": 34, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "arenaMusicSetup", 
    "checkTagForSpecialVoice", 
    "getVoiceoverByTankmanTagOrVehicle", 
    "getVoiceoverSpecialModesByTag", 
    "setPlayerVehicle", 
    "specialVoice"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.arenaMusicSetup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.checkTagForSpecialVoice

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag

- Kind: method
- Signature: (self, tag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tag"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2449, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.setPlayerVehicle

- Kind: method
- Signature: (self, vehiclePublicInfo, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehiclePublicInfo", 
      "isPlayerVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/game_control.py", 
    "first_line": 2443, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.specialVoice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.MAX_SKILLS_EFFICIENCY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.MAX_SKILL_LEVEL

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.NPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SKILL_EFFICIENCY_UNTRAINED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "MAX_FRACTION", 
    "MIN_FRACTION", 
    "NDIG", 
    "_SkillLvlFormatter__lvlCost", 
    "_SkillLvlFormatter__residual", 
    "_SkillLvlFormatter__skillLvl", 
    "_cmp", 
    "formatLvl", 
    "formattedSkillLvl", 
    "intSkillLvl", 
    "isSkillLvl", 
    "lvlCostXp", 
    "makeRealLvl", 
    "realSkillLvl", 
    "residualXp", 
    "roundLvl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter._cmp

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.formatLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.formattedSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.intSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.isSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.lvlCostXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.makeRealLvl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.realSkillLvl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.residualXp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.roundLvl

- Kind: method
- Signature: (realNumber, ndig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "realNumber", 
      "ndig"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_formatters.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCurrentXpValue", 
    "getDiscountValue", 
    "getIsLocked", 
    "getIsMaxSkillLevel", 
    "getSkillProgress", 
    "getTotalXpValue", 
    "getZeroSkillsCount", 
    "setCurrentXpValue", 
    "setDiscountValue", 
    "setIsLocked", 
    "setIsMaxSkillLevel", 
    "setSkillProgress", 
    "setTotalXpValue", 
    "setZeroSkillsCount"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getCurrentXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getDiscountValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getIsLocked

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getIsMaxSkillLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getSkillProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getTotalXpValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getZeroSkillsCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setCurrentXpValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setDiscountValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setIsLocked

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setIsMaxSkillLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 73, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setSkillProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setTotalXpValue

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setZeroSkillsCount

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/crew/common/skill/skill_progression_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanCardState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "DISABLED", 
    "SELECTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanKind

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISMISSED", 
    "RECRUIT", 
    "TANKMAN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanLocation

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DISMISSED", 
    "INBARRACKS", 
    "INTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.TankmanRole

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ANY", 
    "COMMANDER", 
    "DRIVER", 
    "GUNNER", 
    "LOADER", 
    "RADIOMAN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.chain

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.defaultdict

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
  "attribute_count": 2, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.impl.lobby.crew.crew_helpers.model_setters.fillVehicleInfo

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehInfo", 
      "vehicle", 
      "separateIGRTag", 
      "tags"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/auxiliary/vehicle_helper.py", 
    "first_line": 15, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.getCrewWidgetTmanSkillModelNPS

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "tman", 
      "skill", 
      "role", 
      "level"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.getIconBackground

- Kind: function
- Signature: (resurceID=, dynIconName=, dynPath=ResAccessor(resId=36631, path=R.images.gui.maps.icons.tankmen.windows.recruits.r)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "resurceID", 
      "dynIconName", 
      "dynPath"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      "<default:_wulf.ResAccessor>"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/dialogs/recruit_window/recruit_dialog_utils.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.getNewSkillCrewWidgetTmanSkillModelNPS

- Kind: function
- Signature: (level=, isZero=False)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "level", 
      "isZero"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 221, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.getTankmanSkill

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "skillName", 
      "skillRole", 
      "tankman", 
      "proxy", 
      "customCrewName", 
      "level", 
      "tankmanRole"
    ], 
    "code_flags": 16459, 
    "defaults": [
      "", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/tankman_skill.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.getTmanNewSkillCount

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tankman", 
      "useOnlyFull", 
      "withFree"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_helpers.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.ifWGMAvailableButtonUpdate

- Kind: function
- Signature: (vm, itemsCache, button, checkIsPriceSelected)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vm", 
      "itemsCache", 
      "button", 
      "checkIsPriceSelected"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 282, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.setRecruitTankmanModel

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

### gui.impl.lobby.crew.crew_helpers.model_setters.setReplacedTankmanModel

- Kind: function
- Signature: (tm, tman, tmanNativeVeh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tm", 
      "tman", 
      "tmanNativeVeh"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.setSkillProgressionModel

- Kind: function
- Signature: (vm, tankman, skillIndex, isZero)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vm", 
      "tankman", 
      "skillIndex", 
      "isZero"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 289, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.setTankmanModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "tm", 
      "tman", 
      "tmanNativeVeh", 
      "tmanVeh"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.setTankmanRestoreInfo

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

### gui.impl.lobby.crew.crew_helpers.model_setters.setTmanBonusSkillsModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "listVM", 
      "tman", 
      "bonusSlotsLevels", 
      "selectedRole", 
      "selectedSkills"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.setTmanMajorSkillsModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "listVM", 
      "tman", 
      "useOnlyFull", 
      "possibleSkillsLevels", 
      "customCrewName", 
      "isRecruit"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 132, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.setTmanSkillsModel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "sm", 
      "tman", 
      "useOnlyFull", 
      "possibleSkillsLevels", 
      "fillBonusSkills", 
      "isRecruit", 
      "compVeh", 
      "customCrewName"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False", 
      "", 
      "True", 
      "False", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/model_setters.py", 
    "first_line": 79, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.crew.crew_helpers.model_setters.skillModelSetup

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "model", 
      "customGetters", 
      "checkIrrelevant"
    ], 
    "code_flags": 75, 
    "defaults": [
      "", 
      "True"
    ], 
    "filename": "scripts/client/gui/impl/lobby/crew/crew_helpers/skill_model_setup.py", 
    "first_line": 128, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getBonusSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getMajorSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getMajorSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.getSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setBonusSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setMajorSkills (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel.setSkillsEfficiency (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillListModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel.getCustomName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel.setCustomName (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.CrewSkillModel — INHERITS → gui.impl.gen.view_models.views.lobby.crew.common.skill.skill_model.SkillModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.checkTagForSpecialVoice (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.getVoiceoverByTankmanTagOrVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.getVoiceoverSpecialModesByTag (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.setPlayerVehicle (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.arenaMusicSetup (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl.specialVoice (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.ISpecialSoundCtrl — INHERITS → skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter._cmp (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.formatLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.makeRealLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.roundLvl (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.formattedSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.intSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.isSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.lvlCostXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.realSkillLvl (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — DECLARES_PROPERTY → gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter.residualXp (Runtime property descriptor)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillLvlFormatter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getCurrentXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getDiscountValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getIsLocked (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getIsMaxSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getTotalXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.getZeroSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setCurrentXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setDiscountValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setIsLocked (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setIsMaxSkillLevel (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setSkillProgress (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setTotalXpValue (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — DECLARES_METHOD → gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel.setZeroSkillsCount (Runtime class dictionary)
- gui.impl.lobby.crew.crew_helpers.model_setters.SkillProgressionModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanCardState — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanKind — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanLocation — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.TankmanRole — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.crew.crew_helpers.model_setters — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.model_setters — IMPORTS → helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.crew.crew_helpers.model_setters — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:19:49Z | runtime_introspection | Read-only REPL inventory: 86 symbols and 67 relationships.
