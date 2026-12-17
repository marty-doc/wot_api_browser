# gui.shared.items_parameters.params_helper runtime API

- Module: gui.shared.items_parameters.params_helper
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:22Z
- Symbols: 147
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.params_helper

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 108, 
  "attribute_names": [
    "AUTO_RELOAD_PROP_NAME", 
    "AUTO_SHOOT_CLIP_FIRE_RATE", 
    "AVG_DAMAGE_PER_SECOND", 
    "BURST_FIRE_RATE", 
    "CHASSIS_REPAIR_TIME", 
    "CONDITIONAL_BONUSES", 
    "CONTINUOUS_SHOTS_PER_MINUTE", 
    "CREW_MASTERY_BONUSES", 
    "DUAL_ACCURACY_COOLING_DELAY", 
    "DUAL_GUN_CHARGE_TIME", 
    "EXTRA_ARMOR_PARAMS", 
    "EXTRA_CAMOUFLAGE_PARAMS", 
    "EXTRA_MOBILITY_PARAMS", 
    "EXTRA_PARAMS_GROUP", 
    "EXTRA_POWER_PARAMS", 
    "EXTRA_VISIBILITY_PARAMS", 
    "GUI_ITEM_TYPE", 
    "GUI_SETTINGS", 
    "HANGAR_ALIASES", 
    "HIDDEN_PARAM_DEFAULTS", 
    "IGuiItemsFactory", 
    "ITEM_TYPES", 
    "ItemsComparator", 
    "KPI", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MAX_RELATIVE_VALUE", 
    "MAX_STEERING_LOCK_ANGLE", 
    "NORMALIZATION_ANGLE", 
    "PARAMS_GROUPS", 
    "PARAM_STATE", 
    "RELATIVE_ARMOR_PARAMS", 
    "RELATIVE_CAMOUFLAGE_PARAMS", 
    "RELATIVE_MOBILITY_PARAMS", 
    "RELATIVE_PARAMS", 
    "RELATIVE_POWER_PARAMS", 
    "RELATIVE_VISIBILITY_PARAMS", 
    "ROCKET_ACCELERATION_ENGINE_POWER", 
    "ROCKET_ACCELERATION_REUSE_AND_DURATION", 
    "ROCKET_ACCELERATION_SPEED_LIMITS", 
    "SHELL_LOADING_TIME_PROP_NAME", 
    "SHOT_DISPERSION_ANGLE", 
    "SimplifiedBarVO", 
    "TEMPERATURE_AVG_DAMAGE_PER_MINUTE", 
    "TEMPERATURE_RELOAD_TIME", 
    "TURBOSHAFT_ENGINE_POWER", 
    "TURBOSHAFT_INVISIBILITY_MOVING_FACTOR", 
    "TURBOSHAFT_INVISIBILITY_STILL_FACTOR", 
    "TURBOSHAFT_SPEED_MODE_SPEED", 
    "TURBOSHAFT_SWITCH_TIME", 
    "TWIN_GUN_SWITCH_FIRE_MODE_TIME", 
    "TWIN_GUN_TOP_SPEED", 
    "VehParamsBaseGenerator", 
    "VehiclesComparator", 
    "WHEELED_SPEED_MODE_SPEED", 
    "_ITEM_TYPE_HANDLERS", 
    "_PARAMS_WITH_AVAILABLE_ZERO_VALUES", 
    "_STATE_TO_HIGHLIGHT", 
    "_getIdealCrewVehicle", 
    "_getParamsProvider", 
    "absolute_import", 
    "artifactComparator", 
    "artifactRemovedComparator", 
    "camouflageComparator", 
    "chain", 
    "copy", 
    "dependency", 
    "findFirst", 
    "first", 
    "g_paramsCache", 
    "get", 
    "getBasicShell", 
    "getCommonParam", 
    "getCompatibles", 
    "getGroupBonuses", 
    "getParameters", 
    "getSiegeDescrShot", 
    "getSituationalParams", 
    "getSkillsDiff", 
    "hasGroupPenalties", 
    "hasNegativeEffect", 
    "hasPositiveEffect", 
    "hasSituationalEffect", 
    "isAppropriateVehicle", 
    "isSituationalBonus", 
    "isValidEmptyValue", 
    "itemOnVehicleComparator", 
    "itemsComparator", 
    "itervalues", 
    "lackVehicleSteeringAngles", 
    "module_params", 
    "params", 
    "postProgressionVehiclesComparator", 
    "previewNoSkillsVehiclesComparator", 
    "previewVehiclesComparator", 
    "range", 
    "shellComparator", 
    "shellModesComparator", 
    "shellOnVehicleComparator", 
    "shell_params", 
    "similarCrewComparator", 
    "skillOnSimilarCrewComparator", 
    "tankSetupVehiclesComparator", 
    "typing", 
    "updateCrewBonus", 
    "vehicles", 
    "vehiclesComparator"
  ]
}

