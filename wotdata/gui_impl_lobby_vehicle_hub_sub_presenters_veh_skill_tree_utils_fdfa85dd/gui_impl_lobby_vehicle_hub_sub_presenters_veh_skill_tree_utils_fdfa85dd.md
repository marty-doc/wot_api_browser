# gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils runtime API

- Module: gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:24:55Z
- Symbols: 130
- Resources: 0

## Runtime symbols

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 36, 
  "attribute_names": [
    "BonusUIPacker", 
    "CustomizationBonusUIPacker", 
    "CustomizationTooltipContext", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "PrestigeBonusContext", 
    "PrestigeCustomizationBonusUIPacker", 
    "PrestigeCustomizationTooltipBonusUIPacker", 
    "R", 
    "RewardsSlotModel", 
    "RewardsSlotTooltipModel", 
    "Status", 
    "TOOLTIPS_CONSTANTS", 
    "TooltipData", 
    "Type", 
    "VehicleState", 
    "absolute_import", 
    "backport", 
    "constructNodeUiId", 
    "deconstructNodeUiId", 
    "dependency", 
    "fillNodeModel", 
    "fillStringsArray", 
    "getCheapestAvailablePerk", 
    "getDefaultBonusPackersMap", 
    "getEliteExpirience", 
    "getFullProgressionState", 
    "getItemTypeID", 
    "getNationLessName", 
    "getNonQuestBonuses", 
    "getPrestigeBonus", 
    "getVehSkillTreeRewardTooltipViewBonusPacker", 
    "getVehSkillTreeRewardViewBonusPacker", 
    "namedtuple", 
    "typing", 
    "vehicles"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusPacker", 
    "getContentId", 
    "getPackers", 
    "getToolTip", 
    "pack"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker._getBonusPacker

- Kind: method
- Signature: (self, bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getContentId

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1393, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getPackers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1378, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getToolTip

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1385, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.pack

- Kind: method
- Signature: (self, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 1370, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_getToolTip", 
    "_getToolTipData", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getContentId

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 853, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 832, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getToolTipData

- Kind: method
- Signature: (cls, itemCustomization)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "itemCustomization"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._pack

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

CustomizationTooltipContext(itemCD, vehicleIntCD, showInventoryBlock, level, showOnlyProgressBlock, skipQuestValidation, context)

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "context", 
    "itemCD", 
    "level", 
    "showInventoryBlock", 
    "showOnlyProgressBlock", 
    "skipQuestValidation", 
    "vehicleIntCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new CustomizationTooltipContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new CustomizationTooltipContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.context

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.itemCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.showInventoryBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.showOnlyProgressBlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.skipQuestValidation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.vehicleIntCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 53, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache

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

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

PrestigeBonusContext(vehCD, level, state)

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "state", 
    "vehCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new PrestigeBonusContext object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new PrestigeBonusContext object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.state

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.vehCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrestigeCustomizationBonusUIPacker__itemsCache", 
    "_getBonusModel", 
    "_getToolTip", 
    "_getToolTipData", 
    "_packSingleBonus", 
    "getTextInfoByItemTypeID"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getToolTip

- Kind: method
- Signature: (cls, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "cls", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getToolTipData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "itemCustomization", 
      "vehCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1"
    ], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker.getTextInfoByItemTypeID

- Kind: method
- Signature: (itemTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "itemTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.CustomizationBonusUIPacker"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker._getBonusModel

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "cls"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker._packSingleBonus

- Kind: method
- Signature: (cls, bonus, item, label)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "bonus", 
      "item", 
      "label"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getHasPreview", 
    "getLevel", 
    "getRarity", 
    "getState", 
    "getSubtitle", 
    "getTitle", 
    "setHasPreview", 
    "setLevel", 
    "setRarity", 
    "setState", 
    "setSubtitle", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 83, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getHasPreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 61, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getSubtitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setHasPreview

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setRarity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setState

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 76, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setSubtitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/vehicle_hub/views/sub_models/veh_skill_tree/rewards_slot_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getRarity", 
    "getSubtitle", 
    "getTitle", 
    "setDescription", 
    "setRarity", 
    "setSubtitle", 
    "setTitle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py", 
    "first_line": 37, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py", 
    "first_line": 45, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getSubtitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getTitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setRarity

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py", 
    "first_line": 49, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setSubtitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setTitle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/gen/view_models/views/lobby/veh_skill_tree/tooltips/rewards_slot_tooltip_model.py", 
    "first_line": 25, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Status

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "DEFAULT", 
    "RESEARCHED", 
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

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TOOLTIPS_CONSTANTS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 415, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUS

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TooltipData(tooltip, isSpecial, specialAlias, specialArgs, isWulfTooltip)

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isSpecial", 
    "isWulfTooltip", 
    "specialAlias", 
    "specialArgs", 
    "tooltip"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "t"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 345, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TooltipData object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "cls", 
      "iterable", 
      "new", 
      "len"
    ], 
    "code_flags": 67, 
    "defaults": [
      "<default:__builtin__.builtin_function_or_method>", 
      "<default:__builtin__.builtin_function_or_method>"
    ], 
    "filename": "<string>", 
    "first_line": 12, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TooltipData object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "_self"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "<string>", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.isWulfTooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.specialAlias

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.specialArgs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.tooltip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Type

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "COMMON", 
    "FINAL", 
    "GHOST", 
    "MAJOR", 
    "SPECIAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_VehicleState__getDefaultDisabledSwitchesState", 
    "_VehicleState__getDefaultFeaturesState", 
    "_VehicleState__getDefaultPairsState", 
    "_VehicleState__getDefaultUnlocksState", 
    "_disabledSwitches", 
    "_features", 
    "_pairs", 
    "_unlocks", 
    "addDisabledSwitch", 
    "addFeature", 
    "addUnlock", 
    "clean", 
    "disabledSwitches", 
    "features", 
    "getDefaultState", 
    "getPair", 
    "hasFeature", 
    "isEmpty", 
    "isResearchedTree", 
    "isSwitchDisabled", 
    "isUnlocked", 
    "pairs", 
    "removeDisabledSwitch", 
    "removeFeature", 
    "removePair", 
    "removeUnlock", 
    "setPair", 
    "toActionCDs", 
    "toBattleActionCDsPack", 
    "toRawData", 
    "toggleSwitchLayout", 
    "unlocks"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultDisabledSwitchesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 456, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultFeaturesState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 452, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultPairsState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultUnlocksState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.clean

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "removeUnlocks", 
      "removePairs", 
      "removeFeatures", 
      "removeDisabledSwitches"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "True", 
      "True", 
      "True"
    ], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 386, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.disabledSwitches

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.features

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.getDefaultState

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.getPair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 371, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.hasFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isResearchedTree

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isUnlocked

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.pairs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeDisabledSwitch

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 352, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeFeature

- Kind: method
- Signature: (self, featureID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removePair

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 374, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeUnlock

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.setPair

- Kind: method
- Signature: (self, stepID, pairTypeID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "stepID", 
      "pairTypeID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 368, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toActionCDs

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toBattleActionCDsPack

- Kind: method
- Signature: (self, tree)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tree"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toRawData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 421, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toggleSwitchLayout

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/post_progression_common.py", 
    "first_line": 429, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.unlocks

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState"
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.constructNodeUiId

- Kind: function
- Signature: (uniqueId, nodeId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "uniqueId", 
      "nodeId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 244, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.deconstructNodeUiId

- Kind: function
- Signature: (uniqueId, nodeUiId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "uniqueId", 
      "nodeUiId"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.fillNodeModel

- Kind: function
- Signature: (nodeVM, step, nodeStatus, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "nodeVM", 
      "step", 
      "nodeStatus", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.fillStringsArray

- Kind: function
- Signature: (strings, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "strings", 
      "array"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/frameworks/wulf/view/array.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getCheapestAvailablePerk

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 201, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getDefaultBonusPackersMap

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
    "filename": "scripts/client/gui/shared/missions/packers/bonus.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getEliteExpirience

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

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getFullProgressionState

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 190, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getItemTypeID

- Kind: function
- Signature: (bonusName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "bonusName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 147, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getNationLessName

- Kind: function
- Signature: (vehicleName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehicleName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getNonQuestBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "name", 
      "value", 
      "bonusesDict", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/server_events/bonuses.py", 
    "first_line": 3976, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getPrestigeBonus

- Kind: function
- Signature: (milestones, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "milestones", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getVehSkillTreeRewardTooltipViewBonusPacker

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
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.getVehSkillTreeRewardViewBonusPacker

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
    "filename": "scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/veh_skill_tree/utils.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.namedtuple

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
    "filename": "scripts/common/BWAutoImport.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getContentId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getPackers (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.getToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker.pack (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.BonusUIPacker — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getContentId (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._pack (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.context (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.itemCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.level (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.showInventoryBlock (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.showOnlyProgressBlock (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.skipQuestValidation (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext.vehicleIntCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.CustomizationTooltipContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.level (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.state (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext.vehCD (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeBonusContext — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getToolTip (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._getToolTipData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker.getTextInfoByItemTypeID (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker._getBonusModel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker._packSingleBonus (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.PrestigeCustomizationTooltipBonusUIPacker — INHERITS → gui.shared.missions.packers.bonus.CustomizationBonusUIPacker (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getHasPreview (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getRarity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getSubtitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setHasPreview (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setLevel (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setRarity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setSubtitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getRarity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getSubtitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.getTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setRarity (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setSubtitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel.setTitle (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.RewardsSlotTooltipModel — INHERITS → gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Status — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TOOLTIPS_CONSTANTS — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._asdict (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._make (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData._replace (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.isSpecial (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.isWulfTooltip (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.specialAlias (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.specialArgs (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData.tooltip (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.TooltipData — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.Type — INHERITS → enum.Enum (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultDisabledSwitchesState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultFeaturesState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultPairsState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState._VehicleState__getDefaultUnlocksState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addDisabledSwitch (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addFeature (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.addUnlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.clean (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.getDefaultState (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.getPair (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.hasFeature (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isEmpty (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isResearchedTree (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isSwitchDisabled (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.isUnlocked (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeDisabledSwitch (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeFeature (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removePair (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.removeUnlock (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.setPair (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toActionCDs (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toBattleActionCDsPack (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toRawData (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_METHOD → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.toggleSwitchLayout (Runtime class dictionary)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.disabledSwitches (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.features (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.pairs (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — DECLARES_PROPERTY → gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState.unlocks (Runtime property descriptor)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils.VehicleState — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.veh_skill_tree.utils — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:24:55Z | runtime_introspection | Read-only REPL inventory: 130 symbols and 118 relationships.
