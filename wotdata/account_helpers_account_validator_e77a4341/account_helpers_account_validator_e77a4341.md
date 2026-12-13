# account_helpers.account_validator runtime API

- Module: account_helpers.account_validator
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:13:36Z
- Symbols: 53
- Resources: 0

## Runtime symbols

### account_helpers.account_validator

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "AccountValidator", 
    "BigWorld", 
    "GUI_ITEM_TYPE", 
    "IGuiItemsFactory", 
    "IItemsCache", 
    "ITEM_TYPE_NAMES", 
    "InventoryOutfitValidator", 
    "InventoryTankmenValidator", 
    "InventoryVehiclesValidator", 
    "SoftException", 
    "ValidateException", 
    "ValidationCodes", 
    "_logger", 
    "_packItemData", 
    "absolute_import", 
    "constants", 
    "dependency", 
    "logging", 
    "tankmen", 
    "vehicles", 
    "wg_async"
  ]
}

### account_helpers.account_validator.AccountValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getHandlers", 
    "itemsCache", 
    "itemsFactory", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.account_validator.AccountValidator._getHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.AccountValidator"
}

### account_helpers.account_validator.AccountValidator.validate

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.AccountValidator"
}

### account_helpers.account_validator.GUI_ITEM_TYPE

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

### account_helpers.account_validator.IGuiItemsFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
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

### account_helpers.account_validator.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IGuiItemsFactory"
}

### account_helpers.account_validator.IItemsCache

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

### account_helpers.account_validator.IItemsCache.compatVehiclesCache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.account_validator.IItemsCache"
}

### account_helpers.account_validator.IItemsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IItemsCache"
}

### account_helpers.account_validator.IItemsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IItemsCache"
}

### account_helpers.account_validator.IItemsCache.items

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.account_validator.IItemsCache"
}

### account_helpers.account_validator.IItemsCache.onDisconnected

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IItemsCache"
}

### account_helpers.account_validator.IItemsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.IItemsCache"
}

### account_helpers.account_validator.IItemsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "account_helpers.account_validator.IItemsCache"
}

### account_helpers.account_validator.InventoryOutfitValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_InventoryOutfitValidator__validateInventoryOutfit", 
    "_getHandlers"
  ], 
  "bases": [
    "account_helpers.account_validator.AccountValidator"
  ]
}

### account_helpers.account_validator.InventoryOutfitValidator._InventoryOutfitValidator__validateInventoryOutfit

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.InventoryOutfitValidator"
}

### account_helpers.account_validator.InventoryOutfitValidator._getHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.InventoryOutfitValidator"
}

### account_helpers.account_validator.InventoryTankmenValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_InventoryTankmenValidator__validateInventoryTankmen", 
    "_getHandlers"
  ], 
  "bases": [
    "account_helpers.account_validator.AccountValidator"
  ]
}

### account_helpers.account_validator.InventoryTankmenValidator._InventoryTankmenValidator__validateInventoryTankmen

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.InventoryTankmenValidator"
}

### account_helpers.account_validator.InventoryTankmenValidator._getHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.InventoryTankmenValidator"
}

### account_helpers.account_validator.InventoryVehiclesValidator

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_InventoryVehiclesValidator__validateInventoryVehicles", 
    "_getHandlers"
  ], 
  "bases": [
    "account_helpers.account_validator.AccountValidator"
  ]
}

### account_helpers.account_validator.InventoryVehiclesValidator._InventoryVehiclesValidator__validateInventoryVehicles

- Kind: method
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.InventoryVehiclesValidator"
}

### account_helpers.account_validator.InventoryVehiclesValidator._getHandlers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "account_helpers.account_validator.InventoryVehiclesValidator"
}

### account_helpers.account_validator.SoftException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### account_helpers.account_validator.ValidateException

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

### account_helpers.account_validator.ValidationCodes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "CHASSIS_MISMATCH", 
    "ENGINE_MISMATCH", 
    "EQ_MISMATCH", 
    "FUEL_TANK_MISMATCH", 
    "GUN_MISMATCH", 
    "OK", 
    "OPT_DEV_MISMATCH", 
    "OUTFIT_MISMATCH", 
    "RADIO_MISMATCH", 
    "SHELL_MISMATCH", 
    "TANKMEN_MISMATCH", 
    "TURRET_MISMATCH", 
    "UNLOCKS_MISMATCH", 
    "VEHICLE_CREW_MISMATCH", 
    "VEHICLE_MISMATCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### account_helpers.account_validator._logger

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

### account_helpers.account_validator._packItemData

