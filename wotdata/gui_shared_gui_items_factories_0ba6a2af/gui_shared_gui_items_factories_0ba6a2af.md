# gui.shared.gui_items.factories runtime API

- Module: gui.shared.gui_items.factories
- Status: runtime_inspected
- Last researched (UTC): 2026-12-17T12:45:25Z
- Symbols: 1034
- Resources: 0

## Runtime symbols

### gui.shared.gui_items.factories

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 59, 
  "attribute_names": [
    "AccountDossier", 
    "Attachment", 
    "BattleAbility", 
    "BattleBooster", 
    "Camouflage", 
    "ChassisMechanicItem", 
    "CrewBook", 
    "CrewSkin", 
    "Customization", 
    "CustomizationType", 
    "Decal", 
    "DecalType", 
    "EQUIPMENT_TYPES", 
    "Emblem", 
    "EngineMechanicItem", 
    "Equipment", 
    "GUI_ITEM_TYPE", 
    "GuiItemFactory", 
    "GunMechanicItem", 
    "IGuiItemsFactory", 
    "Inscription", 
    "Insignia", 
    "LOG_WARNING", 
    "LootBox", 
    "Modification", 
    "ModuleMechanicItem", 
    "OptionalDevice", 
    "Outfit", 
    "Paint", 
    "PersonalNumber", 
    "PostProgressionItem", 
    "ProjectionDecal", 
    "Sequence", 
    "Shell", 
    "ShellMechanicItem", 
    "StatTracker", 
    "Style", 
    "Tankman", 
    "TankmanDossier", 
    "Vehicle", 
    "VehicleChassis", 
    "VehicleDossier", 
    "VehicleEngine", 
    "VehicleFuelTank", 
    "VehicleGun", 
    "VehicleMechanicItem", 
    "VehicleRadio", 
    "VehicleTurret", 
    "_CUSTOMIZATION_TYPE_TO_CLS", 
    "_DECAL_TYPE_TO_CLS", 
    "_ITEM_TYPES_MAPPING", 
    "_NONE_GUI_ITEM_TYPE", 
    "_logger", 
    "absolute_import", 
    "badges", 
    "getTypeOfCompactDescr", 
    "logging", 
    "typing", 
    "vehicles"
  ]
}

### gui.shared.gui_items.factories.AccountDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDossierItem", 
    "_makeSeasonDossier", 
    "getGlobalRating", 
    "getRated7x7SeasonDossier", 
    "getRated7x7Seasons", 
    "itemsCache", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.AccountDossierStats"
  ]
}

### gui.shared.gui_items.factories.AccountDossier._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.AccountDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 148, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.AccountDossier._makeSeasonDossier

- Kind: method
- Signature: (self, dossierDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.AccountDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "dossierDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.AccountDossier.getGlobalRating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.AccountDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.AccountDossier.getRated7x7SeasonDossier

- Kind: method
- Signature: (self, seasonID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.AccountDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "seasonID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.AccountDossier.getRated7x7Seasons

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.AccountDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 138, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.AccountDossier.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.AccountDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.AccountDossier.unpack

- Kind: method
- Signature: (dossierCD, playerDBID, seasons)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.AccountDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dossierCD", 
      "playerDBID", 
      "seasons"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Attachment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "applyType", 
    "attachmentLogic", 
    "crashModelName", 
    "getIconApplied", 
    "hangarModelName", 
    "hasSlot", 
    "leftModelName", 
    "mayInstall", 
    "modelName", 
    "previewTexture", 
    "rightModelName", 
    "rotatable", 
    "scalable", 
    "scaleFactorId", 
    "sequenceId", 
    "size", 
    "texture"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.factories.Attachment.applyType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.attachmentLogic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.crashModelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.getIconApplied

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Attachment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1576, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Attachment.hangarModelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.hasSlot

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Attachment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Attachment.leftModelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Attachment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1646, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Attachment.modelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.previewTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.rightModelName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.rotatable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.scalable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.scaleFactorId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.sequenceId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.size

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.Attachment.texture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Attachment"
}

### gui.shared.gui_items.factories.BattleAbility

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_BattleAbility__epicMetaGameCtrl", 
    "_getAltPrice", 
    "_level", 
    "_unlocked", 
    "fullDescription", 
    "getInstalledVehicles", 
    "getSubTypeName", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "itemTypeName", 
    "level", 
    "mayInstall", 
    "mayPurchase", 
    "setLevel", 
    "shortDescription", 
    "shortFilterAlert", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.Equipment"
  ]
}

### gui.shared.gui_items.factories.BattleAbility._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleAbility", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buyPrice", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 631, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleAbility.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.BattleAbility"
}

### gui.shared.gui_items.factories.BattleAbility.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleAbility.getSubTypeName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleAbility", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 594, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleAbility.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 611, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleAbility.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleAbility", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 608, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleAbility.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleAbility", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 605, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleAbility.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.BattleAbility"
}

### gui.shared.gui_items.factories.BattleAbility.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.BattleAbility"
}

### gui.shared.gui_items.factories.BattleAbility.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleAbility", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 624, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleAbility.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleAbility.setLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleAbility", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 602, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleAbility.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.BattleAbility"
}

### gui.shared.gui_items.factories.BattleAbility.shortFilterAlert

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.BattleAbility"
}

### gui.shared.gui_items.factories.BattleAbility.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.BattleAbility"
}

### gui.shared.gui_items.factories.BattleBooster

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "_BattleBooster__lobbyContext", 
    "_getAltPrice", 
    "_getShortInfo", 
    "getAffectedSkillName", 
    "getAffectedSkillUserName", 
    "getBonusIcon", 
    "getBuiltinPerkBoosterAction", 
    "getBuiltinPerkBoosterDescription", 
    "getCrewBonus", 
    "getCrewBoosterAction", 
    "getCrewBoosterDescription", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOptDeviceBoosterDescription", 
    "getOptDeviceBoosterGainValue", 
    "getOverlayType", 
    "isAffectOnCrewLevel", 
    "isAffectedSkillLearnt", 
    "isAffectsOnVehicle", 
    "isBuiltinPerkBooster", 
    "isCrewBooster", 
    "isForSale", 
    "isHideIfNotInShop", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isOptionalDeviceCompatible", 
    "itemTypeName", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.Equipment"
  ]
}

### gui.shared.gui_items.factories.BattleBooster._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buyPrice", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 530, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getAffectedSkillName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getAffectedSkillUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 425, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 377, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getBuiltinPerkBoosterAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 549, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getBuiltinPerkBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 552, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getCrewBonus

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 397, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getCrewBoosterAction

- Kind: method
- Signature: (self, isPerkReplace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPerkReplace"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 475, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getCrewBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPerkReplace", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 446, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 380, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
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
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 541, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 366, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getOptDeviceBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "valueFormatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 489, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getOptDeviceBoosterGainValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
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
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 383, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isAffectOnCrewLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isAffectedSkillLearnt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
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
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 435, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isAffectsOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIdx"
    ], 
    "code_flags": 16387, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 331, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isBuiltinPerkBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isCrewBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 307, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.BattleBooster"
}

### gui.shared.gui_items.factories.BattleBooster.isHideIfNotInShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 359, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.isOptionalDeviceCompatible

- Kind: method
- Signature: (self, optionalDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionalDevice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 387, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.BattleBooster"
}

### gui.shared.gui_items.factories.BattleBooster.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.BattleBooster", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.BattleBooster.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.BattleBooster"
}

### gui.shared.gui_items.factories.Camouflage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "getIconApplied", 
    "getSpecialArgs", 
    "icon", 
    "iconUrl", 
    "imageOptions", 
    "isFullRGB", 
    "palettes", 
    "rotation", 
    "scales", 
    "tiling", 
    "tilingSettings"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.factories.Camouflage.getIconApplied

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Camouflage", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1144, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Camouflage.getSpecialArgs

- Kind: method
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Camouflage", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Camouflage.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Camouflage"
}

### gui.shared.gui_items.factories.Camouflage.iconUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Camouflage"
}

### gui.shared.gui_items.factories.Camouflage.imageOptions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Camouflage"
}

### gui.shared.gui_items.factories.Camouflage.isFullRGB

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Camouflage"
}

### gui.shared.gui_items.factories.Camouflage.palettes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Camouflage"
}

### gui.shared.gui_items.factories.Camouflage.rotation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Camouflage"
}

### gui.shared.gui_items.factories.Camouflage.scales

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Camouflage"
}

### gui.shared.gui_items.factories.Camouflage.tiling

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Camouflage"
}

### gui.shared.gui_items.factories.Camouflage.tilingSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Camouflage"
}

### gui.shared.gui_items.factories.ChassisMechanicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "_EXTRA_STATUSES", 
    "_GUI_SUPPORTED_MECHANICS", 
    "getExtraStatuses"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem"
  ]
}

### gui.shared.gui_items.factories.ChassisMechanicItem.getExtraStatuses

- Kind: method
- Signature: (self, module)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ChassisMechanicItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "module"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/module_mechanic_item.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 35, 
  "attribute_names": [
    "_CrewBook__count", 
    "_CrewBook__id", 
    "_CrewBook__lobbyContext", 
    "_bookData", 
    "_crewBookTypesConfig", 
    "_crewBooksConfig", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_getShortInfoKey", 
    "formattedShortDescription", 
    "fullDescription", 
    "getBonusIconName", 
    "getBookSpread", 
    "getBookType", 
    "getBookTypeOrder", 
    "getFreeCount", 
    "getGUIEmblemID", 
    "getID", 
    "getName", 
    "getNation", 
    "getNationID", 
    "getShopIcon", 
    "getXP", 
    "hasNoNation", 
    "icon", 
    "inAccount", 
    "inventoryCount", 
    "isCommon", 
    "isForPurchase", 
    "isForSale", 
    "isPersonal", 
    "level", 
    "nationID", 
    "shortDescription", 
    "userName"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.factories.CrewBook._bookData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook._crewBookTypesConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook._crewBooksConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 168, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 174, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.formattedShortDescription

- Kind: method
- Signature: (self, formatter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 126, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.CrewBook"
}

### gui.shared.gui_items.factories.CrewBook.getBonusIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 106, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getBookSpread

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 71, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getBookType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getBookTypeOrder

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getFreeCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 123, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 103, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getNationID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "large"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.getXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.hasNoNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.CrewBook"
}

### gui.shared.gui_items.factories.CrewBook.inAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 100, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.CrewBook"
}

### gui.shared.gui_items.factories.CrewBook.isCommon

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.isForPurchase

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.CrewBook"
}

### gui.shared.gui_items.factories.CrewBook.isForSale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.CrewBook"
}

### gui.shared.gui_items.factories.CrewBook.isPersonal

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewBook", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_book.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewBook.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.CrewBook"
}

### gui.shared.gui_items.factories.CrewBook.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.CrewBook"
}

### gui.shared.gui_items.factories.CrewBook.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.CrewBook"
}

