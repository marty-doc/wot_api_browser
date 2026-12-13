# gui.Scaleform.daapi.view.meta.ProfileSummaryMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ProfileSummaryMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:57Z
- Symbols: 7
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ProfileAchievementSection", 
    "ProfileSummaryMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection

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

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection._disposeRequester

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection._onRareImageReceived

- Kind: method
- Signature: (self, imgType, rareID, imageData)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setUserDataS", 
    "getGlobalRating"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta.as_setUserDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta.getGlobalRating

- Kind: method
- Signature: (self, userName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection._disposeRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection._onRareImageReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileAchievementSection — INHERITS → gui.Scaleform.daapi.view.meta.ProfileAchievementSectionMeta.ProfileAchievementSectionMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta.as_setUserDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta.getGlobalRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileAchievementSection.ProfileAchievementSection (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:57Z | runtime_introspection | Read-only REPL inventory: 7 symbols and 6 relationships.
