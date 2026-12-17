# gui.shared.tooltips.consumables_panel runtime API

- Module: gui.shared.tooltips.consumables_panel
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:46:49Z
- Symbols: 198
- Resources: 0

## Runtime symbols

### gui.shared.tooltips.consumables_panel

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "ASTERISK", 
    "Artefact", 
    "BULLET", 
    "BattleParams", 
    "CRITICAL_HIT_CHANCE_TYPE_DYN_PATH", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DASH", 
    "Equipment", 
    "GROUP_AND_LAYOUT", 
    "GUI_SETTINGS", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "IShellParamsBuilder", 
    "LIST_PREFIX", 
    "NO_DATA", 
    "R", 
    "SHELL_TYPES", 
    "ShellMode", 
    "ShellParams", 
    "TOOLTIP_FORMAT", 
    "TOOLTIP_NO_BODY_FORMAT", 
    "TYPE_CHECKING", 
    "TankSetupConstants", 
    "TankSetupGroupsId", 
    "TankSetupLayouts", 
    "VehicleMechanicKeys", 
    "_BustleFeedParamsBuilder", 
    "_ComplexMechanicParamsBuilder", 
    "_FootnoteCollector", 
    "_LowChargeShotParamsBuilder", 
    "_PARAM_BUILDERS", 
    "_PARAM_BUILDERS_BY_MECHANIC", 
    "_ShellCalibrationParamsBuilder", 
    "_ShellParamsSwitcherParamsBuilder", 
    "_StandardShellParamsBuilder", 
    "_formatPairOfValues", 
    "_formatPairOfValuesByTemplate", 
    "_getCriticalHitChanceBlock", 
    "_getEquipmentTooltipContent", 
    "_getNormalizationAngleBlock", 
    "_getPenetrationLossBlock", 
    "_getRicochetAngleBlock", 
    "_getShellMechanic", 
    "absolute_import", 
    "applyBoundFactors", 
    "backport", 
    "buildEquipmentSlotTooltipTextBySlotInfo", 
    "dependency", 
    "division", 
    "getBustleFeedModifiedShells", 
    "getShellCalibrationShells", 
    "getShellDescriptors", 
    "getShellParamsSwitcherModifiedShells", 
    "getShellTooltipsParamBuilder", 
    "getShellTooltipsParamBuilderByMechanic", 
    "getVehicleDescriptorWithoutMechanic", 
    "getVehicleShotSpeedByFactors", 
    "hasVehicleDescrMechanic", 
    "makeShellTooltip", 
    "round_py2_style_int", 
    "stripColorTagDescrTags", 
    "text_styles", 
    "vehicles"
  ]
}

### gui.shared.tooltips.consumables_panel.ASTERISK

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.consumables_panel.Artefact

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "_Artefact__archetype", 
    "_Artefact__artefactFilter", 
    "_Artefact__tooltipSection", 
    "_Artefact__vehicleFilter", 
    "_exportParams", 
    "_getExportParamsDict", 
    "_groupName", 
    "_readBasicConfig", 
    "_readConfig", 
    "_readExportParams", 
    "_readWeight", 
    "_vehWeightFraction", 
    "_weight", 
    "archetype", 
    "checkCompatibilityWithActiveOther", 
    "checkCompatibilityWithComponents", 
    "checkCompatibilityWithOther", 
    "checkCompatibilityWithVehicle", 
    "compatibleNations", 
    "extraName", 
    "getVehicleFilter", 
    "groupName", 
    "icon", 
    "iconName", 
    "init", 
    "isAvatarEquipment", 
    "isImproved", 
    "kpi", 
    "price", 
    "removable", 
    "removeItem", 
    "showInShop", 
    "tooltipParams", 
    "tooltipSection", 
    "updatePrice", 
    "updateVehicleAttrFactorsForAspect", 
    "weightOnVehicle"
  ], 
  "bases": [
    "items.basic_item.BasicItem"
  ]
}