### gui.shared.gui_items.factories.CrewSkin

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_CrewSkin__freeCount", 
    "_CrewSkin__id", 
    "_CrewSkin__tankmenIDs", 
    "_crewSkinsConfig", 
    "_getDescriptor", 
    "_skinData", 
    "getDescription", 
    "getFirstName", 
    "getFreeCount", 
    "getHistorical", 
    "getID", 
    "getIconID", 
    "getIconName", 
    "getLastName", 
    "getLocalizedFullName", 
    "getNation", 
    "getNewCount", 
    "getRarity", 
    "getSex", 
    "getSoundSetID", 
    "getTankmenIDs", 
    "getTotalCount", 
    "inAccount", 
    "isNew"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.factories.CrewSkin._crewSkinsConfig

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 0, 
    "argument_names": [], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 122, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 116, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin._skinData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 119, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 81, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getFirstName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 62, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getFreeCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 59, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getHistorical

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 93, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 56, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getIconID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 75, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getLastName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 65, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getLocalizedFullName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getNation

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 87, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getNewCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 111, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getRarity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getSex

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 84, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getSoundSetID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getTankmenIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 102, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.getTotalCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 108, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.inAccount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.CrewSkin.isNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.CrewSkin", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/crew_skin.py", 
    "first_line": 105, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 89, 
  "attribute_names": [
    "_Customization__boundInventoryCount", 
    "_Customization__fullCount", 
    "_Customization__fullInventoryCount", 
    "_Customization__installedCount", 
    "_Customization__noveltyData", 
    "_Customization__progressingData", 
    "_Customization__questProgressInfo", 
    "_bonus", 
    "_boundVehicles", 
    "_compare", 
    "_getQuestsForToken", 
    "_installedVehicles", 
    "_matchVehicleTags", 
    "_service", 
    "availableForPurchaseProgressive", 
    "bonus", 
    "boundInventoryCount", 
    "buyCount", 
    "customizationDisplayType", 
    "eventsCache", 
    "fullCount", 
    "fullInventoryCount", 
    "getBonusIcon", 
    "getBoundVehicles", 
    "getCurrentProgressOnCurrentLevel", 
    "getCurrentProgressionDataForVehicle", 
    "getGUIEmblemID", 
    "getIconApplied", 
    "getInstalledVehicles", 
    "getLatestOpenedProgressionLevel", 
    "getMaxProgressOnCurrentLevel", 
    "getMaxProgressionLevel", 
    "getNoveltyCounter", 
    "getProgressionLevel", 
    "getQuestsProgressionInfo", 
    "getSpecialArgs", 
    "getTextureByProgressionLevel", 
    "getUnlockingQuests", 
    "getUsedProgressionLevel", 
    "groupID", 
    "groupUserName", 
    "hasBattleEffect", 
    "icon", 
    "iconByProgressionLevel", 
    "iconResourceByProgressionLevel", 
    "iconUrl", 
    "iconUrlByProgressionLevel", 
    "id", 
    "installedCount", 
    "inventoryCount", 
    "isAllSeason", 
    "isDesert", 
    "isDim", 
    "isEvent", 
    "isHiddenInUI", 
    "isLimited", 
    "isNew", 
    "isProgressionAutoBound", 
    "isProgressionRewindEnabled", 
    "isProgressive", 
    "isQuestInProgress", 
    "isQuestsProgression", 
    "isRare", 
    "isStyleOnly", 
    "isSummer", 
    "isUnlockedByToken", 
    "isUnlockingExpired", 
    "isVehicleBound", 
    "isWide", 
    "isWinter", 
    "itemFullTypeName", 
    "itemTypeName", 
    "mayApply", 
    "mayInstall", 
    "priceGroup", 
    "priceGroupTags", 
    "progressionConditions", 
    "rarity", 
    "requiredToken", 
    "season", 
    "seasons", 
    "showDisabled", 
    "specialEventIcon", 
    "specialEventName", 
    "specialEventTag", 
    "tags", 
    "texture", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.factories.Customization._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1054, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization._getQuestsForToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 856, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization._matchVehicleTags

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1051, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.availableForPurchaseProgressive

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1009, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.bonus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.boundInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 577, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.buyCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 749, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.fullCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 613, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.fullInventoryCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 589, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 574, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getBoundVehicles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 743, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getCurrentProgressOnCurrentLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "conditionPath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 916, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getCurrentProgressionDataForVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1038, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getIconApplied

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 732, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getInstalledVehicles

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 737, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getLatestOpenedProgressionLevel

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 904, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getMaxProgressOnCurrentLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "conditionPath"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getMaxProgressionLevel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getNoveltyCounter

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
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
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1027, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getQuestsProgressionInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getSpecialArgs

- Kind: method
- Signature: (component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getTextureByProgressionLevel

- Kind: method
- Signature: (baseTexture, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "baseTexture", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 942, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getUnlockingQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.getUsedProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.groupID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.groupUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.hasBattleEffect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.iconByProgressionLevel

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 983, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.iconResourceByProgressionLevel

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1000, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.iconUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.iconUrlByProgressionLevel

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 992, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.installedCount

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.inventoryCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.isAllSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isDesert

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isDim

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 755, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isEvent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 785, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isHiddenInUI

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isLimited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.isNew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 875, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isProgressionAutoBound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.isProgressionRewindEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.isProgressive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.isQuestInProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 820, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isQuestsProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.isRare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 859, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isStyleOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.isSummer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isUnlockedByToken

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 810, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isUnlockingExpired

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 843, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isVehicleBound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 804, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.isWinter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.itemFullTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.mayApply

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Customization", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 791, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Customization.priceGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.priceGroupTags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.progressionConditions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.rarity

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.requiredToken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.season

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.seasons

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.showDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.specialEventIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.specialEventName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.specialEventTag

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.texture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.Customization.userTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Customization"
}

### gui.shared.gui_items.factories.CustomizationType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLIED_TO_TYPES", 
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "COMMON_TYPES", 
    "DECAL", 
    "DISMOUNT_TYPE", 
    "FONT", 
    "FULL_RANGE", 
    "INSIGNIA", 
    "ITEM_GROUP", 
    "MODIFICATION", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RANGE", 
    "SEQUENCE", 
    "SIMPLE_OUTFIT_COMPONENT_TYPES", 
    "SIMPLE_TYPES", 
    "STAT_TRACKER", 
    "STYLE", 
    "STYLE_ONLY_RANGE", 
    "TYPES_FOR_EDITABLE_STYLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.factories.Decal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "canBeMirrored"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.factories.Decal.canBeMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Decal"
}

### gui.shared.gui_items.factories.DecalType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "ALL", 
    "EMBLEM", 
    "INSCRIPTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.factories.EQUIPMENT_TYPES

- Kind: runtime_instance
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "battleAbilities", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "regular", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "battleBoosters", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "items.EQUIPMENT_TYPES"
}

### gui.shared.gui_items.factories.Emblem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 0, 
  "attribute_names": [], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Decal"
  ]
}

### gui.shared.gui_items.factories.EngineMechanicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EXTRA_STATUSES", 
    "_GUI_SUPPORTED_MECHANICS"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem"
  ]
}

### gui.shared.gui_items.factories.Equipment

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "_getAltPrice", 
    "defaultLayoutValue", 
    "getAffectedSkillName", 
    "getBonusIcon", 
    "getBuiltinPerkBoosterAction", 
    "getBuiltinPerkBoosterDescription", 
    "getConflictedEquipments", 
    "getCrewBoosterAction", 
    "getCrewBoosterDescription", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOptDeviceBoosterDescription", 
    "getOptDeviceBoosterGainValue", 
    "icon", 
    "isAffectedSkillLearnt", 
    "isAffectsOnVehicle", 
    "isBuiltIn", 
    "isBuiltinPerkBooster", 
    "isCrewBooster", 
    "isHideIfNotInShop", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isOptionalDeviceCompatible", 
    "isRemovingStun", 
    "isTrigger", 
    "mayInstall"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.VehicleArtefact"
  ]
}

### gui.shared.gui_items.factories.Equipment._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buyPrice", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.defaultLayoutValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Equipment"
}

### gui.shared.gui_items.factories.Equipment.getAffectedSkillName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 158, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getBuiltinPerkBoosterAction

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 275, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getBuiltinPerkBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 272, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getCrewBoosterAction

- Kind: method
- Signature: (self, isPerkReplace)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isPerkReplace"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 260, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getCrewBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "isPerkReplace", 
      "formatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 257, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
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
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getOptDeviceBoosterDescription

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "valueFormatter"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.getOptDeviceBoosterGainValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Equipment"
}

### gui.shared.gui_items.factories.Equipment.isAffectedSkillLearnt

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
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
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.isAffectsOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 245, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.isBuiltIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Equipment"
}

### gui.shared.gui_items.factories.Equipment.isBuiltinPerkBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.isCrewBooster

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.isHideIfNotInShop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 239, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 184, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 181, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.isOptionalDeviceCompatible

- Kind: method
- Signature: (self, optionalDevice)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "optionalDevice"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 248, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Equipment.isRemovingStun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Equipment"
}

### gui.shared.gui_items.factories.Equipment.isTrigger

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Equipment"
}

### gui.shared.gui_items.factories.Equipment.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Equipment", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GUI_ITEM_TYPE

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

### gui.shared.gui_items.factories.GuiItemFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 28, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCrewBook", 
    "createCrewSkin", 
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
    "createVehicleTurret", 
    "getCustomizationCls"
  ], 
  "bases": [
    "skeletons.gui.shared.gui_items.IGuiItemsFactory"
  ]
}

### gui.shared.gui_items.factories.GuiItemFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 63, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createCrewBook

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 391, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createCrewSkin

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 388, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 360, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 142, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "itemTypeIdx"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 16463, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 118, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 68, 
    "kind": "python_code_object", 
    "varargs": true, 
    "varkw": true
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "itemType"
    ], 
    "code_flags": 16459, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 402, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": true
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 373, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 251, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 268, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 395, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 296, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 171, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 417, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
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
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 193, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GuiItemFactory.getCustomizationCls

- Kind: method
- Signature: (self, descriptor)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.GuiItemFactory", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "descriptor"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/factories.py", 
    "first_line": 344, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.GunMechanicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "_EXTRA_STATUSES", 
    "_GUI_SUPPORTED_MECHANICS"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem"
  ]
}

### gui.shared.gui_items.factories.IGuiItemsFactory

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

### gui.shared.gui_items.factories.IGuiItemsFactory.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createAccountDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createBadge

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createCustomization

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createEquipment

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createGuiItem

- Kind: method
- Signature: (self, itemTypeIdx, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createGuiItemFromCompactDescr

- Kind: method
- Signature: (self, compactDescr, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createGuiItemsOfSameType

- Kind: method
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createLootBox

- Kind: method
- Signature: (self, lootBoxID, lootBoxConfig, count)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createModuleMechanicItem

- Kind: method
- Signature: (self, mechanic, itemType, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createOptionalDevice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createShell

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createTankman

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createTankmanDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehPostProgression

- Kind: method
- Signature: (self, vehIntCD, state, vehType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleChassis

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleDossier

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleEngine

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleFuelTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleMechanicItem

- Kind: method
- Signature: (self, mechanic, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleRadio

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleTurret

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.IGuiItemsFactory", 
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

### gui.shared.gui_items.factories.Inscription

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "isWide"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Decal"
  ]
}

### gui.shared.gui_items.factories.Inscription.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Inscription", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Insignia

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "alphabet", 
    "atlas", 
    "canBeMirrored"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.factories.Insignia.alphabet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Insignia"
}

### gui.shared.gui_items.factories.Insignia.atlas

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Insignia"
}

### gui.shared.gui_items.factories.Insignia.canBeMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Insignia"
}

### gui.shared.gui_items.factories.LOG_WARNING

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

