# gui.battle_results.progress.research runtime API

- Module: gui.battle_results.progress.research
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:40Z
- Symbols: 78
- Resources: 0

## Runtime symbols

### gui.battle_results.progress.research

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ILobbyContext", 
    "MIN_BATTLES_TO_SHOW_PROGRESS", 
    "ModuleProgress", 
    "NO_CREW_SKIN_ID", 
    "NPS", 
    "Tankman", 
    "TankmanProgress", 
    "VehicleProgress", 
    "VehicleProgressHelper", 
    "dependency", 
    "g_techTreeDP", 
    "math", 
    "namedtuple", 
    "tankmen"
  ]
}

### gui.battle_results.progress.research.GUI_ITEM_TYPE

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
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

### gui.battle_results.progress.research.IItemsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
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

### gui.battle_results.progress.research.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

### gui.battle_results.progress.research.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

### gui.battle_results.progress.research.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

### gui.battle_results.progress.research.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

### gui.battle_results.progress.research.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

### gui.battle_results.progress.research.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

### gui.battle_results.progress.research.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.IItemsCache"
}

### gui.battle_results.progress.research.ILobbyContext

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

### gui.battle_results.progress.research.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ILobbyContext"
}

### gui.battle_results.progress.research.MIN_BATTLES_TO_SHOW_PROGRESS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.progress.research.ModuleProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ModuleProgress(item, unlockProps)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "item", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.progress.research.ModuleProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

### gui.battle_results.progress.research.ModuleProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ModuleProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

### gui.battle_results.progress.research.ModuleProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ModuleProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

### gui.battle_results.progress.research.ModuleProgress.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

### gui.battle_results.progress.research.ModuleProgress.unlockProps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.ModuleProgress"
}

### gui.battle_results.progress.research.NO_CREW_SKIN_ID

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.battle_results.progress.research.NPS

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "BONUS_SKILL_ENABLING_FREQUENCY", 
    "MAX_BONUS_SKILLS_PER_ROLE", 
    "MAX_MAJOR_PERKS"
  ], 
  "bases": []
}

### gui.battle_results.progress.research.TankmanProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

TankmanProgress(tman, newSkillEarned, bonusSkillsAmount, avgBattles2NewSkill, skin)

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "avgBattles2NewSkill", 
    "bonusSkillsAmount", 
    "newSkillEarned", 
    "skin", 
    "tman"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.progress.research.TankmanProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

### gui.battle_results.progress.research.TankmanProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new TankmanProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

### gui.battle_results.progress.research.TankmanProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new TankmanProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

### gui.battle_results.progress.research.TankmanProgress.avgBattles2NewSkill

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

### gui.battle_results.progress.research.TankmanProgress.bonusSkillsAmount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

### gui.battle_results.progress.research.TankmanProgress.newSkillEarned

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

### gui.battle_results.progress.research.TankmanProgress.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

### gui.battle_results.progress.research.TankmanProgress.tman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.TankmanProgress"
}

### gui.battle_results.progress.research.VehicleProgress

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

VehicleProgress(item, unlockProps, avgBattles2Unlock)

Attributes JSON:
{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "avgBattles2Unlock", 
    "item", 
    "unlockProps"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.battle_results.progress.research.VehicleProgress._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

### gui.battle_results.progress.research.VehicleProgress._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new VehicleProgress object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

### gui.battle_results.progress.research.VehicleProgress._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new VehicleProgress object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

### gui.battle_results.progress.research.VehicleProgress.avgBattles2Unlock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

### gui.battle_results.progress.research.VehicleProgress.item

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

### gui.battle_results.progress.research.VehicleProgress.unlockProps

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.progress.research.VehicleProgress"
}

### gui.battle_results.progress.research.VehicleProgressHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleProgressHelper__avgVehicleXp", 
    "_VehicleProgressHelper__getAvgBattles2NewSkill", 
    "_VehicleProgressHelper__getAvgBattles2Unlock", 
    "_VehicleProgressHelper__getBonusSkillsAmount", 
    "_VehicleProgressHelper__unlocks", 
    "_VehicleProgressHelper__vehTypeCompDescr", 
    "_VehicleProgressHelper__vehicle", 
    "_VehicleProgressHelper__vehicleXp", 
    "_getAvgVehicleXp", 
    "_itemsCache", 
    "_lobbyContext", 
    "clear", 
    "getNewSkilledTankmen", 
    "getReady2UnlockItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill

