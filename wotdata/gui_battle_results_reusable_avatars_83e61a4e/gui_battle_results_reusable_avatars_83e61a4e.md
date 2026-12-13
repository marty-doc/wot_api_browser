# gui.battle_results.reusable.avatars runtime API

- Module: gui.battle_results.reusable.avatars
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:19:40Z
- Symbols: 33
- Resources: 0

## Runtime symbols

### gui.battle_results.reusable.avatars

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "AvatarInfo", 
    "AvatarsInfo", 
    "ReusableInfoFactory", 
    "buildBadge", 
    "getSelectedByLayout", 
    "shared", 
    "typing"
  ]
}

### gui.battle_results.reusable.avatars.AvatarInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 27, 
  "attribute_names": [
    "_AvatarInfo__accRank", 
    "_AvatarInfo__avatarDamageDealt", 
    "_AvatarInfo__avatarDamaged", 
    "_AvatarInfo__avatarKills", 
    "_AvatarInfo__badge", 
    "_AvatarInfo__badgesInfo", 
    "_AvatarInfo__extInfo", 
    "_AvatarInfo__fairplayViolations", 
    "_AvatarInfo__prevAccRank", 
    "_AvatarInfo__suffixBadge", 
    "_AvatarInfo__totalDamaged", 
    "accRank", 
    "avatarDamageDealt", 
    "avatarDamaged", 
    "avatarKills", 
    "badge", 
    "extensionInfo", 
    "getFullBadgeInfo", 
    "hasPenalties", 
    "prevAccRank", 
    "suffixBadge", 
    "totalDamaged"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.ItemInfo"
  ]
}

### gui.battle_results.reusable.avatars.AvatarInfo.accRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.avatarDamageDealt

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.avatarDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.avatarKills

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.badge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.extensionInfo

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.getFullBadgeInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.hasPenalties

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.prevAccRank

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.suffixBadge

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarInfo.totalDamaged

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.reusable.avatars.AvatarInfo"
}

### gui.battle_results.reusable.avatars.AvatarsInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_AvatarsInfo__avatars", 
    "_AvatarsInfo__bonusType", 
    "getAvatarInfo"
  ], 
  "bases": [
    "gui.battle_results.reusable.shared.UnpackedInfo"
  ]
}

### gui.battle_results.reusable.avatars.AvatarsInfo.getAvatarInfo

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.AvatarsInfo"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 22, 
  "attribute_names": [
    "Keys", 
    "_ReusableInfoFactory__default", 
    "_ReusableInfoFactory__getForBonusType", 
    "_ReusableInfoFactory__infoForBonusType", 
    "addForBonusType", 
    "avatarInfoForBonusType", 
    "avatarsInfoForBonusType", 
    "commonInfoForBonusType", 
    "fairplayViolationForBonusType", 
    "personalInfoForBonusType", 
    "playerInfoForBonusType", 
    "playersInfoForBonusType", 
    "setDefaults", 
    "squadBonusInfoForBonusType", 
    "teamBasesInfoForBonusType", 
    "vehicleDetailedInfoForBonusType", 
    "vehicleSummarizeInfoForBonusType", 
    "vehiclesInfoForBonusType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory._ReusableInfoFactory__getForBonusType

- Kind: method
- Signature: (cls, bonusType, key)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.addForBonusType

- Kind: method
- Signature: (cls, bonusType, key, infoCls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.avatarInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.avatarsInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.commonInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.fairplayViolationForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.personalInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.playerInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.playersInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.setDefaults

- Kind: method
- Signature: (cls, defaults)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.squadBonusInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.teamBasesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.vehicleDetailedInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.vehicleSummarizeInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.ReusableInfoFactory.vehiclesInfoForBonusType

- Kind: method
- Signature: (cls, bonusType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.battle_results.reusable.avatars.ReusableInfoFactory"
}

### gui.battle_results.reusable.avatars.buildBadge

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.battle_results.reusable.avatars.getSelectedByLayout

- Kind: function
- Signature: (badgesIDs)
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

- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_METHOD → gui.battle_results.reusable.avatars.AvatarInfo.getFullBadgeInfo (Runtime class dictionary)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_METHOD → gui.battle_results.reusable.avatars.AvatarInfo.hasPenalties (Runtime class dictionary)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.avatars.AvatarInfo.accRank (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.avatars.AvatarInfo.avatarDamageDealt (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.avatars.AvatarInfo.avatarDamaged (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.avatars.AvatarInfo.avatarKills (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.avatars.AvatarInfo.badge (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.avatars.AvatarInfo.extensionInfo (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.avatars.AvatarInfo.prevAccRank (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.avatars.AvatarInfo.suffixBadge (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo — DECLARES_PROPERTY → gui.battle_results.reusable.avatars.AvatarInfo.totalDamaged (Runtime property descriptor)
- gui.battle_results.reusable.avatars.AvatarInfo — INHERITS → gui.battle_results.reusable.shared.ItemInfo (Runtime class __bases__)
- gui.battle_results.reusable.avatars.AvatarsInfo — DECLARES_METHOD → gui.battle_results.reusable.avatars.AvatarsInfo.getAvatarInfo (Runtime class dictionary)
- gui.battle_results.reusable.avatars.AvatarsInfo — INHERITS → gui.battle_results.reusable.shared.UnpackedInfo (Runtime class __bases__)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory._ReusableInfoFactory__getForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.addForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.avatarInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.avatarsInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.commonInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.fairplayViolationForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.personalInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.playerInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.playersInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.setDefaults (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.squadBonusInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.teamBasesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.vehicleDetailedInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.vehicleSummarizeInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — DECLARES_METHOD → gui.battle_results.reusable.avatars.ReusableInfoFactory.vehiclesInfoForBonusType (Runtime class dictionary)
- gui.battle_results.reusable.avatars.ReusableInfoFactory — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.battle_results.reusable.avatars — IMPORTS → gui.battle_results.reusable.shared (Runtime module namespace reference)
- gui.battle_results.reusable.avatars — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-12T22:44:18Z | runtime_introspection | Read-only REPL inventory: 33 symbols and 32 relationships.