### gui.shared.items_parameters.params_helper.AUTO_RELOAD_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.AUTO_SHOOT_CLIP_FIRE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.AVG_DAMAGE_PER_SECOND

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.BURST_FIRE_RATE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.CHASSIS_REPAIR_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.CONTINUOUS_SHOTS_PER_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.DUAL_ACCURACY_COOLING_DELAY

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.DUAL_GUN_CHARGE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.GUI_ITEM_TYPE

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

### gui.shared.items_parameters.params_helper.GUI_SETTINGS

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

### gui.shared.items_parameters.params_helper.HANGAR_ALIASES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 52, 
  "attribute_names": [
    "ALERT_MESSAGE_BLOCK", 
    "AMMUNITION_PANEL", 
    "AMMUNITION_PANEL_INJECT", 
    "AMMUNITION_SETUP_VIEW_INJECT", 
    "AMMUNITION_SETUP_VIEW_VEHICLE_PARAMS", 
    "BATTLEPASS_TANK_CAROUSEL", 
    "BATTLE_MATTERS_ENTRY_POINT", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CAROUSEL_EVENT_ENTRY_HOLDER", 
    "CHALLENGES_EVENT_BANNER", 
    "CREW_PANEL_INJECT", 
    "EPICBATTLE_TANK_CAROUSEL", 
    "EPIC_PRIME_TIME", 
    "EPIC_WIDGET", 
    "EVENT_BAN_INFO_COMPONENT", 
    "EVENT_COINS_COMPONENT", 
    "EVENT_CREW_BOOSTER_COMPONENT", 
    "EVENT_CREW_HEALING_COMPONENT", 
    "EVENT_QUESTS_COMPONENT", 
    "EVENT_TANK_RENT_COMPONENT", 
    "HE20_EVENT_ENTRY_POINT", 
    "HEADER", 
    "LIVE_OPS_WEB_EVENTS_ENTRY_POINT", 
    "MAPBOX_TANK_CAROUSEL", 
    "PERSONAL_RESERVES_WIDGET_INJECT", 
    "PLAYER_SATISFACTION_WIDGET", 
    "POST_PROGRESSION_CMP_INJECT", 
    "POST_PROGRESSION_INJECT", 
    "POST_PROGRESSION_VEHICLE_PARAMS", 
    "POST_PROGRESSION_VIEW", 
    "PRESTIGE_PROGRESS_WIDGET", 
    "PROGRESSIVE_REWARD_WIDGET", 
    "RANKED_PRIME_TIME", 
    "RANKED_TANK_CAROUSEL", 
    "RANKED_WIDGET", 
    "RESEARCH_PANEL", 
    "RESOURCE_WELL_EVENT_BANNER", 
    "SENIORITY_AWARDS_EVENT_BANNER", 
    "STRONGHOLD_EVENT_BANNER", 
    "TANK_CAROUSEL", 
    "TANK_CAROUSEL_UI", 
    "VEHICLE_PARAMETERS", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_MIXED", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NEGATIVE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_NONE", 
    "VEH_PARAM_RENDERER_HIGHLIGHT_POSITIVE", 
    "VEH_PARAM_RENDERER_STATE_ADVANCED", 
    "VEH_PARAM_RENDERER_STATE_EXTRA", 
    "VEH_PARAM_RENDERER_STATE_LINE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SEPARATOR", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_BOTTOM", 
    "VEH_PARAM_RENDERER_STATE_SIMPLE_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 23, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "playerDBID", 
      "rated7x7Seasons"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 77, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "descriptor", 
      "proxy", 
      "extraData", 
      "receivedBadges"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 38, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 29, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 32, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemTypeIdx", 
      "compactDecrs", 
      "proxy"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 26, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "lootBoxID", 
      "lootBoxConfig", 
      "count"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 41, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "count", 
      "proxy", 
      "isBoughtForCredits"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 35, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 8, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "vehicle", 
      "dismissedAt", 
      "proxy", 
      "vehicleSlotIdx", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "-1", 
      "", 
      "", 
      "", 
      "-1", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 67, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "tmanDescr", 
      "tankmanDossierDescr", 
      "extDossier", 
      "playerDBID", 
      "currentVehicleItem"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehIntCD", 
      "state", 
      "vehType"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "strCompactDescr", 
      "inventoryID", 
      "typeCompDescr", 
      "proxy", 
      "extData", 
      "invData"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "-1", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 48, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "dossier", 
      "vehTypeCompDescr", 
      "playerDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 54, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 44, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 57, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.IGuiItemsFactory", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "intCompactDescr", 
      "proxy", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/shared/gui_items.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.ITEM_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    {
      "name": "shell", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "pet", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleChassis", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "optionalDevice", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleRadio", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "customizationItem", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleEngine", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "equipment", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleTurret", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleGun", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicleFuelTank", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "vehicle", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewBook", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "tankman", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "crewSkin", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.ITEM_TYPES"
}

### gui.shared.items_parameters.params_helper.ItemsComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPenaltiesAndBonuses", 
    "getAllDifferentParams", 
    "getExtendedData", 
    "getPenalties"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params_helper.ItemsComparator._getPenaltiesAndBonuses

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.ItemsComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.ItemsComparator.getAllDifferentParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.ItemsComparator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.ItemsComparator.getExtendedData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.ItemsComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "hasNormalization"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.ItemsComparator.getPenalties

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.ItemsComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "Name", 
    "Type", 
    "_KPI__isDebuff", 
    "_KPI__isSituational", 
    "_KPI__name", 
    "_KPI__specValue", 
    "_KPI__type", 
    "_KPI__value", 
    "_KPI__vehicleTypes", 
    "getDescriptionR", 
    "getLongDescriptionR", 
    "isDebuff", 
    "isPositive", 
    "name", 
    "situational", 
    "specValue", 
    "type", 
    "value", 
    "vehicleTypes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params_helper.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.KPI", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/__init__.py", 
    "first_line": 623, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

### gui.shared.items_parameters.params_helper.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

### gui.shared.items_parameters.params_helper.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

### gui.shared.items_parameters.params_helper.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

### gui.shared.items_parameters.params_helper.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

### gui.shared.items_parameters.params_helper.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

### gui.shared.items_parameters.params_helper.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

### gui.shared.items_parameters.params_helper.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.KPI"
}