### gui.shared.tooltips.consumables_panel.Artefact._getExportParamsDict

- Kind: method
- Signature: (self, exportTag)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "exportTag"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 404, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact._readBasicConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact._readConfig

- Kind: method
- Signature: (self, xmlCtx, scriptSection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "scriptSection"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact._readExportParams

- Kind: method
- Signature: (section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 407, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact._readWeight

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 259, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.archetype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

### gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithActiveOther

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 308, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithComponents

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithOther

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 295, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithVehicle

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 287, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.compatibleNations

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 318, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 228, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.getVehicleFilter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.groupName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

### gui.shared.tooltips.consumables_panel.Artefact.init

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.isAvatarEquipment

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

### gui.shared.tooltips.consumables_panel.Artefact.removeItem

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.tooltipParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

### gui.shared.tooltips.consumables_panel.Artefact.tooltipSection

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact"
}

### gui.shared.tooltips.consumables_panel.Artefact.updatePrice

- Kind: method
- Signature: (self, newPrice, showInShop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "newPrice", 
      "showInShop"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 222, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescr", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.consumables_panel.Artefact.weightOnVehicle

- Kind: method
- Signature: (self, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Artefact", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.BattleParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 110, 
  "attribute_names": [
    "AIMING_TIME", 
    "ALL", 
    "AMMO_BAY_HEALTH", 
    "ARMOR_DAMAGE_FIRST", 
    "ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_FIRST", 
    "ARMOR_SPALLS_ARMOR_DAMAGE_LAST", 
    "ARMOR_SPALLS_CONE_ANGLE", 
    "ARMOR_SPALLS_DAMAGE_ABSORPTION", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_FIRST", 
    "ARMOR_SPALLS_DEVICE_DAMAGE_LAST", 
    "ARMOR_SPALLS_IMPACT_RADIUS", 
    "AUTORELOAD_TIME", 
    "AUTO_SHOOT_DISPERSION_PER_SHOT", 
    "AUTO_SHOOT_MAX_SHOT_DISPERSION_FACTOR", 
    "BATTLE_LENGTH", 
    "BK_MAX_SPEED", 
    "BONUS_CAPS_OVERRIDES", 
    "BURST_INTERVAL", 
    "CALIBER_TO_EXPLOSION_RADIUS", 
    "CHANGE_SHELL_TYPE", 
    "CHASSIS_DECALS", 
    "CHASSIS_HEALTH", 
    "CLIP_INTERVAL", 
    "CRYSTAL_REWARDS", 
    "DAMAGE_INTERPOLATION_DIST_FIRST", 
    "DAMAGE_INTERPOLATION_DIST_LAST", 
    "DAMAGE_RANDOMIZATION", 
    "DAMAGE_RANDOMIZATION_TYPE", 
    "DESTRUCTION_EFFECT", 
    "DEVICE_DAMAGE_FIRST", 
    "DEVICE_DAMAGE_LAST", 
    "DIRT_RELEASE_RATE", 
    "DISP_FACTOR_AFTER_SHOT", 
    "DISP_FACTOR_CHASSIS_MOVEMENT", 
    "DISP_FACTOR_CHASSIS_ROTATION", 
    "DISP_FACTOR_TURRET_ROTATION", 
    "DISP_FACTOR_WHILE_GUN_DAMAGED", 
    "DIVING_DESTRUCTION_DELAY", 
    "DYNAMIC", 
    "ENGINE_FIRE_FACTOR", 
    "ENGINE_HEALTH", 
    "ENGINE_POWER", 
    "ENGINE_SOUNDS", 
    "ENV_CHASSIS_DAMAGE", 
    "ENV_HULL_DAMAGE", 
    "ENV_MODULE_DAMAGE_CHANCE", 
    "ENV_TANKMAN_DAMAGE_CHANCE", 
    "EQUIPMENT_COOLDOWN", 
    "EXHAUST_EFFECTS", 
    "FAKE_MODIFIER", 
    "FORCED_RELOAD_TIME", 
    "FUEL_TANK_HEALTH", 
    "FULL_DESTRUCTION_EFFECT", 
    "FWD_FRICTION", 
    "FW_MAX_SPEED", 
    "GOLD_RESERVE_GAINS", 
    "GRAVITY_FACTOR", 
    "GUN_EFFECTS", 
    "GUN_HEALTH", 
    "GUN_MAIN_PREFAB", 
    "GUN_PREFAB_EFFECTS", 
    "GUN_ROTATION_SPEED", 
    "INVISIBILITY_FACTOR_AT_SHOT", 
    "INVISIBILITY_ON_MOVE", 
    "INVISIBILITY_ON_STILL", 
    "MAX_DIRT", 
    "MODE_CREDITS_FACTOR", 
    "NORMALIZATION_ANGLE", 
    "PIERCING_POWER_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_FIRST", 
    "PIERCING_POWER_INTERPOLATION_DIST_LAST", 
    "PIERCING_POWER_LAST", 
    "PIERCING_POWER_RANDOMIZATION", 
    "PIERCING_POWER_RANDOMIZATION_TYPE", 
    "POSTMORTEM_OVERRIDES", 
    "RADIO_DISTANCE", 
    "RELOAD_TIME", 
    "REPAIR_SPEED", 
    "RICOCHET_ANGLE", 
    "ROOT_PREFABS_MECHANIC_EFFECTS", 
    "ROTATION_SPEED_ON_MOVE", 
    "ROTATION_SPEED_ON_STILL", 
    "SHELL_GRAVITY", 
    "SHELL_SPEED", 
    "SHELL_STUN", 
    "SHOT_DISPERSION_RADIUS", 
    "SHOT_EFFECTS", 
    "SHOT_PREFAB_EFFECTS", 
    "SIDE_FRICTION", 
    "SOUND_NOTIFICATIONS", 
    "STUN_FACTOR_ENGINE_POWER", 
    "STUN_FACTOR_MAX_SPEED", 
    "STUN_FACTOR_TURRET_TRAVERSE", 
    "STUN_FACTOR_VEHICLE_ROTATION_SPEED", 
    "SURVEYING_DEVICE_HEALTH", 
    "TURRET_PRESSURE_DAMAGE", 
    "TURRET_RAMMING_DAMAGE", 
    "TURRET_ROTATION_SPEED", 
    "TURRET_ROTATOR_HEALTH", 
    "TWIN_GUN_RELOAD_TIME", 
    "VEHICLE_AOI_RADIUS", 
    "VEHICLE_HEALTH", 
    "VEHICLE_PRESSURE_DAMAGE", 
    "VEHICLE_RAMMING_DAMAGE", 
    "VISION_MAX_RADIUS", 
    "VISION_MIN_RADIUS", 
    "VISION_RADIUS", 
    "VISION_TIME", 
    "VSE_MODIFIER"
  ], 
  "bases": [
    "future.types.newobject.newobject"
  ]
}

### gui.shared.tooltips.consumables_panel.DAMAGE_INTERPOLATION_DIST_FIRST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.tooltips.consumables_panel.DAMAGE_INTERPOLATION_DIST_LAST

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.float"
}

### gui.shared.tooltips.consumables_panel.Equipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_readBasicConfig", 
    "checkCompatibilityWithActiveEquipment", 
    "checkCompatibilityWithEquipment", 
    "clientSelector", 
    "cooldownSeconds", 
    "doesDependOnOptionalDevice", 
    "equipmentType", 
    "extraName", 
    "messagePostfix", 
    "offload", 
    "ownerPrefab", 
    "playerMessagesKey", 
    "repeatedStunDurationFactor", 
    "reuseCount", 
    "soundNotification", 
    "stunResistanceDuration", 
    "stunResistanceEffect", 
    "updateVehicleAttrFactorsForAspect", 
    "usagePrefab", 
    "usagePrefabEnemy"
  ], 
  "bases": [
    "items.artefacts.Artefact"
  ]
}