### gui.shared.gui_items.factories.LootBox

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 44, 
  "attribute_names": [
    "_LootBox__bonus", 
    "_LootBox__bonuses", 
    "_LootBox__category", 
    "_LootBox__guaranteedFrequency", 
    "_LootBox__guaranteedFrequencyName", 
    "_LootBox__historyName", 
    "_LootBox__id", 
    "_LootBox__invCount", 
    "_LootBox__isEnabled", 
    "_LootBox__lootBoxSystem", 
    "_LootBox__probabilityBonusLimit", 
    "_LootBox__probabilityBonusName", 
    "_LootBox__readFrequencyLimit", 
    "_LootBox__readProbabilityBonusLimit", 
    "_LootBox__readRerolls", 
    "_LootBox__rerollCurrency", 
    "_LootBox__rerollMaxAttempts", 
    "_LootBox__rerollPrices", 
    "_LootBox__statsName", 
    "_LootBox__type", 
    "_LootBox__updateByConfig", 
    "_compare", 
    "getBonusInfo", 
    "getBonuses", 
    "getCategory", 
    "getGuaranteedFrequency", 
    "getGuaranteedFrequencyName", 
    "getHistoryName", 
    "getID", 
    "getInventoryCount", 
    "getProbabilityBonusLimit", 
    "getProbabilityBonusLimitName", 
    "getRerollCurrency", 
    "getRerollMaxAttempts", 
    "getRerollPrices", 
    "getStatsName", 
    "getType", 
    "getUseStats", 
    "getUserName", 
    "isEnabled", 
    "isFree", 
    "isRerollable", 
    "update", 
    "updateCount"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.factories.LootBox._LootBox__readFrequencyLimit

- Kind: method
- Signature: (limitsCfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "limitsCfg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 255, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox._LootBox__readProbabilityBonusLimit

- Kind: method
- Signature: (limitsCfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "limitsCfg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox._LootBox__readRerolls

- Kind: method
- Signature: (rerollCfg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "rerollCfg"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox._LootBox__updateByConfig

- Kind: method
- Signature: (self, lootBoxConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lootBoxConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getBonusInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 151, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getCategory

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 139, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getGuaranteedFrequency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 159, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getGuaranteedFrequencyName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getHistoryName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 188, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 107, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getInventoryCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 94, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getProbabilityBonusLimit

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 173, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getProbabilityBonusLimitName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 180, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getRerollCurrency

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 204, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getRerollMaxAttempts

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 212, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getRerollPrices

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 208, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getStatsName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 133, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getUseStats

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.getUserName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 113, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 101, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.isFree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 145, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.isRerollable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.update

- Kind: method
- Signature: (self, lootBoxConfig)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "lootBoxConfig"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 86, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.LootBox.updateCount

- Kind: method
- Signature: (self, invCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.LootBox", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "invCount"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/loot_box.py", 
    "first_line": 78, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Modification

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "effects", 
    "isWide", 
    "modValue", 
    "useNewWear"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.factories.Modification.effects

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Modification"
}

### gui.shared.gui_items.factories.Modification.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Modification", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Modification.modValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Modification", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "modType", 
      "default"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "0.0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1216, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Modification.useNewWear

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Modification"
}

### gui.shared.gui_items.factories.ModuleMechanicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_EXTRA_STATUSES", 
    "_GUI_SUPPORTED_MECHANICS", 
    "_mechanic", 
    "getExtraStatuses", 
    "guiName", 
    "isHidden", 
    "mechanic"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.factories.ModuleMechanicItem.getExtraStatuses

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ModuleMechanicItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/module_mechanic_item.py", 
    "first_line": 42, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ModuleMechanicItem.guiName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ModuleMechanicItem"
}

### gui.shared.gui_items.factories.ModuleMechanicItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ModuleMechanicItem"
}

### gui.shared.gui_items.factories.ModuleMechanicItem.mechanic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ModuleMechanicItem"
}

### gui.shared.gui_items.factories.OptionalDevice

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "_GUIEmblemID", 
    "_OptionalDevice__isUpgradeable", 
    "_OptionalDevice__isUpgraded", 
    "_compare", 
    "_getShortInfo", 
    "canUseDemountKit", 
    "getBigOverlayType", 
    "getBonusIcon", 
    "getBonusOverlay", 
    "getDeconstructPrice", 
    "getGUIEmblemID", 
    "getHighlightType", 
    "getInstalledVehicles", 
    "getOverlayIconName", 
    "getOverlayType", 
    "getRemovalPrice", 
    "getUpgradePrice", 
    "hasSimilarDevicesInstalled", 
    "isDeluxe", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernized", 
    "isRegular", 
    "isSimilarDevice", 
    "isTrophy", 
    "isUpgradable", 
    "isUpgraded", 
    "level", 
    "mayInstall", 
    "mayPurchaseUpgrade", 
    "mayPurchaseUpgradeWithExchange", 
    "mayRemove", 
    "shortDescription"
  ], 
  "bases": [
    "gui.shared.gui_items.artefacts.RemovableDevice"
  ]
}

### gui.shared.gui_items.factories.OptionalDevice._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 889, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 883, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.canUseDemountKit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.getBigOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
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
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 841, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 745, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getBonusOverlay

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 751, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getDeconstructPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 872, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 813, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getHighlightType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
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
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 816, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 806, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getOverlayIconName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 826, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getOverlayType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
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
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getRemovalPrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 712, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.getUpgradePrice

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 846, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.hasSimilarDevicesInstalled

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 767, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.isDeluxe

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 761, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 754, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.isModernized

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isRegular

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isSimilarDevice

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 782, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.isTrophy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isUpgradable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.isUpgraded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.OptionalDevice.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.mayPurchaseUpgrade

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.mayPurchaseUpgradeWithExchange

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 861, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.mayRemove

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/artefacts.py", 
    "first_line": 797, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.OptionalDevice.shortDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.OptionalDevice"
}

### gui.shared.gui_items.factories.Outfit

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 48, 
  "attribute_names": [
    "_Outfit__getTypeRegions", 
    "_Outfit__itemsCounter", 
    "_Outfit__styleProgressionLevel", 
    "_Outfit__styleSerialNumber", 
    "_construct", 
    "_containers", 
    "_id", 
    "_originalCDT", 
    "_styleDescr", 
    "_validateVehicle", 
    "_vehicleCD", 
    "adjust", 
    "chassis", 
    "clear", 
    "containers", 
    "copy", 
    "customizationDisplayType", 
    "diff", 
    "discard", 
    "getContainer", 
    "gun", 
    "has", 
    "hull", 
    "id", 
    "invalidate", 
    "invalidateItemsCounter", 
    "isEmpty", 
    "isEqual", 
    "items", 
    "itemsCounter", 
    "itemsFull", 
    "misc", 
    "modelsSet", 
    "originalCustomizationDisplayType", 
    "pack", 
    "patch", 
    "progressionLevel", 
    "removePreview", 
    "removeStyle", 
    "serialNumber", 
    "setContainer", 
    "setProgressionLevel", 
    "setSerialNumber", 
    "slots", 
    "slotsData", 
    "style", 
    "turret", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.HasStrCD"
  ]
}

### gui.shared.gui_items.factories.Outfit._Outfit__getTypeRegions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicleDescriptor", 
      "type", 
      "vehiclePartIds"
    ], 
    "code_flags": 16387, 
    "defaults": [
      "<default:__builtin__.tuple>"
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 648, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit._construct

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleType"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 294, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit._validateVehicle

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 641, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.adjust

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 614, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.containers

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 535, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.copy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.customizationDisplayType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 580, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.diff

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 355, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.discard

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.getContainer

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "areaID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 430, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.has

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 442, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.hull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.id

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.invalidate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 621, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.invalidateItemsCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 629, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.isEmpty

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 600, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.isEqual

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.items

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 542, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.itemsCounter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.itemsFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.misc

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.originalCustomizationDisplayType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 329, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.patch

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 372, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.progressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.removePreview

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.removeStyle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 635, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.setContainer

- Kind: method
- Signature: (self, areaID, container)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "areaID", 
      "container"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 436, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.setProgressionLevel

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 519, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.setSerialNumber

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 532, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.slots

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 572, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.slotsData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Outfit", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16483, 
    "defaults": [], 
    "filename": "scripts/client_common/vehicle_outfit/outfit.py", 
    "first_line": 561, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Outfit.style

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Outfit.vehicleCD

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Outfit"
}

### gui.shared.gui_items.factories.Paint

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "color", 
    "gloss", 
    "metallic"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.factories.Paint.color

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Paint"
}

### gui.shared.gui_items.factories.Paint.gloss

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Paint"
}

### gui.shared.gui_items.factories.Paint.metallic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Paint"
}

### gui.shared.gui_items.factories.PersonalNumber

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "digitsCount", 
    "fontInfo", 
    "getIconApplied", 
    "isMirrored", 
    "isWide", 
    "itemFullTypeName", 
    "numberIcon", 
    "numberIconUrl", 
    "previewTexture"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.factories.PersonalNumber.digitsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.PersonalNumber"
}

### gui.shared.gui_items.factories.PersonalNumber.fontInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.PersonalNumber"
}

### gui.shared.gui_items.factories.PersonalNumber.getIconApplied

- Kind: method
- Signature: (self, component)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PersonalNumber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "component"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1507, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PersonalNumber.isMirrored

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.PersonalNumber"
}

### gui.shared.gui_items.factories.PersonalNumber.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PersonalNumber", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1512, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PersonalNumber.itemFullTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.PersonalNumber"
}

### gui.shared.gui_items.factories.PersonalNumber.numberIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PersonalNumber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1516, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PersonalNumber.numberIconUrl

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PersonalNumber", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "number"
    ], 
    "code_flags": 16451, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PersonalNumber.previewTexture

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.PersonalNumber"
}

### gui.shared.gui_items.factories.PostProgressionItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 32, 
  "attribute_names": [
    "_PostProgressionItem__buildPostProgressionStep", 
    "_PostProgressionItem__itemsCache", 
    "_PostProgressionItem__postProgressionCtrl", 
    "_PostProgressionItem__state", 
    "_PostProgressionItem__stepsCache", 
    "_PostProgressionItem__tree", 
    "_PostProgressionItem__vehType", 
    "clone", 
    "getActiveModifications", 
    "getCompletion", 
    "getFirstPurchasableStep", 
    "getInstalledMultiIds", 
    "getRawTree", 
    "getState", 
    "getStep", 
    "getVehType", 
    "isActive", 
    "isAvailable", 
    "isDefined", 
    "isDisabled", 
    "isExists", 
    "isFeatureEnabled", 
    "isPrebattleSwitchDisabled", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isSetupSwitchActive", 
    "isVehSkillTree", 
    "itemTypeID", 
    "itemTypeName", 
    "iterOrderedSteps", 
    "iterUnorderedSteps", 
    "setState"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.shared.gui_items.factories.PostProgressionItem._PostProgressionItem__buildPostProgressionStep

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.clone

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 231, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.getActiveModifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "ignoreDisabled"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.getCompletion

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.getFirstPurchasableStep

- Kind: method
- Signature: (self, balance)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "balance"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.getInstalledMultiIds

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 199, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.getRawTree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 205, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "implicitCopy"
    ], 
    "code_flags": 67, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 210, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.getStep

- Kind: method
- Signature: (self, stepID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "stepID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 215, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.getVehType

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isActive

- Kind: method
- Signature: (self, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "veh"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 90, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "veh", 
      "unlockOnly"
    ], 
    "code_flags": 67, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 96, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isDefined

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 120, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isDisabled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "veh", 
      "settings", 
      "skipRentalIsOver"
    ], 
    "code_flags": 67, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 125, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "settings"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 130, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isFeatureEnabled

- Kind: method
- Signature: (self, featureName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "featureName"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 135, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isPrebattleSwitchDisabled

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 160, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isRoleSlotActive

- Kind: method
- Signature: (self, veh)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "veh"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 141, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 67, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 146, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isSetupSwitchActive

- Kind: method
- Signature: (self, veh, gID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "veh", 
      "gID"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 153, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.isVehSkillTree

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 164, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem"
}

### gui.shared.gui_items.factories.PostProgressionItem.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem"
}

### gui.shared.gui_items.factories.PostProgressionItem.iterOrderedSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 236, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.iterUnorderedSteps

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 241, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.PostProgressionItem.setState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.PostProgressionItem", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 67, 
    "defaults": [], 
    "filename": "scripts/client/gui/veh_post_progression/models/progression.py", 
    "first_line": 225, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_ProjectionDecal__getPreviewIcon", 
    "_ProjectionDecal__getPreviewParams", 
    "_ProjectionDecal__previewIcon", 
    "_matchVehicleTags", 
    "canBeMirroredHorizontally", 
    "canBeMirroredOnlyVertically", 
    "canBeMirroredVertically", 
    "direction", 
    "formfactor", 
    "icon", 
    "iconByProgressionLevel", 
    "iconUrl", 
    "iconUrlByProgressionLevel", 
    "isWide", 
    "previewIcon", 
    "previewIconByProgressionLevel", 
    "previewIconRes", 
    "previewIconResByProgressionLevel", 
    "previewIconUrlByProgressionLevel", 
    "scaleFactorId"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Decal"
  ]
}

### gui.shared.gui_items.factories.ProjectionDecal._ProjectionDecal__getPreviewIcon

