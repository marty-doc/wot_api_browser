# gui.shared.items_parameters.functions runtime API

- Module: gui.shared.items_parameters.functions
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:30:25Z
- Symbols: 110
- Resources: 0

## Runtime symbols

### gui.shared.items_parameters.functions

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 64, 
  "attribute_names": [
    "AggregatedCollectorHelper", 
    "BigWorld", 
    "ILobbyContext", 
    "KPI", 
    "LowChargeShotParams", 
    "MODULES", 
    "ShellCalibrationParams", 
    "VehicleMechanicKeys", 
    "_KpiDict", 
    "_getShellCalibrationParams", 
    "absolute_import", 
    "aggregateKpi", 
    "calculateAdditionalCrewLevelIncrease", 
    "convertModifiersList", 
    "createFakeTankmanDescr", 
    "crewMemberRealSkillLevel", 
    "defaultdict", 
    "dependency", 
    "division", 
    "extractCrewDescrs", 
    "extractModifier", 
    "formatCompatibles", 
    "getBasicShell", 
    "getBustleFeedDamage", 
    "getBustleFeedModifiedShells", 
    "getClientCoolingDelay", 
    "getClientShotDispersion", 
    "getHeatedShotDispersion", 
    "getInstalledModuleVehicle", 
    "getKpiFactors", 
    "getLowChargeReloadTime", 
    "getLowChargeShotDispersion", 
    "getMaxSteeringLockAngle", 
    "getPiercingCoefficientFromModifiers", 
    "getRocketAccelerationEnginePower", 
    "getRocketAccelerationKpiFactors", 
    "getShellCalibrationDamage", 
    "getShellCalibrationPiercingPower", 
    "getShellCalibrationShells", 
    "getShellParamsSwitcherModifiedShells", 
    "getTurboshaftEnginePower", 
    "getTypeOfCompactDescr", 
    "getVehicleDescrMechanicParams", 
    "getVehicleFactors", 
    "isStunParamVisible", 
    "isTemperatureGun", 
    "itemgetter", 
    "iteritems", 
    "itervalues", 
    "kpiFromCrewSkills", 
    "map", 
    "old_div", 
    "tankmen", 
    "text_styles", 
    "typing", 
    "utils", 
    "vehicleAttributeFactors", 
    "viewkeys"
  ]
}

### gui.shared.items_parameters.functions.AggregatedCollectorHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_APPLIERS", 
    "_EMPTY_CHECKER", 
    "_MERGERS", 
    "collect", 
    "isEmpty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.functions.AggregatedCollectorHelper.collect

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.AggregatedCollectorHelper"
}

### gui.shared.items_parameters.functions.AggregatedCollectorHelper.isEmpty

- Kind: method
- Signature: (opType, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.AggregatedCollectorHelper"
}

### gui.shared.items_parameters.functions.ILobbyContext

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 38, 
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

### gui.shared.items_parameters.functions.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ILobbyContext"
}

### gui.shared.items_parameters.functions.KPI

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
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

### gui.shared.items_parameters.functions.KPI.getDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.KPI.getLongDescriptionR

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.KPI.isDebuff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.KPI.isPositive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.KPI.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.KPI.situational

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.KPI.specValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.KPI.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.KPI.value

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.KPI.vehicleTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.items_parameters.functions.KPI"
}

### gui.shared.items_parameters.functions.LowChargeShotParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "almostFinishedTime", 
    "getDefaultMechanicsMiscAttributes", 
    "reloadTimeCoefficient"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### gui.shared.items_parameters.functions.LowChargeShotParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.LowChargeShotParams"
}

### gui.shared.items_parameters.functions.LowChargeShotParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.LowChargeShotParams"
}

### gui.shared.items_parameters.functions.LowChargeShotParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.LowChargeShotParams"
}

### gui.shared.items_parameters.functions.ShellCalibrationParams

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MECHANICS_NAME", 
    "_applyMechanicsAttrs", 
    "_readMechanicsParams", 
    "applyDynModifiersToMechanics", 
    "forbiddenShells", 
    "getDefaultMechanicsMiscAttributes", 
    "isActiveMechanics", 
    "nonPenBonuses", 
    "penBonuses"
  ], 
  "bases": [
    "items.components.shared_components.GunMechanicsParams"
  ]
}

### gui.shared.items_parameters.functions.ShellCalibrationParams._applyMechanicsAttrs