### gui.shared.tooltips.consumables_panel.Equipment._readBasicConfig

- Kind: method
- Signature: (self, xmlCtx, section)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "xmlCtx", 
      "section"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Equipment.checkCompatibilityWithActiveEquipment

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Equipment.checkCompatibilityWithEquipment

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Equipment.doesDependOnOptionalDevice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 828, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Equipment.extraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 803, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Equipment.offload

- Kind: method
- Signature: (self, inventoryCallback)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "inventoryCallback"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.Equipment.updateVehicleAttrFactorsForAspect

- Kind: method
- Signature: (self, vehicleDescr, factors, aspect, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.Equipment", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescr", 
      "factors", 
      "aspect"
    ], 
    "code_flags": 24655, 
    "defaults": [], 
    "filename": "scripts/common/items/artefacts.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.tooltips.consumables_panel.GUI_SETTINGS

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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider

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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addHitDirection

- Kind: method
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addViewComponent

- Kind: method
- Signature: (self, componentID, component, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.arenaVisitor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.battleCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.dynamic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.exit

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getArenaDP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getExitResult

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.handleContexChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.handleShortcutChatCommand

- Kind: method
- Signature: (self, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.invalidateVehicleState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.invitations

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.isReplayPlaying

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.movingToRespawnBase

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.registerViewComponents

- Kind: method
- Signature: (self, *data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.registerViewComponentsCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.removeArenaCtrl

- Kind: method
- Signature: (self, controller)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.removeViewComponent

- Kind: method
- Signature: (self, componentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.repairPointAction

- Kind: method
- Signature: (self, repairPointIndex, action, nextActionTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.sendRequest

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.setPlayerVehicle

- Kind: method
- Signature: (self, vID, vDesc)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.setVehicleHealth

- Kind: method
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.shared

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider"
}

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.start

- Kind: method
- Signature: (self, setup)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.startVehicleVisual

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.stopVehicleVisual

- Kind: method
- Signature: (self, vehicleID, isPlayerVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.switchToPostmortem

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.switchVehicle

- Kind: method
- Signature: (self, vehicleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateAvatarPrivateStats

- Kind: method
- Signature: (self, stats)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateObservedVehicleData

- Kind: method
- Signature: (self, vID, extraData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateVehicleEffects

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateVehicleQuickShellChanger

- Kind: method
- Signature: (self, isActive)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IBattleSessionProvider", 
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

### gui.shared.tooltips.consumables_panel.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 21, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "confirmator"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clientArenaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 30, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 50, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "clanInfo"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "arenaUniqueID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 33, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 39, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "checkAnother", 
      "useShortName"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "True", 
      "False"
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "pName", 
      "clanInfo", 
      "clanAbbrev", 
      "regionCode", 
      "pDBID"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 72, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dbID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "peripheryID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "peripheryID", 
      "itemsCache"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "callback"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 114, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext"
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 24, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 27, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isComplete"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 46, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "login", 
      "token"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 36, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "serverSettings"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 69, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "battlesCount", 
      "epicBattlesCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ILobbyContext", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "ctx"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/skeletons/gui/lobby_context.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.IShellParamsBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "build"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.consumables_panel.IShellParamsBuilder.build

- Kind: method
- Signature: (self, shellDescr, vDescr, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.IShellParamsBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shellDescr", 
      "vDescr", 
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.NO_DATA

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.consumables_panel.SHELL_TYPES

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "ARMOR_PIERCING", 
    "ARMOR_PIERCING_CR", 
    "ARMOR_PIERCING_HE", 
    "HIGH_EXPLOSIVE", 
    "HIGH_EXPLOSIVE_LEGACY_NO_STUN", 
    "HIGH_EXPLOSIVE_LEGACY_STUN", 
    "HIGH_EXPLOSIVE_MODERN", 
    "HOLLOW_CHARGE", 
    "IMPROVED_POSTFIX", 
    "SMOKE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.consumables_panel.ShellMode

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BUSTLE_FEED", 
    "LOW_CHARGE_SHOT", 
    "NOT_DEFINED", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.shared.tooltips.consumables_panel.ShellParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_ShellParams__getShellDescriptor", 
    "_ShellParams__getShellType", 
    "_ShellParams__isModernHE", 
    "_extractRawParams", 
    "_getCompatible", 
    "avgDamage", 
    "avgDamagePerSecond", 
    "avgMutableDamage", 
    "avgPiercingPower", 
    "caliber", 
    "compatibles", 
    "criticalHitChance", 
    "damage", 
    "explosionRadius", 
    "getParamsDict", 
    "isBasic", 
    "maxShotDistance", 
    "normalizationAngle", 
    "penetrationLoss", 
    "piercingPower", 
    "piercingPowerTable", 
    "ricochetAngle", 
    "screensArmorMultiplier", 
    "shotSpeed", 
    "stunDurationList", 
    "stunMaxDuration", 
    "stunMinDuration"
  ], 
  "bases": [
    "gui.shared.items_parameters.base_params.CompatibleParams"
  ]
}

### gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__getShellDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__getShellType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 293, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__isModernHE

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ShellParams._extractRawParams

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ShellParams._getCompatible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ShellParams.avgDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.avgDamagePerSecond

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.avgMutableDamage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.avgPiercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.caliber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.compatibles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.criticalHitChance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.damage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.explosionRadius

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.getParamsDict

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/shell_params.py", 
    "first_line": 261, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.ShellParams.isBasic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.maxShotDistance

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.normalizationAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.penetrationLoss

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.piercingPower

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.piercingPowerTable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.ricochetAngle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.screensArmorMultiplier

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.shotSpeed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.stunDurationList

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.stunMaxDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.ShellParams.stunMinDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.tooltips.consumables_panel.ShellParams"
}

### gui.shared.tooltips.consumables_panel.TOOLTIP_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.consumables_panel.TOOLTIP_NO_BODY_FORMAT

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.shared.tooltips.consumables_panel.TYPE_CHECKING

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.shared.tooltips.consumables_panel.TankSetupConstants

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

### gui.shared.tooltips.consumables_panel.TankSetupConstants._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel.TankSetupConstants", 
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

### gui.shared.tooltips.consumables_panel.TankSetupGroupsId

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.consumables_panel.TankSetupLayouts

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BATTLE_BOOSTERS", 
    "EQUIPMENT", 
    "OPTIONAL_DEVICES", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.consumables_panel.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "ACCURACY_STACKS", 
    "AUTORELOADER_SURGE", 
    "AUTO_LOADER_GUN", 
    "AUTO_LOADER_GUN_BOOST", 
    "AUTO_SHOOT_GUN", 
    "AUXILIARY_ROCKET_LAUNCHER", 
    "BATTLE_FURY", 
    "BUSTLE_FEED", 
    "CHARGEABLE_BURST", 
    "CHARGE_SHOT", 
    "COMBAT_THROTTLE", 
    "CONCENTRATION_MODE", 
    "CREST_MOVING", 
    "DAMAGE_MUTABLE", 
    "DUAL_ACCURACY", 
    "DUAL_GUN", 
    "EXTRA_SHOT_CLIP", 
    "HEATING_ZONES_GUN", 
    "HYDRAULIC_CHASSIS", 
    "HYDRAULIC_WHEELED_CHASSIS", 
    "IMPROVED_RAMMING", 
    "LOW_CHARGE_SHOT", 
    "MAGAZINE_GUN", 
    "OVERHEAT_GUN", 
    "OVERHEAT_STACKS", 
    "PILLBOX_SIEGE_MODE", 
    "POWER_MODE", 
    "PROPELLANT_GUN", 
    "RECHARGEABLE_NITRO", 
    "ROCKET_ACCELERATION", 
    "SHELL_CALIBRATION", 
    "SHELL_PARAMS_SWITCHER", 
    "SIEGE_MODE", 
    "SIGHT_POINTER", 
    "STAGED_JET_BOOSTERS", 
    "STANCE_DANCE", 
    "STATIONARY_RELOAD", 
    "STUN", 
    "SUPPORT_WEAPON", 
    "TARGET_DESIGNATOR", 
    "TEMPERATURE_GUN", 
    "TRACK_WITHIN_TRACK", 
    "TURBOSHAFT_ENGINE", 
    "TWIN_GUN", 
    "WHEELED_DASH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDescriptors", 
    "_mechanic"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
  ]
}

### gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder._getDescriptors

- Kind: method
- Signature: (self, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 396, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBaseParams", 
    "_getDescriptors", 
    "_getExtendedParams", 
    "_getLabel", 
    "_mechanic", 
    "_sessionProvider", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel.IShellParamsBuilder"
  ]
}

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getBaseParams

- Kind: method
- Signature: (self, shellDescr, basicVDescr, specVDescr, footnotes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "shellDescr", 
      "basicVDescr", 
      "specVDescr", 
      "footnotes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 283, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getDescriptors

- Kind: method
- Signature: (self, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getExtendedParams

- Kind: method
- Signature: (self, shellDescr, basicVDescr, specVDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shellDescr", 
      "basicVDescr", 
      "specVDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 341, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getLabel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder.build

- Kind: method
- Signature: (self, shellDescr, vDescr, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shellDescr", 
      "vDescr", 
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._FootnoteCollector

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "addDistanceNote", 
    "addNoDistanceNote", 
    "addNote", 
    "collectNotes"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.tooltips.consumables_panel._FootnoteCollector.addDistanceNote

- Kind: method
- Signature: (self, minDist, maxDist)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._FootnoteCollector", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "minDist", 
      "maxDist"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 428, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._FootnoteCollector.addNoDistanceNote

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._FootnoteCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 439, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._FootnoteCollector.addNote

- Kind: method
- Signature: (self, text)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._FootnoteCollector", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "text"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 423, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._FootnoteCollector.collectNotes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._FootnoteCollector", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDescriptors", 
    "_mechanic"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
  ]
}

### gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder._getDescriptors

- Kind: method
- Signature: (self, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 348, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_getDescriptors", 
    "_mechanic"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
  ]
}

### gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder._getDescriptors

- Kind: method
- Signature: (self, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDescriptors", 
    "_getExtendedParams", 
    "_mechanic"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder"
  ]
}

### gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder._getDescriptors

- Kind: method
- Signature: (self, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 362, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder._getExtendedParams

- Kind: method
- Signature: (self, shellDescr, basicVDescr, specVDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shellDescr", 
      "basicVDescr", 
      "specVDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 365, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_appendDamage", 
    "_appendDamagePerSec", 
    "_appendExplosionRadius", 
    "_appendPiercingPower", 
    "_appendShotSpeed", 
    "_appendStunDuration", 
    "_lobbyContext", 
    "_sessionProvider", 
    "build"
  ], 
  "bases": [
    "gui.shared.tooltips.consumables_panel.IShellParamsBuilder"
  ]
}

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendDamage

- Kind: method
- Signature: (self, params, shellDescr, vDescr, shellParams, footnotes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "params", 
      "shellDescr", 
      "vDescr", 
      "shellParams", 
      "footnotes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendDamagePerSec

- Kind: method
- Signature: (self, params, shellDescr, vDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "shellDescr", 
      "vDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 200, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendExplosionRadius

- Kind: method
- Signature: (self, params, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "params", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendPiercingPower

- Kind: method
- Signature: (self, params, shellDescr, gunSettings, shellParams, footnotes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder", 
  "signature_details": {
    "arg_count": 6, 
    "argument_names": [
      "self", 
      "params", 
      "shellDescr", 
      "gunSettings", 
      "shellParams", 
      "footnotes"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendShotSpeed

- Kind: method
- Signature: (self, params, shellDescr, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "params", 
      "shellDescr", 
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 235, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendStunDuration

- Kind: method
- Signature: (self, params, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "params", 
      "shellDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder.build

- Kind: method
- Signature: (self, shellDescr, vDescr, gunSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "shellDescr", 
      "vDescr", 
      "gunSettings"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._formatPairOfValues

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "value1", 
      "value2", 
      "formattingFunc"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 462, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._formatPairOfValuesByTemplate

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "value1", 
      "value2", 
      "template", 
      "formattingFunc"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "<default:__builtin__.function>"
    ], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 466, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._getCriticalHitChanceBlock

- Kind: function
- Signature: (basicShellParams, specShellParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "basicShellParams", 
      "specShellParams"
    ], 
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 491, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._getEquipmentTooltipContent

- Kind: function
- Signature: (item, modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "item", 
      "modifiers"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 82, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._getNormalizationAngleBlock

- Kind: function
- Signature: (basicShellParams, specShellParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "basicShellParams", 
      "specShellParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 476, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._getPenetrationLossBlock

- Kind: function
- Signature: (basicShellParams, specShellParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "basicShellParams", 
      "specShellParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._getRicochetAngleBlock

- Kind: function
- Signature: (basicShellParams, specShellParams)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "basicShellParams", 
      "specShellParams"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 484, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel._getShellMechanic

- Kind: function
- Signature: (descriptor, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "descriptor", 
      "vehicleDescriptor"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.applyBoundFactors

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

### gui.shared.tooltips.consumables_panel.buildEquipmentSlotTooltipTextBySlotInfo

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

### gui.shared.tooltips.consumables_panel.getBustleFeedModifiedShells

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.getShellCalibrationShells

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
    "code_flags": 24579, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/functions.py", 
    "first_line": 477, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.getShellDescriptors

- Kind: function
- Signature: (shellDescriptor, vehicleDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "shellDescriptor", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/items_parameters/__init__.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.getShellParamsSwitcherModifiedShells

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
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.getShellTooltipsParamBuilder

- Kind: function
- Signature: (shellMode)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "shellMode"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.getShellTooltipsParamBuilderByMechanic

- Kind: function
- Signature: (mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "mechanic"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/tooltips/consumables_panel.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.getVehicleDescriptorWithoutMechanic

- Kind: function
- Signature: (vDescr, mechanicToDrop)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vDescr", 
      "mechanicToDrop"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.getVehicleShotSpeedByFactors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "factors", 
      "speed", 
      "gravity", 
      "factorName"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "1.0", 
      "gunShotsSpeed"
    ], 
    "filename": "scripts/common/items/utils.py", 
    "first_line": 172, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.hasVehicleDescrMechanic

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "vehicleDescriptor", 
      "mechanicKey"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/vehicles/mechanics/mechanic_helpers.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.makeShellTooltip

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

### gui.shared.tooltips.consumables_panel.round_py2_style_int

- Kind: function
- Signature: (number)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "number"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/common/math_common.py", 
    "first_line": 53, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.tooltips.consumables_panel.stripColorTagDescrTags

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "descr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/utils/functions.py", 
    "first_line": 100, 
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

- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact._getExportParamsDict (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact._readBasicConfig (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact._readConfig (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact._readExportParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact._readWeight (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithActiveOther (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithComponents (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithOther (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.checkCompatibilityWithVehicle (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.compatibleNations (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.extraName (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.getVehicleFilter (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.init (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.removeItem (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.updatePrice (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Artefact.weightOnVehicle (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.Artefact.archetype (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.Artefact.groupName (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.Artefact.isAvatarEquipment (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.Artefact.tooltipParams (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.Artefact.tooltipSection (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.Artefact — INHERITS → items.basic_item.BasicItem (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.BattleParams — INHERITS → future.types.newobject.newobject (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.Equipment — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Equipment._readBasicConfig (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Equipment.checkCompatibilityWithActiveEquipment (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Equipment.checkCompatibilityWithEquipment (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Equipment.doesDependOnOptionalDevice (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Equipment.extraName (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Equipment.offload (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.Equipment.updateVehicleAttrFactorsForAspect (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.Equipment — INHERITS → items.artefacts.Artefact (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.start (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.IBattleSessionProvider — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.update (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ILobbyContext — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.IShellParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.IShellParamsBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.IShellParamsBuilder — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.SHELL_TYPES — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.ShellMode — INHERITS → enum.Enum (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__getShellDescriptor (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__getShellType (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ShellParams._ShellParams__isModernHE (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ShellParams._extractRawParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ShellParams._getCompatible (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.ShellParams.getParamsDict (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.avgDamage (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.avgDamagePerSecond (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.avgMutableDamage (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.avgPiercingPower (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.caliber (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.compatibles (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.criticalHitChance (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.damage (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.explosionRadius (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.isBasic (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.maxShotDistance (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.normalizationAngle (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.penetrationLoss (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.piercingPower (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.piercingPowerTable (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.ricochetAngle (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.screensArmorMultiplier (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.shotSpeed (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.stunDurationList (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.stunMaxDuration (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — DECLARES_PROPERTY → gui.shared.tooltips.consumables_panel.ShellParams.stunMinDuration (Runtime property descriptor)
- gui.shared.tooltips.consumables_panel.ShellParams — INHERITS → gui.shared.items_parameters.base_params.CompatibleParams (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.TankSetupConstants — DECLARES_METHOD → gui.shared.tooltips.consumables_panel.TankSetupConstants._initialize (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel.TankSetupConstants — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.TankSetupGroupsId — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.TankSetupLayouts — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._BustleFeedParamsBuilder — INHERITS → gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getBaseParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getExtendedParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder._getLabel (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder — INHERITS → gui.shared.tooltips.consumables_panel.IShellParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._FootnoteCollector — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._FootnoteCollector.addDistanceNote (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._FootnoteCollector — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._FootnoteCollector.addNoDistanceNote (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._FootnoteCollector — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._FootnoteCollector.addNote (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._FootnoteCollector — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._FootnoteCollector.collectNotes (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._FootnoteCollector — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._LowChargeShotParamsBuilder — INHERITS → gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ShellCalibrationParamsBuilder — INHERITS → gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder._getDescriptors (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder._getExtendedParams (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._ShellParamsSwitcherParamsBuilder — INHERITS → gui.shared.tooltips.consumables_panel._ComplexMechanicParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendDamage (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendDamagePerSec (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendExplosionRadius (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendPiercingPower (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendShotSpeed (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder._appendStunDuration (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder — DECLARES_METHOD → gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder.build (Runtime class dictionary)
- gui.shared.tooltips.consumables_panel._StandardShellParamsBuilder — INHERITS → gui.shared.tooltips.consumables_panel.IShellParamsBuilder (Runtime class __bases__)
- gui.shared.tooltips.consumables_panel — EXPOSES_RUNTIME_INSTANCE → gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.shared.tooltips.consumables_panel — IMPORTS → gui.impl.backport (Runtime module namespace reference)
- gui.shared.tooltips.consumables_panel — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.tooltips.consumables_panel — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.tooltips.consumables_panel — IMPORTS → items.vehicles (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:46:49Z | runtime_introspection | Read-only REPL inventory: 198 symbols and 172 relationships.