- Kind: method
- Signature: (icon)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "icon"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1460, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal._ProjectionDecal__getPreviewParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "size", 
      "innerSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1453, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal._matchVehicleTags

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1448, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal.canBeMirroredHorizontally

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.ProjectionDecal.canBeMirroredOnlyVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.ProjectionDecal.canBeMirroredVertically

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.ProjectionDecal.direction

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.ProjectionDecal.formfactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.ProjectionDecal.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.ProjectionDecal.iconByProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "size", 
      "innerSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1422, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal.iconUrl

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.ProjectionDecal.iconUrlByProgressionLevel

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "size", 
      "innerSize"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1433, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1444, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal.previewIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.ProjectionDecal.previewIconByProgressionLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1389, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal.previewIconRes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.ProjectionDecal.previewIconResByProgressionLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1411, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal.previewIconUrlByProgressionLevel

- Kind: method
- Signature: (self, level)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "level"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1400, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.ProjectionDecal.scaleFactorId

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ProjectionDecal"
}

### gui.shared.gui_items.factories.Sequence

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 1, 
  "attribute_names": [
    "sequenceName"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.factories.Sequence.sequenceName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Sequence"
}

### gui.shared.gui_items.factories.Shell

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 25, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_count", 
    "_getAltPrice", 
    "_getFormatLongUserName", 
    "_getShortInfoKey", 
    "_sortByType", 
    "count", 
    "defaultLayoutValue", 
    "getAdvancedTooltipKey", 
    "getBonusIcon", 
    "getGUIEmblemID", 
    "getShellMechanicItems", 
    "getShopIcon", 
    "icon", 
    "isDamageMutable", 
    "isInOtherLayout", 
    "isInSetup", 
    "isInstalled", 
    "isModernMechanics", 
    "isNonPiercingDamageMechanics", 
    "level", 
    "longUserName", 
    "longUserNameAbbr", 
    "mechanics", 
    "type"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.factories.Shell._getAltPrice

- Kind: method
- Signature: (self, buyPrice, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "buyPrice", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 551, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell._getFormatLongUserName

- Kind: method
- Signature: (self, kind)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "kind"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 570, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 596, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 601, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.count

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.Shell.defaultLayoutValue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.Shell.getAdvancedTooltipKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 510, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.getBonusIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "small"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 513, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 521, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.getShellMechanicItems

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 524, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 533, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.Shell.isDamageMutable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 506, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.isInOtherLayout

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 548, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.isInSetup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "setupIndex", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 545, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Shell", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 538, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Shell.isModernMechanics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.Shell.isNonPiercingDamageMechanics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.Shell.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.Shell.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.Shell.longUserNameAbbr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.Shell.mechanics

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.Shell.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Shell"
}

### gui.shared.gui_items.factories.ShellMechanicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_GUI_SUPPORTED_MECHANICS", 
    "_ShellMechanicItem__mechanicSubtype", 
    "_ShellMechanicItem__rank", 
    "hasVideo", 
    "mechanicSubtype", 
    "priority", 
    "rank"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem"
  ]
}

### gui.shared.gui_items.factories.ShellMechanicItem.hasVideo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ShellMechanicItem"
}

### gui.shared.gui_items.factories.ShellMechanicItem.mechanicSubtype

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ShellMechanicItem"
}

### gui.shared.gui_items.factories.ShellMechanicItem.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ShellMechanicItem"
}

### gui.shared.gui_items.factories.ShellMechanicItem.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.ShellMechanicItem"
}

### gui.shared.gui_items.factories.StatTracker

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getStatValue", 
    "hasSlot", 
    "trackedStatistic"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Attachment"
  ]
}

### gui.shared.gui_items.factories.StatTracker.getStatValue

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.StatTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1677, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.StatTracker.hasSlot

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.StatTracker", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1670, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.StatTracker.trackedStatistic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.StatTracker"
}

### gui.shared.gui_items.factories.Style

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 40, 
  "attribute_names": [
    "_Style__createOutfit", 
    "_Style__dependenciesByIntCD", 
    "_Style__outfits", 
    "_Style__serialNumber", 
    "_changableTypes", 
    "_itemsCache", 
    "alternateItems", 
    "canBeEditedForVehicle", 
    "changeableSlotTypes", 
    "getAdditionalOutfit", 
    "getAlteredOutfit", 
    "getAlternateItem", 
    "getDependenciesIntCDs", 
    "getDescription", 
    "getOutfit", 
    "getRentInfo", 
    "getUpgradePrice", 
    "iconByProgressionLevel", 
    "iconUrlByProgressionLevel", 
    "is3D", 
    "isEditable", 
    "isEditedForVehicle", 
    "isInstallableOnVehicle", 
    "isItemInstallable", 
    "isLockedOnVehicle", 
    "isProgression", 
    "isProgressionPurchasable", 
    "isProgressionRequired", 
    "isProgressionRequiredCanBeEdited", 
    "isProgressive", 
    "isRentable", 
    "isRented", 
    "isWide", 
    "isWithSerialNumber", 
    "maxProgressionLevel", 
    "modelsSet", 
    "rentCount", 
    "serialNumber", 
    "userType", 
    "userTypeID"
  ], 
  "bases": [
    "gui.shared.gui_items.customization.c11n_items.Customization"
  ]
}

### gui.shared.gui_items.factories.Style._Style__createOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "vehicleCD", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2013, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.alternateItems

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.canBeEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1933, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.changeableSlotTypes

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.getAdditionalOutfit

