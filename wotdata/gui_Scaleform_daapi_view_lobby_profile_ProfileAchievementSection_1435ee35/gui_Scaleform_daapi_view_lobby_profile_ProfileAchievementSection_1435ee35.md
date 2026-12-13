# gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection runtime API

- Module: gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:27:32Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "IRaresCache", 
    "ProfileAchievementSection", 
    "ProfileAchievementSectionMeta", 
    "absolute_import", 
    "dependency"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "getAchievementImageUrl", 
    "getConditions", 
    "getDescription", 
    "getHeroInfo", 
    "getImageData", 
    "getTitle", 
    "isLocallyLoaded", 
    "onImageReceived", 
    "onTextReceived", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getAchievementImageUrl

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getConditions

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getDescription

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getHeroInfo

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getImageData

- Kind: method
- Signature: (self, imgType, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getTitle

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.isLocallyLoaded

- Kind: method
- Signature: (self, achieveID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.request

- Kind: method
- Signature: (self, listOfIds)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "_disposeRequester", 
    "_onRareImageReceived", 
    "rareAchievesCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection._disposeRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection._onRareImageReceived

- Kind: method
- Signature: (self, imgType, rareID, imageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setRareAchievementDataS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection"
  ]
}

### gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta.as_setRareAchievementDataS

- Kind: method
- Signature: (self, rareID, rareIconId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getAchievementImageUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getConditions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getHeroInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getImageData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.isLocallyLoaded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache.request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.IRaresCache — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta.as_setRareAchievementDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSectionMeta — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileSection.ProfileSection (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection._disposeRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection — DECLARES_METHOD → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection._onRareImageReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection — INHERITS → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:27:32Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 15 relationships.