### gui.shared.items_parameters.params_helper.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "tags"
    ], 
    "code_flags": 81987, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params_helper.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "msg"
    ], 
    "code_flags": 81999, 
    "defaults": [], 
    "filename": "scripts/common/debug_utils.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params_helper.MAX_RELATIVE_VALUE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.items_parameters.params_helper.MAX_STEERING_LOCK_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.NORMALIZATION_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.PARAM_STATE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BETTER", 
    "NORMAL", 
    "NOT_APPLICABLE", 
    "SITUATIONAL", 
    "WORSE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params_helper.ROCKET_ACCELERATION_ENGINE_POWER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.ROCKET_ACCELERATION_REUSE_AND_DURATION

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.ROCKET_ACCELERATION_SPEED_LIMITS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.SHELL_LOADING_TIME_PROP_NAME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.SHOT_DISPERSION_ANGLE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.SimplifiedBarVO

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.items_parameters.params_helper.TEMPERATURE_AVG_DAMAGE_PER_MINUTE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.TEMPERATURE_RELOAD_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.TURBOSHAFT_ENGINE_POWER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.TURBOSHAFT_INVISIBILITY_MOVING_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.TURBOSHAFT_INVISIBILITY_STILL_FACTOR

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.TURBOSHAFT_SPEED_MODE_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.TURBOSHAFT_SWITCH_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.TWIN_GUN_SWITCH_FIRE_MODE_TIME

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.TWIN_GUN_TOP_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "_getExtraParams", 
    "_getHighlightType", 
    "_isExtraParamEnabled", 
    "_isHiddenBooster", 
    "_makeAdvancedParamVO", 
    "_makeExtraAdditionalBlock", 
    "_makeExtraParamVO", 
    "_makeLineSeparator", 
    "_makeSeparator", 
    "_makeSimpleParamBottomVO", 
    "_makeSimpleParamHeaderVO", 
    "getFormattedParams", 
    "processDiffParams"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._getExtraParams