- Kind: function
- Signature: (itemTypeID, itemData, *args)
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

- account_helpers.account_validator.AccountValidator — DECLARES_METHOD → account_helpers.account_validator.AccountValidator._getHandlers (Runtime class dictionary)
- account_helpers.account_validator.AccountValidator — DECLARES_METHOD → account_helpers.account_validator.AccountValidator.validate (Runtime class dictionary)
- account_helpers.account_validator.AccountValidator — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.account_validator.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.clear (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createBadge (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createShell (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createTankman (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — DECLARES_METHOD → account_helpers.account_validator.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- account_helpers.account_validator.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.account_validator.IItemsCache — DECLARES_METHOD → account_helpers.account_validator.IItemsCache.fini (Runtime class dictionary)
- account_helpers.account_validator.IItemsCache — DECLARES_METHOD → account_helpers.account_validator.IItemsCache.init (Runtime class dictionary)
- account_helpers.account_validator.IItemsCache — DECLARES_METHOD → account_helpers.account_validator.IItemsCache.onDisconnected (Runtime class dictionary)
- account_helpers.account_validator.IItemsCache — DECLARES_METHOD → account_helpers.account_validator.IItemsCache.update (Runtime class dictionary)
- account_helpers.account_validator.IItemsCache — DECLARES_PROPERTY → account_helpers.account_validator.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- account_helpers.account_validator.IItemsCache — DECLARES_PROPERTY → account_helpers.account_validator.IItemsCache.items (Runtime property descriptor)
- account_helpers.account_validator.IItemsCache — DECLARES_PROPERTY → account_helpers.account_validator.IItemsCache.waitForSync (Runtime property descriptor)
- account_helpers.account_validator.IItemsCache — INHERITS → skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- account_helpers.account_validator.InventoryOutfitValidator — DECLARES_METHOD → account_helpers.account_validator.InventoryOutfitValidator._InventoryOutfitValidator__validateInventoryOutfit (Runtime class dictionary)
- account_helpers.account_validator.InventoryOutfitValidator — DECLARES_METHOD → account_helpers.account_validator.InventoryOutfitValidator._getHandlers (Runtime class dictionary)
- account_helpers.account_validator.InventoryOutfitValidator — INHERITS → account_helpers.account_validator.AccountValidator (Runtime class __bases__)
- account_helpers.account_validator.InventoryTankmenValidator — DECLARES_METHOD → account_helpers.account_validator.InventoryTankmenValidator._InventoryTankmenValidator__validateInventoryTankmen (Runtime class dictionary)
- account_helpers.account_validator.InventoryTankmenValidator — DECLARES_METHOD → account_helpers.account_validator.InventoryTankmenValidator._getHandlers (Runtime class dictionary)
- account_helpers.account_validator.InventoryTankmenValidator — INHERITS → account_helpers.account_validator.AccountValidator (Runtime class __bases__)
- account_helpers.account_validator.InventoryVehiclesValidator — DECLARES_METHOD → account_helpers.account_validator.InventoryVehiclesValidator._InventoryVehiclesValidator__validateInventoryVehicles (Runtime class dictionary)
- account_helpers.account_validator.InventoryVehiclesValidator — DECLARES_METHOD → account_helpers.account_validator.InventoryVehiclesValidator._getHandlers (Runtime class dictionary)
- account_helpers.account_validator.InventoryVehiclesValidator — INHERITS → account_helpers.account_validator.AccountValidator (Runtime class __bases__)
- account_helpers.account_validator.SoftException — INHERITS → exceptions.Exception (Runtime class __bases__)
- account_helpers.account_validator.ValidateException — INHERITS → soft_exception.SoftException (Runtime class __bases__)
- account_helpers.account_validator.ValidationCodes — INHERITS → __builtin__.object (Runtime class __bases__)
- account_helpers.account_validator — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- account_helpers.account_validator — IMPORTS → BigWorld (Runtime module namespace reference)
- account_helpers.account_validator — IMPORTS → constants (Runtime module namespace reference)
- account_helpers.account_validator — IMPORTS → helpers.dependency (Runtime module namespace reference)
- account_helpers.account_validator — IMPORTS → items.tankmen (Runtime module namespace reference)
- account_helpers.account_validator — IMPORTS → items.vehicles (Runtime module namespace reference)
- account_helpers.account_validator — IMPORTS → logging (Runtime module namespace reference)
- account_helpers.account_validator — IMPORTS → wg_async (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:37:01Z | runtime_introspection | Read-only REPL inventory: 53 symbols and 58 relationships.
