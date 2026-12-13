# gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta runtime API

- Module: gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:28:57Z
- Symbols: 15
- Resources: 0

## Runtime symbols

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "ProfileSummary", 
    "ProfileSummaryWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ProfileSummary__dossierResyncHandler", 
    "_ProfileSummary__updateUserInfo", 
    "_addDogTagInfo", 
    "_dispose", 
    "_getInitData", 
    "_populate", 
    "_sendAccountData", 
    "_triggerDogTagFlameSound", 
    "_webCtrl", 
    "itemsCache", 
    "setActive"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._ProfileSummary__dossierResyncHandler

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._ProfileSummary__updateUserInfo

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._addDogTagInfo

- Kind: method
- Signature: (self, info, dogTag, playerName, clanProfile)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._dispose

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._getInitData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._populate

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._sendAccountData

- Kind: method
- Signature: (self, targetData, accountDossier)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._triggerDogTagFlameSound

- Kind: method
- Signature: (self, active)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary.setActive

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 5, 
  "attribute_names": [
    "as_setClanDataS", 
    "as_setClanEmblemS", 
    "openClanStatistic"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.ProfileSummary.ProfileSummary"
  ]
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.as_setClanDataS

- Kind: method
- Signature: (self, data)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.as_setClanEmblemS

- Kind: method
- Signature: (self, source)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta"
}

### gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.openClanStatistic

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta"
}

## Resource inventory

No resource paths recorded yet.

## Findings

No separate findings recorded yet.

## Relationships

- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.as_setClanDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.as_setClanEmblemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta.openClanStatistic (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummaryWindowMeta — INHERITS → gui.Scaleform.daapi.view.lobby.profile.ProfileSummary.ProfileSummary (Runtime class __bases__)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._ProfileSummary__dossierResyncHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._ProfileSummary__updateUserInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._addDogTagInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._getInitData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._sendAccountData (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary._triggerDogTagFlameSound (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — DECLARES_METHOD → gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary.setActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.meta.ProfileSummaryWindowMeta.ProfileSummary — INHERITS → gui.Scaleform.daapi.view.meta.ProfileSummaryMeta.ProfileSummaryMeta (Runtime class __bases__)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:28:57Z | runtime_introspection | Read-only REPL inventory: 15 symbols and 14 relationships.