- Kind: method
- Signature: (self, comparator, groupName, diffParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "comparator", 
      "groupName", 
      "diffParams"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 730, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._getHighlightType

- Kind: method
- Signature: (self, comparator, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "comparator", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 778, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._isExtraParamEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 713, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._isHiddenBooster

- Kind: method
- Signature: (self, vehicle, extraParamName, paramValue, installedBoosters)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "vehicle", 
      "extraParamName", 
      "paramValue", 
      "installedBoosters"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 716, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeAdvancedParamVO

- Kind: method
- Signature: (self, param, parentID, highlight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "param", 
      "parentID", 
      "highlight"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 796, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeExtraAdditionalBlock

- Kind: method
- Signature: (self, paramID, parentID, tooltip)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "paramID", 
      "parentID", 
      "tooltip"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 805, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeExtraParamVO

- Kind: method
- Signature: (self, param, parentID, highlight)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "param", 
      "parentID", 
      "highlight"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 799, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeLineSeparator

- Kind: method
- Signature: (self, parentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 811, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSeparator

- Kind: method
- Signature: (self, parentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "parentID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSimpleParamBottomVO

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "param", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 802, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSimpleParamHeaderVO

- Kind: method
- Signature: (self, param, isOpen, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "param", 
      "isOpen", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator.getFormattedParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "comparator", 
      "expandedGroups", 
      "vehIntCD", 
      "diffParams", 
      "hasNormalization"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehParamsBaseGenerator.processDiffParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehParamsBaseGenerator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "comparator", 
      "expandedGroups"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehiclesComparator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_VehiclesComparator__getConditionalBonuses", 
    "_VehiclesComparator__getCurrentParamBonuses", 
    "_VehiclesComparator__getPossibleParamBonuses", 
    "_VehiclesComparator__getUnmatchedDependency", 
    "_getPenaltiesAndBonuses", 
    "getExtendedData", 
    "getPenalties", 
    "hasBonusOfType"
  ], 
  "bases": [
    "gui.shared.items_parameters.comparator.ItemsComparator"
  ]
}

### gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getConditionalBonuses

- Kind: method
- Signature: (self, paramName, possibleBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "possibleBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getCurrentParamBonuses

- Kind: method
- Signature: (self, paramName, possibleBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "possibleBonuses"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getPossibleParamBonuses

- Kind: method
- Signature: (self, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 303, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getUnmatchedDependency

- Kind: method
- Signature: (self, paramName, activeBonuses, bonus)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "paramName", 
      "activeBonuses", 
      "bonus"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehiclesComparator._getPenaltiesAndBonuses

- Kind: method
- Signature: (self, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 290, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehiclesComparator.getExtendedData

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "paramName", 
      "hasNormalization"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehiclesComparator.getPenalties

- Kind: method
- Signature: (self, paramName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.VehiclesComparator.hasBonusOfType

- Kind: method
- Signature: (self, bnsType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.VehiclesComparator", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "bnsType"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/comparator.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.WHEELED_SPEED_MODE_SPEED

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.items_parameters.params_helper._getIdealCrewVehicle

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
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 493, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper._getParamsProvider

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.artifactComparator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "vehicle", 
      "item", 
      "slotIdx", 
      "compareWithEmptySlot"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.artifactRemovedComparator

- Kind: function
- Signature: (vehicle, item, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "item", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.camouflageComparator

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

### gui.shared.items_parameters.params_helper.chain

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

### gui.shared.items_parameters.params_helper.findFirst

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "function_or_None", 
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.first

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "sequence", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/shared_utils/__init__.py", 
    "first_line": 109, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.get

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 234, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.getBasicShell

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 305, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.getCommonParam

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "state", 
      "name", 
      "parentID", 
      "highlight"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "none"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 625, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.getCompatibles

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 252, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.getGroupBonuses

- Kind: function
- Signature: (groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupName", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 585, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.getParameters

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.getSiegeDescrShot

- Kind: function
- Signature: (vDescr, shell)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vDescr", 
      "shell"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.getSituationalParams

- Kind: function
- Signature: (skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "skillNames"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 369, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.getSkillsDiff

- Kind: function
- Signature: (comparableVehicle, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "comparableVehicle", 
      "vehicle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 483, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.hasGroupPenalties

- Kind: function
- Signature: (groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupName", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.hasNegativeEffect

- Kind: function
- Signature: (groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupName", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.hasPositiveEffect

- Kind: function
- Signature: (groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupName", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 617, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.hasSituationalEffect

- Kind: function
- Signature: (groupName, comparator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "groupName", 
      "comparator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.isAppropriateVehicle

- Kind: function
- Signature: (bonusName, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "bonusName", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/bonus_helper.py", 
    "first_line": 51, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.isSituationalBonus

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "bonusName", 
      "bonusType", 
      "paramName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/bonus_helper.py", 
    "first_line": 28, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.isValidEmptyValue

- Kind: function
- Signature: (paramName, paramValue)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "paramName", 
      "paramValue"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.itemOnVehicleComparator

- Kind: function
- Signature: (vehicle, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicle", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 271, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.itemsComparator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "currentItem", 
      "otherItem", 
      "vehicleDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 534, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "obj"
    ], 
    "code_flags": 75, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/utils/__init__.py", 
    "first_line": 328, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.items_parameters.params_helper.lackVehicleSteeringAngles

- Kind: function
- Signature: (currentVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "currentVehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 170, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.postProgressionVehiclesComparator

- Kind: function
- Signature: (comparableVehicle, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "comparableVehicle", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 518, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.previewNoSkillsVehiclesComparator

- Kind: function
- Signature: (comparableVehicle, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "comparableVehicle", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.previewVehiclesComparator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "comparableVehicle", 
      "vehicle", 
      "withSituational"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 445, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.range

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_newrange__getitem_slice", 
    "count", 
    "index", 
    "start", 
    "step", 
    "stop"
  ], 
  "bases": [
    "_abcoll.Sequence"
  ]
}

### gui.shared.items_parameters.params_helper.range._newrange__getitem_slice

- Kind: method
- Signature: (self, slce)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slce"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.range.count

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.range.index

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.params_helper.range", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/site-packages/future-1.0.0/future/types/newrange.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.range.start

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.range"
}

### gui.shared.items_parameters.params_helper.range.step

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.range"
}

### gui.shared.items_parameters.params_helper.range.stop

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.params_helper.range"
}

### gui.shared.items_parameters.params_helper.shellComparator

- Kind: function
- Signature: (shell, vDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shell", 
      "vDescriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 560, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.shellModesComparator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "shell", 
      "descrs", 
      "itemDescr", 
      "isBase"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.shellOnVehicleComparator

- Kind: function
- Signature: (shell, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shell", 
      "vehicle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.similarCrewComparator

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
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 256, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.skillOnSimilarCrewComparator

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "vehicle", 
      "skillNames", 
      "highlightedSkills"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.tankSetupVehiclesComparator

- Kind: function
- Signature: (comparableVehicle, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "comparableVehicle", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.updateCrewBonus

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
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 357, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.items_parameters.params_helper.vehiclesComparator

- Kind: function
- Signature: (comparableVehicle, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "comparableVehicle", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/params_helper.py", 
    "first_line": 437, 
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

- gui.shared.items_parameters.params_helper.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.HANGAR_ALIASES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — DECLARES_METHOD → gui.shared.items_parameters.params_helper.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.ItemsComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.ItemsComparator._getPenaltiesAndBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.ItemsComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.ItemsComparator.getAllDifferentParams (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.ItemsComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.ItemsComparator.getExtendedData (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.ItemsComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.ItemsComparator.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.ItemsComparator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_METHOD → gui.shared.items_parameters.params_helper.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_METHOD → gui.shared.items_parameters.params_helper.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.PARAM_STATE — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.SimplifiedBarVO — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._getExtraParams (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._getHighlightType (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._isExtraParamEnabled (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._isHiddenBooster (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeAdvancedParamVO (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeExtraAdditionalBlock (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeExtraParamVO (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeLineSeparator (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSeparator (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSimpleParamBottomVO (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator._makeSimpleParamHeaderVO (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator.getFormattedParams (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehParamsBaseGenerator.processDiffParams (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehParamsBaseGenerator — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getConditionalBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getCurrentParamBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getPossibleParamBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehiclesComparator._VehiclesComparator__getUnmatchedDependency (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehiclesComparator._getPenaltiesAndBonuses (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehiclesComparator.getExtendedData (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehiclesComparator.getPenalties (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator — DECLARES_METHOD → gui.shared.items_parameters.params_helper.VehiclesComparator.hasBonusOfType (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.VehiclesComparator — INHERITS → gui.shared.items_parameters.comparator.ItemsComparator (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.chain — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.params_helper.range — DECLARES_METHOD → gui.shared.items_parameters.params_helper.range._newrange__getitem_slice (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.range — DECLARES_METHOD → gui.shared.items_parameters.params_helper.range.count (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.range — DECLARES_METHOD → gui.shared.items_parameters.params_helper.range.index (Runtime class dictionary)
- gui.shared.items_parameters.params_helper.range — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.range.start (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.range — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.range.step (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.range — DECLARES_PROPERTY → gui.shared.items_parameters.params_helper.range.stop (Runtime property descriptor)
- gui.shared.items_parameters.params_helper.range — INHERITS → _abcoll.Sequence (Runtime class __bases__)
- gui.shared.items_parameters.params_helper — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.items_parameters.params_helper — EXPOSES_RUNTIME_INSTANCE → items.ITEM_TYPES (Instance found in module global namespace)
- gui.shared.items_parameters.params_helper — IMPORTS → copy (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper — IMPORTS → gui.shared.items_parameters.module_params (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper — IMPORTS → gui.shared.items_parameters.params (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper — IMPORTS → gui.shared.items_parameters.shell_params (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.items_parameters.params_helper — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:22Z | runtime_introspection | Read-only REPL inventory: 147 symbols and 86 relationships.