- Kind: method
- Signature: (self, level, season, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "level", 
      "season", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.getAlteredOutfit

- Kind: method
- Signature: (self, itemType, itemID, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID", 
      "vehicleCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.getAlternateItem

- Kind: method
- Signature: (self, itemType, itemID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "itemType", 
      "itemID"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1848, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.getDependenciesIntCDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1855, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.getOutfit

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "season", 
      "vehicleCD", 
      "diff"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.getRentInfo

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1880, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.getUpgradePrice

- Kind: method
- Signature: (self, currentLvl, targetLvl)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "currentLvl", 
      "targetLvl"
    ], 
    "code_flags": 16387, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.iconByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1997, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.iconUrlByProgressionLevel

- Kind: method
- Signature: (self, _)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 2001, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.is3D

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.isEditable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.isEditedForVehicle

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1985, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.isInstallableOnVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "criteria"
    ], 
    "code_flags": 16451, 
    "defaults": [
      "<default:gui.shared.utils.requesters.ItemsRequester.RequestCriteria>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1973, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.isItemInstallable

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "item"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1970, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.isLockedOnVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.isProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.isProgressionPurchasable

- Kind: method
- Signature: (self, progressionLevel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "progressionLevel"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1925, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.isProgressionRequired

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.isProgressionRequiredCanBeEdited

- Kind: method
- Signature: (self, vehicleIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleIntCD"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1967, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.isProgressive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.isWide

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Style", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/customization/c11n_items.py", 
    "first_line": 1921, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Style.isWithSerialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.maxProgressionLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.modelsSet

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.rentCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.serialNumber

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Style.userTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Style"
}

### gui.shared.gui_items.factories.Tankman

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 128, 
  "attribute_names": [
    "NO_VEHICLE_INV_ID", 
    "ROLES", 
    "TANKMEN_ROLES_ORDER", 
    "_NON_COMMANDER_SKILLS", 
    "_Tankman__brotherhoodMarkedAsActive", 
    "_Tankman__descriptor", 
    "_Tankman__packSkill", 
    "_bonusSkills", 
    "_buildSkills", 
    "_buildSkillsMap", 
    "_combinedRoles", 
    "_comparator", 
    "_compare", 
    "_dismissedAt", 
    "_equippedSkinID", 
    "_invID", 
    "_isDismissed", 
    "_itemTypeID", 
    "_itemTypeName", 
    "_itemsCache", 
    "_nationID", 
    "_skills", 
    "_skillsMap", 
    "_skinID", 
    "_vehicleBonuses", 
    "_vehicleDescr", 
    "_vehicleInvID", 
    "_vehicleNativeDescr", 
    "_vehicleSlotIdx", 
    "allSkillsLearned", 
    "availableSkills", 
    "bigIconDynAccessorWithSkin", 
    "bonusRoles", 
    "bonusSkills", 
    "bonusSkillsCount", 
    "bonusSkillsCountByRole", 
    "bonusSkillsLevels", 
    "bonusSlotsLevels", 
    "brotherhoodIsActive", 
    "buildBonusSkills", 
    "canHaveBoosterBonus", 
    "canLearnSkills", 
    "canUseSkillsInCurrentVehicle", 
    "combinedRoles", 
    "crewLevelIncrease", 
    "currentVehicleSkillsEfficiency", 
    "descriptor", 
    "dismissedAt", 
    "earnedSkills", 
    "earnedSkillsCount", 
    "efficiencyRoleLevel", 
    "extensionLessIcon", 
    "extensionLessIconRank", 
    "firstUserName", 
    "freeSkills", 
    "freeSkillsCount", 
    "freeSkillsNames", 
    "fullUserName", 
    "getDescription", 
    "getExtensionLessIconWithSkin", 
    "getFullUserNameWithSkin", 
    "getKpi", 
    "getNextLevelXpCost", 
    "getNextSkillXpCost", 
    "getPossibleSkills", 
    "getPossibleSkillsByRole", 
    "getVehicle", 
    "hasLowEfficiencyOnCurrentVehicle", 
    "hasNewSkill", 
    "hasSkillToLearn", 
    "icon", 
    "iconRank", 
    "invID", 
    "isDismissed", 
    "isFemale", 
    "isInNativeTank", 
    "isInPremiumTank", 
    "isInSkin", 
    "isInTank", 
    "isLockedByVehicle", 
    "isMaxCurrentVehicleSkillsEfficiency", 
    "isMaxRoleEfficiency", 
    "isMaxRoleLevel", 
    "isMaxSkillEfficiency", 
    "isRestorable", 
    "isSearchableByName", 
    "isSearchableBySkinName", 
    "isUntrained", 
    "itemTypeID", 
    "itemTypeName", 
    "lastUserName", 
    "loreDescription", 
    "maxSkillsCount", 
    "nationID", 
    "nativeTankRealRoleLevel", 
    "newBonusSkillsCountByRole", 
    "newFreeSkillsCount", 
    "newSkillsCount", 
    "rankUserName", 
    "realRoleLevel", 
    "rebuildSkills", 
    "role", 
    "roleLevel", 
    "roleUserName", 
    "roles", 
    "rolesInNativeVehicle", 
    "selectedFreeSkillsCount", 
    "setBrotherhoodActivity", 
    "setCombinedRoles", 
    "skillAlreadyLearned", 
    "skillIsInProgress", 
    "skillRoles", 
    "skills", 
    "skillsCount", 
    "skillsEfficiency", 
    "skillsEfficiencyXP", 
    "skillsInProgress", 
    "skillsLevels", 
    "skillsMap", 
    "skin", 
    "skinID", 
    "updateBonusesFromVehicle", 
    "vehicleBonuses", 
    "vehicleDescr", 
    "vehicleInvID", 
    "vehicleNativeDescr", 
    "vehicleNativeType", 
    "vehicleSlotIdx"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.factories.Tankman._Tankman__packSkill

- Kind: method
- Signature: (self, skillItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 935, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman._buildSkills

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman._buildSkillsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 277, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 932, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman._equippedSkinID

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 280, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.allSkillsLearned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 819, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.availableSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 639, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.bigIconDynAccessorWithSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.bonusRoles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 890, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.bonusSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.bonusSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.bonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.bonusSkillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.bonusSlotsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.brotherhoodIsActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 906, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.buildBonusSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "proxy", 
      "bonusSkillsLevels", 
      "bonusRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.canHaveBoosterBonus

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.canLearnSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.canUseSkillsInCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.combinedRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.crewLevelIncrease

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.currentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.dismissedAt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.earnedSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.earnedSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.efficiencyRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.extensionLessIcon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.extensionLessIconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.firstUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.freeSkills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.freeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.freeSkillsNames

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.fullUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 774, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.getExtensionLessIconWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 769, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.getFullUserNameWithSkin

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 779, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.getKpi

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.getNextLevelXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 701, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.getNextSkillXpCost

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 723, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.getPossibleSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.getPossibleSkillsByRole

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "target"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "<default:gui.shared.gui_items.Tankman.Target>"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 842, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.getVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.hasLowEfficiencyOnCurrentVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.hasNewSkill

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "useCombinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 660, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.hasSkillToLearn

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 876, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.iconRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isDismissed

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isFemale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isInNativeTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isInPremiumTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isInSkin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isInTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isLockedByVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 793, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.isMaxCurrentVehicleSkillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isMaxRoleEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isMaxRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isMaxSkillEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.isRestorable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.isSearchableByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 784, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.isSearchableBySkinName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "name"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 787, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.isUntrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.itemTypeID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.itemTypeName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.lastUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.loreDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.maxSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.nationID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.nativeTankRealRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.newBonusSkillsCountByRole

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.newFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.newSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.rankUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.realRoleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.rebuildSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 918, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.roleLevel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.roleUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.roles

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 881, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.rolesInNativeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 893, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.selectedFreeSkillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.setBrotherhoodActivity

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "active"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 909, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.setCombinedRoles

- Kind: method
- Signature: (self, combinedRoles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "combinedRoles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 915, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.skillAlreadyLearned

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 809, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.skillIsInProgress

- Kind: method
- Signature: (self, skillName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillName"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 812, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.skillRoles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.skills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.skillsCount

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.skillsEfficiency

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.skillsEfficiencyXP

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.skillsInProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.skillsLevels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.skillsMap

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.skin

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.skinID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.updateBonusesFromVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Tankman", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Tankman.py", 
    "first_line": 923, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Tankman.vehicleBonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.vehicleDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.vehicleInvID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.vehicleNativeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.vehicleNativeType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.Tankman.vehicleSlotIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Tankman"
}

### gui.shared.gui_items.factories.TankmanDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 16, 
  "attribute_names": [
    "PREMIUM_TANK_DEFAULT_CREW_XP_FACTOR", 
    "_TankmanDossier__formatValueForUI", 
    "_TankmanDossier__getBattlesLeftOnPremiumVehicle", 
    "_TankmanDossier__getCurrentSkillIcon", 
    "_TankmanDossier__getNextSkillBattlesLeft", 
    "_TankmanDossier__isNewSkillReady", 
    "_TankmanDossier__packStat", 
    "_TankmanDossier__packWotPlus", 
    "_getDossierItem", 
    "_getStudyingBlock", 
    "_wotPlusCtrl", 
    "getAvgXP", 
    "getBattlesCount", 
    "getStats", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.TankmanDossierStats"
  ]
}

### gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__formatValueForUI

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 310, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__getBattlesLeftOnPremiumVehicle

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "value"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 315, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__getCurrentSkillIcon

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 279, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__getNextSkillBattlesLeft

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__isNewSkillReady

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 269, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__packStat

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 7, 
    "argument_names": [
      "self", 
      "name", 
      "value", 
      "imageType", 
      "image", 
      "usePremiumXpFactor", 
      "isSecondActive"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "False", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__packWotPlus

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 325, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 265, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier._getStudyingBlock

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 230, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier.getAvgXP

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 191, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 202, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier.getStats

- Kind: method
- Signature: (self, tankman)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "tankman"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 207, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 182, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.TankmanDossier.unpack

- Kind: method
- Signature: (tmanCompDescr, dossierCD, extDossierDump)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.TankmanDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "tmanCompDescr", 
      "dossierCD", 
      "extDossierDump"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 186, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 340, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__calcMinMaxRentDuration

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2903, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__calcSellPrice

- Kind: method
- Signature: (self, proxy, price)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "price"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2874, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__createModules

- Kind: method
- Signature: (self, vehDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 563, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__getCrewSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2354, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__getCustomOutfitComponent

- Kind: method
- Signature: (self, proxy, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 917, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__getEmptyOutfitComponent

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2920, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__getOutfit

- Kind: method
- Signature: (self, component, vehicleCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "component", 
      "vehicleCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2930, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__getRentableState

- Kind: method
- Signature: (self, state, isCurrentPlayer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1676, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__getStateLevel

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1696, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__hasModulesToSelect

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2891, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__initAnchors

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 618, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._Vehicle__prbDispatcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle._buildCrew

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 873, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._calcDefaultSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 865, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._calcSellPrice

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 862, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._compare

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2854, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._getDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 868, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._getShortInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "expanded"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2840, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._mayPurchase

- Kind: method
- Signature: (self, price, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "price", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2834, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._parseCompDescr

- Kind: method
- Signature: (self, compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "compactDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 896, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._parserOptDevs

- Kind: method
- Signature: (cls, layoutList, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "cls", 
      "layoutList", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 927, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle._sortByType

- Kind: method
- Signature: (self, other)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "other"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2867, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.activeInNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.ammoMaxSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.ammoMinSize

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.battleAbilities

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.battleBoosters

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.buyPrices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.calcCrewBonuses

- Kind: method
- Signature: (self, crew, proxy, fromBattle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "crew", 
      "proxy", 
      "fromBattle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 780, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.canNotBeSold

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.canSell

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.canTradeIn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.canTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.chassis

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.checkUndamagedState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "state", 
      "isCurrnentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1655, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.clanLock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.clearCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1649, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.clearPostProgression

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2169, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.compactDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.consumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.copyCrew

- Kind: method
- Signature: (self, otherVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "otherVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 595, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.createAppliedOutfits

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 900, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.crew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.crewIndices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.currentSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.dailyXPFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.discountPercentage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.engine

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.fuelTank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.fullDescription

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.getAllNationGroupVehs

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1525, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getAnchorBySlotId

- Kind: method
- Signature: (self, slotType, areaId, regionIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId", 
      "regionIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 720, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getAnchors

- Kind: method
- Signature: (self, slotType, areaId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "slotType", 
      "areaId"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 714, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getAnyOutfitSeason

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2764, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getAutoUnlockedItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2327, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getAutoUnlockedItemsMap

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2332, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2750, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getBuiltInEquipmentIDs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2744, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getC11nItemNoveltyCounter

- Kind: method
- Signature: (self, proxy, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "proxy", 
      "item"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1537, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getC11nItemsNoveltyCounter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 5, 
    "argument_names": [
      "self", 
      "proxy", 
      "itemTypes", 
      "season", 
      "itemFilter"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1544, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getCrewBySkillLevels

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 10, 
    "argument_names": [
      "self", 
      "defRoleLevel", 
      "skillsByIdxs", 
      "levelByIdxs", 
      "nativeVehsByIdxs", 
      "activateBrotherhood", 
      "skillLevelsByIdxs", 
      "skillsEfficiencyByIdxs", 
      "rolesBonusSkills", 
      "bonusSkillsLevels"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "", 
      "", 
      "False", 
      "", 
      "", 
      "", 
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2597, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getCrewWithSkills

- Kind: method
- Signature: (self, skillNames)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2414, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getCrewWithoutAllSkills

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2571, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getCrewWithoutSelectedSkills

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "skillNames"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2487, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getCrystalsEarnedInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1982, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getCustomState

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1645, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getDisclaimerTag

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2284, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getDisclaimerUrl

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2292, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getEliteStatusProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1005, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getExtraIconInfo

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "_"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 950, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2316, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getMechanics

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehDescr", 
      "withOverrides"
    ], 
    "code_flags": 24579, 
    "defaults": [
      "", 
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 837, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getNewC11nItems

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1575, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2675, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getOutfitComponent

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2687, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getPerfectCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2405, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getPersonalDiscountPrice

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 770, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getRentPackage

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2297, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getRentPackageActionPrc

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "rentID"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2319, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getRentPackagesInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 977, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getSimilarCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2379, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getState

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "isCurrentPlayer"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1588, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getTankmanBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 829, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getTankmanIDBySlotIdx

- Kind: method
- Signature: (self, slotIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 823, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getUnlockDescrByIntCD

- Kind: method
- Signature: (self, intCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "intCD"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 773, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getUnlocksDescr

- Kind: method
- Signature: (self, unlockIdx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2346, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getUnlocksDescrs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24675, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2340, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.getVehicleMechanicItems

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 857, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.groupIDs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.gun

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasBattleTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasBonusCamo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2747, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.hasConsumables

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasDisclaimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2800, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.hasLimitedRestore

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2808, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.hasLockMode

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1994, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.hasModulesToSelect

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasNationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasOptionalDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasOutfit

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2715, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.hasOutfitWithItems

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2724, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.hasRentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasRestoreCooldown

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2815, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.hasShells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.hasStyle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "styleId", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "8"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2740, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.hasTurrets

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.health

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.icon

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.iconContour

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.iconSmall

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.iconUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.iconUniqueLight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.ignoreRoleIncompatibility

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.initCrew

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 606, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.installPostProgression

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "customState", 
      "ignoreDisabled", 
      "rebuildAttrs"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False", 
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2177, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.installPostProgressionItem

- Kind: method
- Signature: (self, postProgressionItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "postProgressionItem"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2187, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.invID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAlive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAmmoCanSwitch

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAmmoEmpty

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAmmoFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAmmoFullInSetups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "setupIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1522, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isAmmoNotFullInSetups

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAutoBattleBoosterEquip

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2079, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isAutoEquip

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAutoEquipFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2214, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isAutoLoad

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAutoLoadFull

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2209, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isAutoRentStyle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAutoRepair

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAutoReturn

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isAwaitingBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isBroken

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isCollectible

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isCrewFull

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isCrewFullyTrained

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isCrewHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isCrewLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isCustomStateSet

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1652, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isCustomizationEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2198, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isDisabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isDisabledForBuy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isDisabledInPremIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isDisabledInRoaming

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isEarnCrystals

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isEpicActionVehicle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isEquipmentLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isEvent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isExcludedFromSandbox

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isExternalRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isFavorite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isForbiddenToBattle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2831, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isFreeExchange

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isFreeXpReserve

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isFullyElite

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isGroupReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1693, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isInBattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isInPrebattle

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isInUnit

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isInfiniteRotationGroup

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isModeHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isNationChangeAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isObserver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isOnlyForBattleRoyaleBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isOnlyForClanWarsBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isOnlyForComp7Battles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isOnlyForEpicBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isOnlyForEventBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isOnlyForMapsTrainingBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isOptionalDevicesLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isOutfitLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isPostProgressionActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isPostProgressionExists

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isPremiumIGR

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isPreviewAllowed

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1326, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isProgressionDecalsOnly

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isPurchased

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isReadyToFight

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isReadyToPrebattle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "checkForRent"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "True"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2007, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isReadyToTradeOff

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isRecentlyRestored

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2822, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isRentAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isRentPromotion

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isRentable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isRented

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isRestoreAvailable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2792, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isRestorePossible

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2781, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isRoleSlotActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isRoleSlotExists

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "externalState"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2161, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isRotationApplied

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1690, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isRotationGroupLocked

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isScout

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isSeasonRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isSecret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isSelected

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isSetupSwitchActive

- Kind: method
- Signature: (self, groupID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "groupID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.isSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isStorageHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isTelecom

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isTelecomDealOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isTelecomRent

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isTrackWithinTrack

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isTradeInAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isTradeOffAvailable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isUnique

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isUnrecoverable

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isUnsuitableToQueue

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isWheeledTech

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isWotPlus

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.isXPToTman

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.lastCrew

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.level

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.lock

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.longDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.longUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.maxRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.mayPurchase

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2220, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.mayRent

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.mayRestore

- Kind: method
- Signature: (self, money)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "money"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2249, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.mayRestoreWithExchange

- Kind: method
- Signature: (self, money, exchangeRate)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "money", 
      "exchangeRate"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2263, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.minRentDuration

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.minRentPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.miscAttrs

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.modelState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.modules

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.optDevices

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.outfits

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.postProgression

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.postProgressionAvailability

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "unlockOnly"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "False"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2165, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.radio

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.removeOutfitForSeason

- Kind: method
- Signature: (self, season)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "season"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2695, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.rentCompensation

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rentExpiryState

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rentExpiryTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rentLeftBattles

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rentLeftTime

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rentLeftWins

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rentPackages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rentalIsActive

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rentalIsOver

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.repairCost

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.restorePrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.role

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.roleActions

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.roleActionsLabels

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.roleLabel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rotationBattlesLeft

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rotationGroupIdx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.rotationGroupNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.searchableShortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.searchableUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.setCustomOutfit

- Kind: method
- Signature: (self, season, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "season", 
      "outfit"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2703, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.setCustomState

- Kind: method
- Signature: (self, state)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "state"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 1640, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.setOutfits

- Kind: method
- Signature: (self, fromVehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.Vehicle", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "fromVehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/Vehicle.py", 
    "first_line": 2711, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.Vehicle.settings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.setupLayouts

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.shells

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.shortDescriptionSpecial

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.shortUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.tags

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.tradeInBuyPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.tradeOffPrice

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.tradeOffPriceFactor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.turret

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.type

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.typeBigIconResource

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.typeDescr

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.typeOfLockingArena

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.typeUserName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.unlockedBy

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.userName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.Vehicle.xp

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.Vehicle"
}

### gui.shared.gui_items.factories.VehicleChassis

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_getShortInfoKey", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getShopIcon", 
    "hasAutoSiege", 
    "hasMechanic", 
    "iconName", 
    "isInstalled", 
    "isWheeledChassis", 
    "isWheeledOnSpotRotationChassis"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.factories.VehicleChassis._getShortInfoKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 163, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleChassis.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 152, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleChassis.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 127, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleChassis.getShopIcon

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "size"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "360x270"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 157, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleChassis.hasAutoSiege

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 140, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleChassis.hasMechanic

- Kind: method
- Signature: (self, mechanic)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "mechanic"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 143, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleChassis.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis"
}

### gui.shared.gui_items.factories.VehicleChassis.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 124, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleChassis.isWheeledChassis

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 134, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleChassis.isWheeledOnSpotRotationChassis

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleChassis", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 137, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleDossier

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDossierItem", 
    "getCompactDescriptor", 
    "pack", 
    "unpack"
  ], 
  "bases": [
    "gui.shared.gui_items.dossier._Dossier", 
    "gui.shared.gui_items.dossier.stats.VehicleDossierStats"
  ]
}

### gui.shared.gui_items.factories.VehicleDossier._getDossierItem

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 104, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleDossier.getCompactDescriptor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 92, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleDossier.pack

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleDossier", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 95, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleDossier.unpack

- Kind: method
- Signature: (dossierCD, vehTypeCD, playerDBID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleDossier", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "dossierCD", 
      "vehTypeCD", 
      "playerDBID"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/dossier/__init__.py", 
    "first_line": 99, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleEngine

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "getConflictedEquipments", 
    "getInstalledVehicles", 
    "hasMechanic", 
    "iconName", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.factories.VehicleEngine.getConflictedEquipments

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleEngine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicle"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 363, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleEngine.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleEngine", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 356, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleEngine.hasMechanic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleEngine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 381, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleEngine.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleEngine"
}

### gui.shared.gui_items.factories.VehicleEngine.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleEngine", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 353, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleFuelTank

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 2, 
  "attribute_names": [
    "getInstalledVehicles", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.factories.VehicleFuelTank.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleFuelTank", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 401, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleFuelTank.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleFuelTank", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 398, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 26, 
  "attribute_names": [
    "_MECHANICS_FACTORY", 
    "_defaultAmmo", 
    "_getDefaultAmmo", 
    "_getMaxAmmo", 
    "_getShortInfoKey", 
    "_maxAmmo", 
    "defaultAmmo", 
    "getDescriptor", 
    "getGUIEmblemID", 
    "getInstalledVehicles", 
    "getReloadingType", 
    "hasMechanic", 
    "iconName", 
    "isAutoReloadable", 
    "isAutoReloadableWithBoost", 
    "isAutoShoot", 
    "isClipGun", 
    "isDamageMutable", 
    "isDualGun", 
    "isInstalled", 
    "isLowChargeShotGun", 
    "isNonPiercingDamage", 
    "isTwinGun", 
    "maxAmmo", 
    "mayInstall", 
    "userType"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.factories.VehicleGun._getDefaultAmmo

- Kind: method
- Signature: (self, proxy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "proxy"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 323, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun._getMaxAmmo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 320, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun._getShortInfoKey

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 333, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.defaultAmmo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

### gui.shared.gui_items.factories.VehicleGun.getDescriptor

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehDescr"
    ], 
    "code_flags": 24579, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 309, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.getGUIEmblemID

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 304, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 276, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.getReloadingType

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 233, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.hasMechanic

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "mechanic", 
      "vehDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 314, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

### gui.shared.gui_items.factories.VehicleGun.isAutoReloadable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 242, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.isAutoReloadableWithBoost

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 246, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.isAutoShoot

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 254, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.isClipGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 237, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.isDamageMutable

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 270, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.isDualGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 258, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 223, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.isLowChargeShotGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 266, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.isNonPiercingDamage

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 273, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.isTwinGun

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicleDescr"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 262, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.maxAmmo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

### gui.shared.gui_items.factories.VehicleGun.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleGun", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 226, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleGun.userType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleGun"
}

### gui.shared.gui_items.factories.VehicleMechanicItem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "_VehicleMechanicItem__getMechanicProperties", 
    "_VehicleMechanicItem__mechanic", 
    "_VehicleMechanicItem__vehIntCD", 
    "guiName", 
    "hasVideo", 
    "isHidden", 
    "mechanic", 
    "priority", 
    "rank", 
    "staticParams"
  ], 
  "bases": [
    "gui.shared.gui_items.gui_item.GUIItem"
  ]
}

### gui.shared.gui_items.factories.VehicleMechanicItem._VehicleMechanicItem__getMechanicProperties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem", 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "self"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_mechanics/vehicle_mechanic_item.py", 
    "first_line": 60, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleMechanicItem.guiName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

### gui.shared.gui_items.factories.VehicleMechanicItem.hasVideo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

### gui.shared.gui_items.factories.VehicleMechanicItem.isHidden

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

### gui.shared.gui_items.factories.VehicleMechanicItem.mechanic

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

### gui.shared.gui_items.factories.VehicleMechanicItem.priority

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

### gui.shared.gui_items.factories.VehicleMechanicItem.rank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

### gui.shared.gui_items.factories.VehicleMechanicItem.staticParams

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleMechanicItem"
}

### gui.shared.gui_items.factories.VehicleRadio

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "getInstalledVehicles", 
    "iconName", 
    "isInstalled"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.factories.VehicleRadio.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleRadio", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 418, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleRadio.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleRadio"
}

### gui.shared.gui_items.factories.VehicleRadio.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleRadio", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 415, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleTurret

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "getInstalledVehicles", 
    "iconName", 
    "isGunCarriage", 
    "isInstalled", 
    "mayInstall"
  ], 
  "bases": [
    "gui.shared.gui_items.vehicle_modules.VehicleModule"
  ]
}

### gui.shared.gui_items.factories.VehicleTurret.getInstalledVehicles

- Kind: method
- Signature: (self, vehicles)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleTurret", 
  "signature_details": {
    "arg_count": 2, 
    "argument_names": [
      "self", 
      "vehicles"
    ], 
    "code_flags": 24643, 
    "defaults": [], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 194, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleTurret.iconName

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleTurret"
}

### gui.shared.gui_items.factories.VehicleTurret.isGunCarriage

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.gui_items.factories.VehicleTurret"
}

### gui.shared.gui_items.factories.VehicleTurret.isInstalled

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleTurret", 
  "signature_details": {
    "arg_count": 3, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx"
    ], 
    "code_flags": 24643, 
    "defaults": [
      ""
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 175, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories.VehicleTurret.mayInstall

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.shared.gui_items.factories.VehicleTurret", 
  "signature_details": {
    "arg_count": 4, 
    "argument_names": [
      "self", 
      "vehicle", 
      "slotIdx", 
      "gunCD"
    ], 
    "code_flags": 24643, 
    "defaults": [
      "", 
      "0"
    ], 
    "filename": "scripts/client/gui/shared/gui_items/vehicle_modules.py", 
    "first_line": 178, 
    "kind": "python_code_object", 
    "varargs": false, 
    "varkw": false
  }
}

### gui.shared.gui_items.factories._NONE_GUI_ITEM_TYPE

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.int"
}

### gui.shared.gui_items.factories._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.shared.gui_items.factories.getTypeOfCompactDescr

- Kind: function
- Signature: (compactDescr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true, 
  "signature_details": {
    "arg_count": 1, 
    "argument_names": [
      "compactDescr"
    ], 
    "code_flags": 16451, 
    "defaults": [], 
    "filename": "scripts/common/items/__init__.py", 
    "first_line": 375, 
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

- gui.shared.gui_items.factories.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.factories.AccountDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.factories.AccountDossier._makeSeasonDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.factories.AccountDossier.getGlobalRating (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.factories.AccountDossier.getRated7x7SeasonDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.factories.AccountDossier.getRated7x7Seasons (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.factories.AccountDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier — DECLARES_METHOD → gui.shared.gui_items.factories.AccountDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.factories.AccountDossier — INHERITS → gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.factories.AccountDossier — INHERITS → gui.shared.gui_items.dossier.stats.AccountDossierStats (Runtime class __bases__)
- gui.shared.gui_items.factories.Attachment — DECLARES_METHOD → gui.shared.gui_items.factories.Attachment.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.Attachment — DECLARES_METHOD → gui.shared.gui_items.factories.Attachment.hasSlot (Runtime class dictionary)
- gui.shared.gui_items.factories.Attachment — DECLARES_METHOD → gui.shared.gui_items.factories.Attachment.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.applyType (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.attachmentLogic (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.crashModelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.hangarModelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.leftModelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.modelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.previewTexture (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.rightModelName (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.rotatable (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.scalable (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.scaleFactorId (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.sequenceId (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.size (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Attachment.texture (Runtime property descriptor)
- gui.shared.gui_items.factories.Attachment — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.factories.BattleAbility._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.factories.BattleAbility.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.factories.BattleAbility.getSubTypeName (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.factories.BattleAbility.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.factories.BattleAbility.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.factories.BattleAbility.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.factories.BattleAbility.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.factories.BattleAbility.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_METHOD → gui.shared.gui_items.factories.BattleAbility.setLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.factories.BattleAbility.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.factories.BattleAbility.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.factories.BattleAbility.level (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.factories.BattleAbility.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.factories.BattleAbility.shortFilterAlert (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility — DECLARES_PROPERTY → gui.shared.gui_items.factories.BattleAbility.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleAbility — INHERITS → gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getAffectedSkillName (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getAffectedSkillUserName (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getBuiltinPerkBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getBuiltinPerkBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getCrewBonus (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getCrewBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getCrewBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getOptDeviceBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getOptDeviceBoosterGainValue (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isAffectOnCrewLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isAffectedSkillLearnt (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isAffectsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isBuiltinPerkBooster (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isCrewBooster (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isHideIfNotInShop (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.isOptionalDeviceCompatible (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_METHOD → gui.shared.gui_items.factories.BattleBooster.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_PROPERTY → gui.shared.gui_items.factories.BattleBooster.isForSale (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_PROPERTY → gui.shared.gui_items.factories.BattleBooster.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleBooster — DECLARES_PROPERTY → gui.shared.gui_items.factories.BattleBooster.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.BattleBooster — INHERITS → gui.shared.gui_items.artefacts.Equipment (Runtime class __bases__)
- gui.shared.gui_items.factories.Camouflage — DECLARES_METHOD → gui.shared.gui_items.factories.Camouflage.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.Camouflage — DECLARES_METHOD → gui.shared.gui_items.factories.Camouflage.getSpecialArgs (Runtime class dictionary)
- gui.shared.gui_items.factories.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.factories.Camouflage.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.factories.Camouflage.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.factories.Camouflage.imageOptions (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.factories.Camouflage.isFullRGB (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.factories.Camouflage.palettes (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.factories.Camouflage.rotation (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.factories.Camouflage.scales (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.factories.Camouflage.tiling (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage — DECLARES_PROPERTY → gui.shared.gui_items.factories.Camouflage.tilingSettings (Runtime property descriptor)
- gui.shared.gui_items.factories.Camouflage — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.ChassisMechanicItem — DECLARES_METHOD → gui.shared.gui_items.factories.ChassisMechanicItem.getExtraStatuses (Runtime class dictionary)
- gui.shared.gui_items.factories.ChassisMechanicItem — INHERITS → gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem (Runtime class __bases__)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook._bookData (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook._crewBookTypesConfig (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook._crewBooksConfig (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.formattedShortDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getBonusIconName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getBookSpread (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getBookType (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getBookTypeOrder (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getFreeCount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getNation (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getNationID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.getXP (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.hasNoNation (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.inAccount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.isCommon (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_METHOD → gui.shared.gui_items.factories.CrewBook.isPersonal (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.factories.CrewBook.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.factories.CrewBook.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.factories.CrewBook.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.factories.CrewBook.isForPurchase (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.factories.CrewBook.isForSale (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.factories.CrewBook.level (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.factories.CrewBook.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook — DECLARES_PROPERTY → gui.shared.gui_items.factories.CrewBook.userName (Runtime property descriptor)
- gui.shared.gui_items.factories.CrewBook — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin._crewSkinsConfig (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin._skinData (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getFirstName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getFreeCount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getHistorical (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getIconID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getIconName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getLastName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getLocalizedFullName (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getNation (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getNewCount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getRarity (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getSex (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getSoundSetID (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getTankmenIDs (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.getTotalCount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.inAccount (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — DECLARES_METHOD → gui.shared.gui_items.factories.CrewSkin.isNew (Runtime class dictionary)
- gui.shared.gui_items.factories.CrewSkin — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories.CustomizationType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization._getQuestsForToken (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization._matchVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.availableForPurchaseProgressive (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.boundInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.customizationDisplayType (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.fullCount (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.fullInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getBoundVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getCurrentProgressOnCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getCurrentProgressionDataForVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getLatestOpenedProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getMaxProgressOnCurrentLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getMaxProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getQuestsProgressionInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getSpecialArgs (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getTextureByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getUnlockingQuests (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.getUsedProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.iconResourceByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.installedCount (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isAllSeason (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isDesert (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isDim (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isEvent (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isHiddenInUI (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isNew (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isQuestInProgress (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isRare (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isSummer (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isUnlockedByToken (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isUnlockingExpired (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.isWinter (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_METHOD → gui.shared.gui_items.factories.Customization.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.bonus (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.buyCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.groupID (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.groupUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.hasBattleEffect (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.id (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.inventoryCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.isLimited (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.isProgressionAutoBound (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.isProgressionRewindEnabled (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.isProgressive (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.isQuestsProgression (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.isStyleOnly (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.isVehicleBound (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.itemFullTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.mayApply (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.priceGroup (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.priceGroupTags (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.progressionConditions (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.rarity (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.requiredToken (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.season (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.seasons (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.showDisabled (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.specialEventIcon (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.specialEventName (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.specialEventTag (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.tags (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.texture (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — DECLARES_PROPERTY → gui.shared.gui_items.factories.Customization.userTypeID (Runtime property descriptor)
- gui.shared.gui_items.factories.Customization — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories.DecalType — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.factories.Decal — DECLARES_PROPERTY → gui.shared.gui_items.factories.Decal.canBeMirrored (Runtime property descriptor)
- gui.shared.gui_items.factories.Decal — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.Emblem — INHERITS → gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.factories.EngineMechanicItem — INHERITS → gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem (Runtime class __bases__)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getAffectedSkillName (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getBuiltinPerkBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getBuiltinPerkBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getCrewBoosterAction (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getCrewBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getOptDeviceBoosterDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.getOptDeviceBoosterGainValue (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.isAffectedSkillLearnt (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.isAffectsOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.isBuiltinPerkBooster (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.isCrewBooster (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.isHideIfNotInShop (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.isOptionalDeviceCompatible (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_METHOD → gui.shared.gui_items.factories.Equipment.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Equipment.defaultLayoutValue (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Equipment.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Equipment.isBuiltIn (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Equipment.isRemovingStun (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment — DECLARES_PROPERTY → gui.shared.gui_items.factories.Equipment.isTrigger (Runtime property descriptor)
- gui.shared.gui_items.factories.Equipment — INHERITS → gui.shared.gui_items.artefacts.VehicleArtefact (Runtime class __bases__)
- gui.shared.gui_items.factories.GUI_ITEM_TYPE — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createCrewBook (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createCrewSkin (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — DECLARES_METHOD → gui.shared.gui_items.factories.GuiItemFactory.getCustomizationCls (Runtime class dictionary)
- gui.shared.gui_items.factories.GuiItemFactory — INHERITS → skeletons.gui.shared.gui_items.IGuiItemsFactory (Runtime class __bases__)
- gui.shared.gui_items.factories.GunMechanicItem — INHERITS → gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem (Runtime class __bases__)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — DECLARES_METHOD → gui.shared.gui_items.factories.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.gui_items.factories.IGuiItemsFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.factories.Inscription — DECLARES_METHOD → gui.shared.gui_items.factories.Inscription.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.Inscription — INHERITS → gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.factories.Insignia — DECLARES_PROPERTY → gui.shared.gui_items.factories.Insignia.alphabet (Runtime property descriptor)
- gui.shared.gui_items.factories.Insignia — DECLARES_PROPERTY → gui.shared.gui_items.factories.Insignia.atlas (Runtime property descriptor)
- gui.shared.gui_items.factories.Insignia — DECLARES_PROPERTY → gui.shared.gui_items.factories.Insignia.canBeMirrored (Runtime property descriptor)
- gui.shared.gui_items.factories.Insignia — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox._LootBox__readFrequencyLimit (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox._LootBox__readProbabilityBonusLimit (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox._LootBox__readRerolls (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox._LootBox__updateByConfig (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getBonusInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getBonuses (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getCategory (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getGuaranteedFrequency (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getGuaranteedFrequencyName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getHistoryName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getID (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getInventoryCount (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getProbabilityBonusLimit (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getProbabilityBonusLimitName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getRerollCurrency (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getRerollMaxAttempts (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getRerollPrices (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getStatsName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getType (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getUseStats (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.getUserName (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.isEnabled (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.isFree (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.isRerollable (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.update (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — DECLARES_METHOD → gui.shared.gui_items.factories.LootBox.updateCount (Runtime class dictionary)
- gui.shared.gui_items.factories.LootBox — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.factories.Modification — DECLARES_METHOD → gui.shared.gui_items.factories.Modification.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.Modification — DECLARES_METHOD → gui.shared.gui_items.factories.Modification.modValue (Runtime class dictionary)
- gui.shared.gui_items.factories.Modification — DECLARES_PROPERTY → gui.shared.gui_items.factories.Modification.effects (Runtime property descriptor)
- gui.shared.gui_items.factories.Modification — DECLARES_PROPERTY → gui.shared.gui_items.factories.Modification.useNewWear (Runtime property descriptor)
- gui.shared.gui_items.factories.Modification — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.ModuleMechanicItem — DECLARES_METHOD → gui.shared.gui_items.factories.ModuleMechanicItem.getExtraStatuses (Runtime class dictionary)
- gui.shared.gui_items.factories.ModuleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.ModuleMechanicItem.guiName (Runtime property descriptor)
- gui.shared.gui_items.factories.ModuleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.ModuleMechanicItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.ModuleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.ModuleMechanicItem.mechanic (Runtime property descriptor)
- gui.shared.gui_items.factories.ModuleMechanicItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getBigOverlayType (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getBonusOverlay (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getDeconstructPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getHighlightType (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getOverlayIconName (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getOverlayType (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getRemovalPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.getUpgradePrice (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.hasSimilarDevicesInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.isSimilarDevice (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.mayPurchaseUpgrade (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.mayPurchaseUpgradeWithExchange (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_METHOD → gui.shared.gui_items.factories.OptionalDevice.mayRemove (Runtime class dictionary)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.factories.OptionalDevice.canUseDemountKit (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.factories.OptionalDevice.isDeluxe (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.factories.OptionalDevice.isModernized (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.factories.OptionalDevice.isRegular (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.factories.OptionalDevice.isTrophy (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.factories.OptionalDevice.isUpgradable (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.factories.OptionalDevice.isUpgraded (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.factories.OptionalDevice.level (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice — DECLARES_PROPERTY → gui.shared.gui_items.factories.OptionalDevice.shortDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.OptionalDevice — INHERITS → gui.shared.gui_items.artefacts.RemovableDevice (Runtime class __bases__)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit._Outfit__getTypeRegions (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit._construct (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit._validateVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.adjust (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.clear (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.containers (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.copy (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.customizationDisplayType (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.diff (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.discard (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.getContainer (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.has (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.invalidate (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.invalidateItemsCounter (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.isEmpty (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.isEqual (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.items (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.itemsFull (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.pack (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.patch (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.removePreview (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.removeStyle (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.setContainer (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.setProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.setSerialNumber (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.slots (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_METHOD → gui.shared.gui_items.factories.Outfit.slotsData (Runtime class dictionary)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.chassis (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.gun (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.hull (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.id (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.itemsCounter (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.misc (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.modelsSet (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.originalCustomizationDisplayType (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.progressionLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.serialNumber (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.style (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.turret (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — DECLARES_PROPERTY → gui.shared.gui_items.factories.Outfit.vehicleCD (Runtime property descriptor)
- gui.shared.gui_items.factories.Outfit — INHERITS → gui.shared.gui_items.gui_item.HasStrCD (Runtime class __bases__)
- gui.shared.gui_items.factories.Paint — DECLARES_PROPERTY → gui.shared.gui_items.factories.Paint.color (Runtime property descriptor)
- gui.shared.gui_items.factories.Paint — DECLARES_PROPERTY → gui.shared.gui_items.factories.Paint.gloss (Runtime property descriptor)
- gui.shared.gui_items.factories.Paint — DECLARES_PROPERTY → gui.shared.gui_items.factories.Paint.metallic (Runtime property descriptor)
- gui.shared.gui_items.factories.Paint — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.PersonalNumber — DECLARES_METHOD → gui.shared.gui_items.factories.PersonalNumber.getIconApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.PersonalNumber — DECLARES_METHOD → gui.shared.gui_items.factories.PersonalNumber.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.PersonalNumber — DECLARES_METHOD → gui.shared.gui_items.factories.PersonalNumber.numberIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.PersonalNumber — DECLARES_METHOD → gui.shared.gui_items.factories.PersonalNumber.numberIconUrl (Runtime class dictionary)
- gui.shared.gui_items.factories.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.factories.PersonalNumber.digitsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.factories.PersonalNumber.fontInfo (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.factories.PersonalNumber.isMirrored (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.factories.PersonalNumber.itemFullTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber — DECLARES_PROPERTY → gui.shared.gui_items.factories.PersonalNumber.previewTexture (Runtime property descriptor)
- gui.shared.gui_items.factories.PersonalNumber — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem._PostProgressionItem__buildPostProgressionStep (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.clone (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.getActiveModifications (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.getCompletion (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.getFirstPurchasableStep (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.getInstalledMultiIds (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.getRawTree (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.getState (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.getStep (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.getVehType (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isActive (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isAvailable (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isDefined (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isDisabled (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isExists (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isFeatureEnabled (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isPrebattleSwitchDisabled (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isRoleSlotActive (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isRoleSlotExists (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isSetupSwitchActive (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.isVehSkillTree (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.iterOrderedSteps (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.iterUnorderedSteps (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_METHOD → gui.shared.gui_items.factories.PostProgressionItem.setState (Runtime class dictionary)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.PostProgressionItem.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.factories.PostProgressionItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.PostProgressionItem.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.PostProgressionItem — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.factories.ProjectionDecal._ProjectionDecal__getPreviewIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.factories.ProjectionDecal._ProjectionDecal__getPreviewParams (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.factories.ProjectionDecal._matchVehicleTags (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.factories.ProjectionDecal.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.factories.ProjectionDecal.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.factories.ProjectionDecal.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.factories.ProjectionDecal.previewIconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.factories.ProjectionDecal.previewIconResByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_METHOD → gui.shared.gui_items.factories.ProjectionDecal.previewIconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.canBeMirroredHorizontally (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.canBeMirroredOnlyVertically (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.canBeMirroredVertically (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.direction (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.formfactor (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.iconUrl (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.previewIcon (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.previewIconRes (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — DECLARES_PROPERTY → gui.shared.gui_items.factories.ProjectionDecal.scaleFactorId (Runtime property descriptor)
- gui.shared.gui_items.factories.ProjectionDecal — INHERITS → gui.shared.gui_items.customization.c11n_items.Decal (Runtime class __bases__)
- gui.shared.gui_items.factories.Sequence — DECLARES_PROPERTY → gui.shared.gui_items.factories.Sequence.sequenceName (Runtime property descriptor)
- gui.shared.gui_items.factories.Sequence — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.ShellMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.ShellMechanicItem.hasVideo (Runtime property descriptor)
- gui.shared.gui_items.factories.ShellMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.ShellMechanicItem.mechanicSubtype (Runtime property descriptor)
- gui.shared.gui_items.factories.ShellMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.ShellMechanicItem.priority (Runtime property descriptor)
- gui.shared.gui_items.factories.ShellMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.ShellMechanicItem.rank (Runtime property descriptor)
- gui.shared.gui_items.factories.ShellMechanicItem — INHERITS → gui.shared.gui_items.vehicle_mechanics.module_mechanic_item.ModuleMechanicItem (Runtime class __bases__)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell._getAltPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell._getFormatLongUserName (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell._sortByType (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell.getAdvancedTooltipKey (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell.getBonusIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell.getShellMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell.isInOtherLayout (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell.isInSetup (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_METHOD → gui.shared.gui_items.factories.Shell.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.count (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.defaultLayoutValue (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.isModernMechanics (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.isNonPiercingDamageMechanics (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.level (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.longUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.longUserNameAbbr (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.mechanics (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — DECLARES_PROPERTY → gui.shared.gui_items.factories.Shell.type (Runtime property descriptor)
- gui.shared.gui_items.factories.Shell — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories.StatTracker — DECLARES_METHOD → gui.shared.gui_items.factories.StatTracker.getStatValue (Runtime class dictionary)
- gui.shared.gui_items.factories.StatTracker — DECLARES_METHOD → gui.shared.gui_items.factories.StatTracker.hasSlot (Runtime class dictionary)
- gui.shared.gui_items.factories.StatTracker — DECLARES_PROPERTY → gui.shared.gui_items.factories.StatTracker.trackedStatistic (Runtime property descriptor)
- gui.shared.gui_items.factories.StatTracker — INHERITS → gui.shared.gui_items.customization.c11n_items.Attachment (Runtime class __bases__)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style._Style__createOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.canBeEditedForVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.getAdditionalOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.getAlteredOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.getAlternateItem (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.getDependenciesIntCDs (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.getDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.getOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.getRentInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.getUpgradePrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.iconByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.iconUrlByProgressionLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.isEditedForVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.isInstallableOnVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.isItemInstallable (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.isProgressionPurchasable (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.isProgressionRequiredCanBeEdited (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_METHOD → gui.shared.gui_items.factories.Style.isWide (Runtime class dictionary)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.alternateItems (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.changeableSlotTypes (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.is3D (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.isEditable (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.isLockedOnVehicle (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.isProgression (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.isProgressionRequired (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.isProgressive (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.isRentable (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.isRented (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.isWithSerialNumber (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.maxProgressionLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.modelsSet (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.rentCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.serialNumber (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — DECLARES_PROPERTY → gui.shared.gui_items.factories.Style.userTypeID (Runtime property descriptor)
- gui.shared.gui_items.factories.Style — INHERITS → gui.shared.gui_items.customization.c11n_items.Customization (Runtime class __bases__)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__formatValueForUI (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__getBattlesLeftOnPremiumVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__getCurrentSkillIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__getNextSkillBattlesLeft (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__isNewSkillReady (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__packStat (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier._TankmanDossier__packWotPlus (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier._getStudyingBlock (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier.getAvgXP (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier.getBattlesCount (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier.getStats (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — DECLARES_METHOD → gui.shared.gui_items.factories.TankmanDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.factories.TankmanDossier — INHERITS → gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.factories.TankmanDossier — INHERITS → gui.shared.gui_items.dossier.stats.TankmanDossierStats (Runtime class __bases__)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman._Tankman__packSkill (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman._buildSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman._buildSkillsMap (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman._equippedSkinID (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.allSkillsLearned (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.availableSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.bonusRoles (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.brotherhoodIsActive (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.buildBonusSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.canHaveBoosterBonus (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.canLearnSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.getDescription (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.getExtensionLessIconWithSkin (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.getFullUserNameWithSkin (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.getKpi (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.getNextLevelXpCost (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.getNextSkillXpCost (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.getPossibleSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.getPossibleSkillsByRole (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.getVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.hasNewSkill (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.hasSkillToLearn (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.isLockedByVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.isRestorable (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.isSearchableByName (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.isSearchableBySkinName (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.rebuildSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.roles (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.rolesInNativeVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.setBrotherhoodActivity (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.setCombinedRoles (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.skillAlreadyLearned (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.skillIsInProgress (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_METHOD → gui.shared.gui_items.factories.Tankman.updateBonusesFromVehicle (Runtime class dictionary)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.bigIconDynAccessorWithSkin (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.bonusSkills (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.bonusSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.bonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.bonusSkillsLevels (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.bonusSlotsLevels (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.canUseSkillsInCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.combinedRoles (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.crewLevelIncrease (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.currentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.descriptor (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.dismissedAt (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.earnedSkills (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.earnedSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.efficiencyRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.extensionLessIcon (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.extensionLessIconRank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.firstUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.freeSkills (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.freeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.freeSkillsNames (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.fullUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.hasLowEfficiencyOnCurrentVehicle (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.iconRank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.invID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isDismissed (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isFemale (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isInNativeTank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isInPremiumTank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isInSkin (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isInTank (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isMaxCurrentVehicleSkillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isMaxRoleEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isMaxRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isMaxSkillEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.isUntrained (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.itemTypeID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.itemTypeName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.lastUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.loreDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.maxSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.nationID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.nativeTankRealRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.newBonusSkillsCountByRole (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.newFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.newSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.rankUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.realRoleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.role (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.roleLevel (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.roleUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.selectedFreeSkillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skillRoles (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skills (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skillsCount (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skillsEfficiency (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skillsEfficiencyXP (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skillsInProgress (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skillsLevels (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skillsMap (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skin (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.skinID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.vehicleBonuses (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.vehicleDescr (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.vehicleInvID (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.vehicleNativeDescr (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.vehicleNativeType (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — DECLARES_PROPERTY → gui.shared.gui_items.factories.Tankman.vehicleSlotIdx (Runtime property descriptor)
- gui.shared.gui_items.factories.Tankman — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleChassis._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleChassis.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleChassis.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleChassis.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleChassis.hasAutoSiege (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleChassis.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleChassis.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleChassis.isWheeledChassis (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleChassis.isWheeledOnSpotRotationChassis (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleChassis — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleChassis.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleChassis — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleDossier — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleDossier._getDossierItem (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleDossier — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleDossier.getCompactDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleDossier — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleDossier.pack (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleDossier — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleDossier.unpack (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleDossier — INHERITS → gui.shared.gui_items.dossier._Dossier (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleDossier — INHERITS → gui.shared.gui_items.dossier.stats.VehicleDossierStats (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleEngine — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleEngine.getConflictedEquipments (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleEngine — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleEngine.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleEngine — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleEngine.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleEngine — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleEngine.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleEngine — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleEngine.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleEngine — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleFuelTank — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleFuelTank.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleFuelTank — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleFuelTank.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleFuelTank — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun._getDefaultAmmo (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun._getMaxAmmo (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun._getShortInfoKey (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.getReloadingType (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.hasMechanic (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isAutoReloadable (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isAutoReloadableWithBoost (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isAutoShoot (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isClipGun (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isDamageMutable (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isDualGun (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isLowChargeShotGun (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isNonPiercingDamage (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.isTwinGun (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleGun.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleGun.defaultAmmo (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleGun.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleGun.maxAmmo (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleGun — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleGun.userType (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleGun — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleMechanicItem — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleMechanicItem._VehicleMechanicItem__getMechanicProperties (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleMechanicItem.guiName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleMechanicItem.hasVideo (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleMechanicItem.isHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleMechanicItem.mechanic (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleMechanicItem.priority (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleMechanicItem.rank (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleMechanicItem.staticParams (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleMechanicItem — INHERITS → gui.shared.gui_items.gui_item.GUIItem (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleRadio — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleRadio.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleRadio — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleRadio.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleRadio — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleRadio.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleRadio — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.VehicleTurret — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleTurret.getInstalledVehicles (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleTurret — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleTurret.isInstalled (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleTurret — DECLARES_METHOD → gui.shared.gui_items.factories.VehicleTurret.mayInstall (Runtime class dictionary)
- gui.shared.gui_items.factories.VehicleTurret — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleTurret.iconName (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleTurret — DECLARES_PROPERTY → gui.shared.gui_items.factories.VehicleTurret.isGunCarriage (Runtime property descriptor)
- gui.shared.gui_items.factories.VehicleTurret — INHERITS → gui.shared.gui_items.vehicle_modules.VehicleModule (Runtime class __bases__)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._buildCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._compare (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._getDescriptor (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._getShortInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle._sortByType (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.clearCustomState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.copyCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getAnchors (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getCustomState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getMechanics (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getRentPackage (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getShopIcon (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.hasLockMode (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.hasOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.hasStyle (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.initCrew (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.installPostProgression (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isGroupReady (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.mayPurchase (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.mayRent (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.mayRestore (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.setCustomState (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_METHOD → gui.shared.gui_items.factories.Vehicle.setOutfits (Runtime class dictionary)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.battleAbilities (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.battleBoosters (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.bonuses (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.buyPrices (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.canSell (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.canTradeIn (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.canTradeOff (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.chassis (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.clanLock (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.compactDescr (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.consumables (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.crew (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.crewIndices (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.discountPercentage (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.engine (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.fuelTank (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.fullDescription (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.groupIDs (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.gun (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.hasConsumables (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.hasCrew (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.hasShells (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.hasTurrets (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.health (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.icon (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.iconContour (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.iconSmall (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.iconUnique (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.invID (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAlive (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isBroken (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isCollectible (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isCrewFull (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isDisabled (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isElite (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isEvent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isExternalRent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isFavorite (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isFullyElite (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isInBattle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isInUnit (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isModeHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isObserver (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isPremium (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isPurchased (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isRentable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isRented (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isScout (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isSecret (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isSelected (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isSpecial (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isTelecom (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isUnique (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isWotPlus (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.isXPToTman (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.lastCrew (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.level (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.lock (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.longUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.minRentDuration (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.minRentPrice (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.miscAttrs (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.modelState (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.modules (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.name (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.optDevices (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.outfits (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.postProgression (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.radio (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rentCompensation (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rentPackages (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.repairCost (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.restorePrice (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.role (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.roleActions (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.roleLabel (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.searchableUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.settings (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.setupLayouts (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.shells (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.shortUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.tags (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.turret (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.type (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.typeDescr (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.typeUserName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.unlockedBy (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.userName (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — DECLARES_PROPERTY → gui.shared.gui_items.factories.Vehicle.xp (Runtime property descriptor)
- gui.shared.gui_items.factories.Vehicle — INHERITS → gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.shared.gui_items.factories — EXPOSES_RUNTIME_INSTANCE → BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.gui_items.factories — EXPOSES_RUNTIME_INSTANCE → items.EQUIPMENT_TYPES (Instance found in module global namespace)
- gui.shared.gui_items.factories — IMPORTS → gui.shared.gui_items.badge (Runtime module namespace reference)
- gui.shared.gui_items.factories — IMPORTS → items.vehicles (Runtime module namespace reference)
- gui.shared.gui_items.factories — IMPORTS → logging (Runtime module namespace reference)
- gui.shared.gui_items.factories — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-17T12:45:25Z | runtime_introspection | Read-only REPL inventory: 1034 symbols and 1037 relationships.