- Kind: method
- Signature: (self, attr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

### gui.shared.items_parameters.functions.ShellCalibrationParams._readMechanicsParams

- Kind: method
- Signature: (cls, ctx, section, readModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

### gui.shared.items_parameters.functions.ShellCalibrationParams.applyDynModifiersToMechanics

- Kind: method
- Signature: (self, dynModifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

### gui.shared.items_parameters.functions.ShellCalibrationParams.getDefaultMechanicsMiscAttributes

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

### gui.shared.items_parameters.functions.ShellCalibrationParams.isActiveMechanics

- Kind: method
- Signature: (self, vehicleDescriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions.ShellCalibrationParams"
}

### gui.shared.items_parameters.functions.VehicleMechanicKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 49, 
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

### gui.shared.items_parameters.functions._KpiDict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "addKPI", 
    "getCoeff", 
    "getFactor", 
    "getFactorTypes", 
    "getFactors", 
    "getKpi", 
    "getKpiIterator"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.functions._KpiDict.addKPI

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

### gui.shared.items_parameters.functions._KpiDict.getCoeff

- Kind: method
- Signature: (self, kpiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

### gui.shared.items_parameters.functions._KpiDict.getFactor

- Kind: method
- Signature: (self, kpiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

### gui.shared.items_parameters.functions._KpiDict.getFactorTypes

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

### gui.shared.items_parameters.functions._KpiDict.getFactors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

### gui.shared.items_parameters.functions._KpiDict.getKpi

- Kind: method
- Signature: (self, kpiName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

### gui.shared.items_parameters.functions._KpiDict.getKpiIterator

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.items_parameters.functions._KpiDict"
}

### gui.shared.items_parameters.functions._getShellCalibrationParams

- Kind: function
- Signature: (gunDescr, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.aggregateKpi

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.calculateAdditionalCrewLevelIncrease

- Kind: function
- Signature: (vehicle, situationalBonuses)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.convertModifiersList

- Kind: function
- Signature: (modifiersList)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.createFakeTankmanDescr

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.crewMemberRealSkillLevel

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.defaultdict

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
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### gui.shared.items_parameters.functions.extractCrewDescrs

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.extractModifier

- Kind: function
- Signature: (modifiers, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.formatCompatibles

- Kind: function
- Signature: (name, collection)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getBasicShell

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getBustleFeedDamage

- Kind: function
- Signature: (vehDescr, shellDescr, baseDamage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getBustleFeedModifiedShells

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getClientCoolingDelay

- Kind: function
- Signature: (vehicleDescr, factors)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getClientShotDispersion

- Kind: function
- Signature: (vehicleDescr, shotDispersionFactor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getHeatedShotDispersion

- Kind: function
- Signature: (shotDispersion, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getInstalledModuleVehicle

- Kind: function
- Signature: (vehicleDescr, itemDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getKpiFactors

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getLowChargeReloadTime

- Kind: function
- Signature: (vehDescr, baseReloadSpeed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getLowChargeShotDispersion

- Kind: function
- Signature: (vehDescr, originalShotDisp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getMaxSteeringLockAngle

- Kind: function
- Signature: (axleSteeringLockAngles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getPiercingCoefficientFromModifiers

- Kind: function
- Signature: (modifiers)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getRocketAccelerationEnginePower

- Kind: function
- Signature: (vehicleDescr, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getRocketAccelerationKpiFactors

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getShellCalibrationDamage

- Kind: function
- Signature: (vehDescr, shellDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getShellCalibrationPiercingPower

- Kind: function
- Signature: (vehDescr, shellDescr, basePiercingPower)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getShellCalibrationShells

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getShellParamsSwitcherModifiedShells

- Kind: function
- Signature: (vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getTurboshaftEnginePower

- Kind: function
- Signature: (vehicleDescr, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getVehicleDescrMechanicParams

- Kind: function
- Signature: (vehicleDescriptor, mechanicKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.getVehicleFactors

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.isStunParamVisible

- Kind: function
- Signature: (shellDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.isTemperatureGun

- Kind: function
- Signature: (descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.itemgetter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

itemgetter(item, ...) --> itemgetter object

Return a callable object that fetches the given item(s) from its operand.
After f = itemgetter(2), the call f(r) returns r[2].
After g = itemgetter(2, 5, 3), the call g(r) returns (r[2], r[5], r[3])

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.functions.iteritems

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.itervalues

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.kpiFromCrewSkills

- Kind: function
- Signature: (vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.map

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

imap(func, *iterables) --> imap object

Make an iterator that computes the function using arguments from
each of the iterables.  Like map() except that it returns
an iterator instead of a list and that it stops when the shortest
iterable is exhausted instead of filling in None for shorter
iterables.

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.items_parameters.functions.old_div

- Kind: function
- Signature: (a, b)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.vehicleAttributeFactors

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.shared.items_parameters.functions.viewkeys

- Kind: function
- Signature: (obj, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.shared.items_parameters.functions.AggregatedCollectorHelper — DECLARES_METHOD → gui.shared.items_parameters.functions.AggregatedCollectorHelper.collect (Runtime class dictionary)
- gui.shared.items_parameters.functions.AggregatedCollectorHelper — DECLARES_METHOD → gui.shared.items_parameters.functions.AggregatedCollectorHelper.isEmpty (Runtime class dictionary)
- gui.shared.items_parameters.functions.AggregatedCollectorHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.update (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_METHOD → gui.shared.items_parameters.functions.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_PROPERTY → gui.shared.items_parameters.functions.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.items_parameters.functions.ILobbyContext — DECLARES_PROPERTY → gui.shared.items_parameters.functions.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.items_parameters.functions.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.KPI — DECLARES_METHOD → gui.shared.items_parameters.functions.KPI.getDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.functions.KPI — DECLARES_METHOD → gui.shared.items_parameters.functions.KPI.getLongDescriptionR (Runtime class dictionary)
- gui.shared.items_parameters.functions.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.functions.KPI.isDebuff (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.functions.KPI.isPositive (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.functions.KPI.name (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.functions.KPI.situational (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.functions.KPI.specValue (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.functions.KPI.type (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.functions.KPI.value (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI — DECLARES_PROPERTY → gui.shared.items_parameters.functions.KPI.vehicleTypes (Runtime property descriptor)
- gui.shared.items_parameters.functions.KPI — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.LowChargeShotParams — DECLARES_METHOD → gui.shared.items_parameters.functions.LowChargeShotParams._applyMechanicsAttrs (Runtime class dictionary)
- gui.shared.items_parameters.functions.LowChargeShotParams — DECLARES_METHOD → gui.shared.items_parameters.functions.LowChargeShotParams._readMechanicsParams (Runtime class dictionary)
- gui.shared.items_parameters.functions.LowChargeShotParams — DECLARES_METHOD → gui.shared.items_parameters.functions.LowChargeShotParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- gui.shared.items_parameters.functions.LowChargeShotParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- gui.shared.items_parameters.functions.ShellCalibrationParams — DECLARES_METHOD → gui.shared.items_parameters.functions.ShellCalibrationParams._applyMechanicsAttrs (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams — DECLARES_METHOD → gui.shared.items_parameters.functions.ShellCalibrationParams._readMechanicsParams (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams — DECLARES_METHOD → gui.shared.items_parameters.functions.ShellCalibrationParams.applyDynModifiersToMechanics (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams — DECLARES_METHOD → gui.shared.items_parameters.functions.ShellCalibrationParams.getDefaultMechanicsMiscAttributes (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams — DECLARES_METHOD → gui.shared.items_parameters.functions.ShellCalibrationParams.isActiveMechanics (Runtime class dictionary)
- gui.shared.items_parameters.functions.ShellCalibrationParams — INHERITS → items.components.shared_components.GunMechanicsParams (Runtime class __bases__)
- gui.shared.items_parameters.functions.VehicleMechanicKeys — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions._KpiDict — DECLARES_METHOD → gui.shared.items_parameters.functions._KpiDict.addKPI (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict — DECLARES_METHOD → gui.shared.items_parameters.functions._KpiDict.getCoeff (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict — DECLARES_METHOD → gui.shared.items_parameters.functions._KpiDict.getFactor (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict — DECLARES_METHOD → gui.shared.items_parameters.functions._KpiDict.getFactorTypes (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict — DECLARES_METHOD → gui.shared.items_parameters.functions._KpiDict.getFactors (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict — DECLARES_METHOD → gui.shared.items_parameters.functions._KpiDict.getKpi (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict — DECLARES_METHOD → gui.shared.items_parameters.functions._KpiDict.getKpiIterator (Runtime class dictionary)
- gui.shared.items_parameters.functions._KpiDict — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- gui.shared.items_parameters.functions.itemgetter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions.map — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.items_parameters.functions — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.shared.items_parameters.functions — IMPORTS → gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.shared.items_parameters.functions — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.shared.items_parameters.functions — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.shared.items_parameters.functions — IMPORTS → items.utils (Runtime module namespace reference)
- gui.shared.items_parameters.functions — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:30:25Z | runtime_introspection | Read-only REPL inventory: 110 symbols and 76 relationships.