- Kind: method
- Signature: (self, avgTmanXp, tman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

### gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock

- Kind: method
- Signature: (self, unlockProps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

### gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount

- Kind: method
- Signature: (tmanToCheck, skillsCountBefore, skillsCountAfter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

### gui.battle_results.progress.research.VehicleProgressHelper._getAvgVehicleXp

- Kind: method
- Signature: (self, vehTypeCompDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

### gui.battle_results.progress.research.VehicleProgressHelper.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

### gui.battle_results.progress.research.VehicleProgressHelper.getNewSkilledTankmen

- Kind: method
- Signature: (self, tankmenXps)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

### gui.battle_results.progress.research.VehicleProgressHelper.getReady2UnlockItems

- Kind: method
- Signature: (self, vehicleBattleXp)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.progress.research.VehicleProgressHelper"
}

### gui.battle_results.progress.research.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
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

- gui.battle_results.progress.research.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_results.progress.research.IItemsCache — DECLARES_METHOD → gui.battle_results.progress.research.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.progress.research.IItemsCache — DECLARES_METHOD → gui.battle_results.progress.research.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.progress.research.IItemsCache — DECLARES_METHOD → gui.battle_results.progress.research.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.progress.research.IItemsCache — DECLARES_METHOD → gui.battle_results.progress.research.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.progress.research.IItemsCache — DECLARES_PROPERTY → gui.battle_results.progress.research.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.progress.research.IItemsCache — DECLARES_PROPERTY → gui.battle_results.progress.research.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.progress.research.IItemsCache — DECLARES_PROPERTY → gui.battle_results.progress.research.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.progress.research.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_METHOD → gui.battle_results.progress.research.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.progress.research.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.progress.research.ILobbyContext — DECLARES_PROPERTY → gui.battle_results.progress.research.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.progress.research.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.research.ModuleProgress — DECLARES_METHOD → gui.battle_results.progress.research.ModuleProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.research.ModuleProgress — DECLARES_METHOD → gui.battle_results.progress.research.ModuleProgress._make (Runtime class dictionary)
- gui.battle_results.progress.research.ModuleProgress — DECLARES_METHOD → gui.battle_results.progress.research.ModuleProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.research.ModuleProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.ModuleProgress.item (Runtime property descriptor)
- gui.battle_results.progress.research.ModuleProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.ModuleProgress.unlockProps (Runtime property descriptor)
- gui.battle_results.progress.research.ModuleProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.research.TankmanProgress — DECLARES_METHOD → gui.battle_results.progress.research.TankmanProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.research.TankmanProgress — DECLARES_METHOD → gui.battle_results.progress.research.TankmanProgress._make (Runtime class dictionary)
- gui.battle_results.progress.research.TankmanProgress — DECLARES_METHOD → gui.battle_results.progress.research.TankmanProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.research.TankmanProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.TankmanProgress.avgBattles2NewSkill (Runtime property descriptor)
- gui.battle_results.progress.research.TankmanProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.TankmanProgress.bonusSkillsAmount (Runtime property descriptor)
- gui.battle_results.progress.research.TankmanProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.TankmanProgress.newSkillEarned (Runtime property descriptor)
- gui.battle_results.progress.research.TankmanProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.TankmanProgress.skin (Runtime property descriptor)
- gui.battle_results.progress.research.TankmanProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.TankmanProgress.tman (Runtime property descriptor)
- gui.battle_results.progress.research.TankmanProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.research.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgressHelper.clear (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgressHelper.getNewSkilledTankmen (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgressHelper.getReady2UnlockItems (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgressHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.progress.research.VehicleProgress — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgress._asdict (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgress — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgress._make (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgress — DECLARES_METHOD → gui.battle_results.progress.research.VehicleProgress._replace (Runtime class dictionary)
- gui.battle_results.progress.research.VehicleProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.VehicleProgress.avgBattles2Unlock (Runtime property descriptor)
- gui.battle_results.progress.research.VehicleProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.VehicleProgress.item (Runtime property descriptor)
- gui.battle_results.progress.research.VehicleProgress — DECLARES_PROPERTY → gui.battle_results.progress.research.VehicleProgress.unlockProps (Runtime property descriptor)
- gui.battle_results.progress.research.VehicleProgress — INHERITS → __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.progress.research — IMPORTS → gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.battle_results.progress.research — IMPORTS → helpers.dependency (Runtime module namespace reference)
- gui.battle_results.progress.research — IMPORTS → items.tankmen (Runtime module namespace reference)
- gui.battle_results.progress.research — IMPORTS → math (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:14Z | runtime_introspection | Read-only REPL inventory: 78 symbols and 77 relationships.
