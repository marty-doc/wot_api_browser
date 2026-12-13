# tutorial.control.context runtime API

- Module: tutorial.control.context
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:36:58Z
- Symbols: 82
- Resources: 0

## Runtime symbols

### tutorial.control.context

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "BonusesRequester", 
    "Event", 
    "GLOBAL_FLAG", 
    "GlobalStorage", 
    "ILobbyContext", 
    "LOG_ERROR", 
    "LOG_MEMORY", 
    "NoSound", 
    "SOUND_EVENT", 
    "SimpleSoundPlayer", 
    "SoundGroups", 
    "SoundPlayer", 
    "StartReqs", 
    "TutorialProxyHolder", 
    "absolute_import", 
    "dependency", 
    "viewitems"
  ]
}

### tutorial.control.context.BonusesRequester

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "getChapter", 
    "getCompleted", 
    "isStillRunning", 
    "request", 
    "setCompleted"
  ], 
  "bases": [
    "tutorial.control.TutorialProxyHolder"
  ]
}

### tutorial.control.context.BonusesRequester.getChapter

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.BonusesRequester"
}

### tutorial.control.context.BonusesRequester.getCompleted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.BonusesRequester"
}

### tutorial.control.context.BonusesRequester.isStillRunning

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.BonusesRequester"
}

### tutorial.control.context.BonusesRequester.request

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.BonusesRequester"
}

### tutorial.control.context.BonusesRequester.setCompleted

- Kind: method
- Signature: (self, completed)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.BonusesRequester"
}

### tutorial.control.context.GLOBAL_FLAG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "ALL", 
    "BADGE_PAGE_HAS_NEW_SUFFIX_BADGE", 
    "COLLECTIBLE_VEHICLE_PREVIEW_ENABLED", 
    "DOGTAGS_ENABLED", 
    "HANGAR_VEH_POST_PROGRESSION_PURCHASABLE", 
    "HAVE_NEW_ANIMATED_DOGTAG", 
    "HAVE_NEW_BADGE", 
    "HAVE_NEW_SUFFIX_BADGE", 
    "LOBBY_MENU_ITEM_MANUAL", 
    "MAY_PAWN_PERSONAL_MISSION", 
    "RESEARCH_VEH_POST_PROGRESSION_PURCHASABLE", 
    "UNLOCKED_3D_CUSTOMIZATION", 
    "VEH_POST_PROGRESSION_ENABLED", 
    "VISITED_ACHIEVEMENTS_FROM_NOTIFICATION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.context.GlobalStorage

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_GlobalStorage__default", 
    "_GlobalStorage__storage", 
    "all", 
    "attribute", 
    "clearFlags", 
    "getValue", 
    "onSetValue", 
    "setFlags", 
    "setValue", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.context.GlobalStorage.all

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.GlobalStorage"
}

### tutorial.control.context.GlobalStorage.clearFlags

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.GlobalStorage"
}

### tutorial.control.context.GlobalStorage.getValue

- Kind: method
- Signature: (cls, attribute)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.GlobalStorage"
}

### tutorial.control.context.GlobalStorage.setFlags

- Kind: method
- Signature: (cls, flags)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.GlobalStorage"
}

### tutorial.control.context.GlobalStorage.setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.GlobalStorage"
}

### tutorial.control.context.GlobalStorage.value

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.GlobalStorage"
}

### tutorial.control.context.ILobbyContext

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

### tutorial.control.context.ILobbyContext.addFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.addHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.addPlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.collectUiStats

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.deleteFightButtonConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.deleteHeaderNavigationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.deletePlatoonCreationConfirmator

- Kind: method
- Signature: (self, confirmator)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getArenaUniqueIDByClientID

- Kind: method
- Signature: (self, clientArenaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getBattlesCount

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getClanAbbrev

- Kind: method
- Signature: (self, clanInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getClientIDByArenaUniqueID

- Kind: method
- Signature: (self, arenaUniqueID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getCredentials

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getGuiCtx

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getPeripheryName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getPlayerFullName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getRegionCode

- Kind: method
- Signature: (self, dbID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.getServerSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.isAccountComplete

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.isAnotherPeriphery

- Kind: method
- Signature: (self, peripheryID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.isFightButtonPressPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.isHeaderNavigationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.isPeripheryAvailable

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.isPlatoonCreationPossible

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.needLogUXEvents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.onAccountBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.onAccountShowGUI

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.setAccountComplete

- Kind: method
- Signature: (self, isComplete)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.setCredentials

- Kind: method
- Signature: (self, login, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.setServerSettings

- Kind: method
- Signature: (self, serverSettings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.update

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.updateBattlesCount

- Kind: method
- Signature: (self, battlesCount, epicBattlesCount)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.ILobbyContext.updateGuiCtx

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.ILobbyContext"
}

### tutorial.control.context.LOG_ERROR

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.context.LOG_MEMORY

- Kind: function
- Signature: (msg, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### tutorial.control.context.NoSound

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "play", 
    "stop"
  ], 
  "bases": [
    "tutorial.control.context.SoundPlayer"
  ]
}

### tutorial.control.context.NoSound.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.NoSound"
}

### tutorial.control.context.NoSound.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.NoSound"
}

### tutorial.control.context.SOUND_EVENT

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "ANIMATION_STARTED", 
    "HINT_SHOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.context.SimpleSoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "play", 
    "stop"
  ], 
  "bases": [
    "tutorial.control.context.SoundPlayer"
  ]
}

### tutorial.control.context.SimpleSoundPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SimpleSoundPlayer"
}

### tutorial.control.context.SimpleSoundPlayer.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SimpleSoundPlayer"
}

### tutorial.control.context.SoundPlayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "goToNextChapter", 
    "isEnabled", 
    "isMuted", 
    "isPlaying", 
    "play", 
    "setEnabled", 
    "setMuted", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.context.SoundPlayer.goToNextChapter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SoundPlayer"
}

### tutorial.control.context.SoundPlayer.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SoundPlayer"
}

### tutorial.control.context.SoundPlayer.isMuted

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SoundPlayer"
}

### tutorial.control.context.SoundPlayer.isPlaying

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SoundPlayer"
}

### tutorial.control.context.SoundPlayer.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SoundPlayer"
}

### tutorial.control.context.SoundPlayer.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SoundPlayer"
}

### tutorial.control.context.SoundPlayer.setMuted

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SoundPlayer"
}

### tutorial.control.context.SoundPlayer.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.SoundPlayer"
}

### tutorial.control.context.StartReqs

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "isEnabled", 
    "lobbyContext", 
    "prepare", 
    "process"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.context.StartReqs.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.StartReqs"
}

### tutorial.control.context.StartReqs.prepare

- Kind: method
- Signature: (self, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.StartReqs"
}

### tutorial.control.context.StartReqs.process

- Kind: method
- Signature: (self, descriptor, ctx)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "tutorial.control.context.StartReqs"
}

### tutorial.control.context.TutorialProxyHolder

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_bonuses", 
    "_cache", 
    "_ctrlFactory", 
    "_data", 
    "_descriptor", 
    "_funcChapterCtx", 
    "_funcScene", 
    "_gui", 
    "_sound", 
    "_tutorial"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### tutorial.control.context.TutorialProxyHolder._bonuses

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.TutorialProxyHolder"
}

### tutorial.control.context.TutorialProxyHolder._cache

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.TutorialProxyHolder"
}

### tutorial.control.context.TutorialProxyHolder._ctrlFactory

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.TutorialProxyHolder"
}

### tutorial.control.context.TutorialProxyHolder._data

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.TutorialProxyHolder"
}

### tutorial.control.context.TutorialProxyHolder._descriptor

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.TutorialProxyHolder"
}

### tutorial.control.context.TutorialProxyHolder._funcChapterCtx

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.TutorialProxyHolder"
}

### tutorial.control.context.TutorialProxyHolder._funcScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.TutorialProxyHolder"
}

### tutorial.control.context.TutorialProxyHolder._gui

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.TutorialProxyHolder"
}

### tutorial.control.context.TutorialProxyHolder._sound

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "tutorial.control.context.TutorialProxyHolder"
}

### tutorial.control.context.viewitems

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

- tutorial.control.context.BonusesRequester — DECLARES_METHOD → tutorial.control.context.BonusesRequester.getChapter (Runtime class dictionary)
- tutorial.control.context.BonusesRequester — DECLARES_METHOD → tutorial.control.context.BonusesRequester.getCompleted (Runtime class dictionary)
- tutorial.control.context.BonusesRequester — DECLARES_METHOD → tutorial.control.context.BonusesRequester.isStillRunning (Runtime class dictionary)
- tutorial.control.context.BonusesRequester — DECLARES_METHOD → tutorial.control.context.BonusesRequester.request (Runtime class dictionary)
- tutorial.control.context.BonusesRequester — DECLARES_METHOD → tutorial.control.context.BonusesRequester.setCompleted (Runtime class dictionary)
- tutorial.control.context.BonusesRequester — INHERITS → tutorial.control.TutorialProxyHolder (Runtime class __bases__)
- tutorial.control.context.GLOBAL_FLAG — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.context.GlobalStorage — DECLARES_METHOD → tutorial.control.context.GlobalStorage.all (Runtime class dictionary)
- tutorial.control.context.GlobalStorage — DECLARES_METHOD → tutorial.control.context.GlobalStorage.clearFlags (Runtime class dictionary)
- tutorial.control.context.GlobalStorage — DECLARES_METHOD → tutorial.control.context.GlobalStorage.getValue (Runtime class dictionary)
- tutorial.control.context.GlobalStorage — DECLARES_METHOD → tutorial.control.context.GlobalStorage.setFlags (Runtime class dictionary)
- tutorial.control.context.GlobalStorage — DECLARES_METHOD → tutorial.control.context.GlobalStorage.setValue (Runtime class dictionary)
- tutorial.control.context.GlobalStorage — DECLARES_METHOD → tutorial.control.context.GlobalStorage.value (Runtime class dictionary)
- tutorial.control.context.GlobalStorage — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.clear (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getBattlesCount (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getCredentials (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getGuiCtx (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getPeripheryName (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getRegionCode (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.getServerSettings (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.isAccountComplete (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.setAccountComplete (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.setCredentials (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.setServerSettings (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.update (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_METHOD → tutorial.control.context.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- tutorial.control.context.ILobbyContext — DECLARES_PROPERTY → tutorial.control.context.ILobbyContext.collectUiStats (Runtime property descriptor)
- tutorial.control.context.ILobbyContext — DECLARES_PROPERTY → tutorial.control.context.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- tutorial.control.context.ILobbyContext — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.context.NoSound — DECLARES_METHOD → tutorial.control.context.NoSound.play (Runtime class dictionary)
- tutorial.control.context.NoSound — DECLARES_METHOD → tutorial.control.context.NoSound.stop (Runtime class dictionary)
- tutorial.control.context.NoSound — INHERITS → tutorial.control.context.SoundPlayer (Runtime class __bases__)
- tutorial.control.context.SOUND_EVENT — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.context.SimpleSoundPlayer — DECLARES_METHOD → tutorial.control.context.SimpleSoundPlayer.play (Runtime class dictionary)
- tutorial.control.context.SimpleSoundPlayer — DECLARES_METHOD → tutorial.control.context.SimpleSoundPlayer.stop (Runtime class dictionary)
- tutorial.control.context.SimpleSoundPlayer — INHERITS → tutorial.control.context.SoundPlayer (Runtime class __bases__)
- tutorial.control.context.SoundPlayer — DECLARES_METHOD → tutorial.control.context.SoundPlayer.goToNextChapter (Runtime class dictionary)
- tutorial.control.context.SoundPlayer — DECLARES_METHOD → tutorial.control.context.SoundPlayer.isEnabled (Runtime class dictionary)
- tutorial.control.context.SoundPlayer — DECLARES_METHOD → tutorial.control.context.SoundPlayer.isMuted (Runtime class dictionary)
- tutorial.control.context.SoundPlayer — DECLARES_METHOD → tutorial.control.context.SoundPlayer.isPlaying (Runtime class dictionary)
- tutorial.control.context.SoundPlayer — DECLARES_METHOD → tutorial.control.context.SoundPlayer.play (Runtime class dictionary)
- tutorial.control.context.SoundPlayer — DECLARES_METHOD → tutorial.control.context.SoundPlayer.setEnabled (Runtime class dictionary)
- tutorial.control.context.SoundPlayer — DECLARES_METHOD → tutorial.control.context.SoundPlayer.setMuted (Runtime class dictionary)
- tutorial.control.context.SoundPlayer — DECLARES_METHOD → tutorial.control.context.SoundPlayer.stop (Runtime class dictionary)
- tutorial.control.context.SoundPlayer — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.context.StartReqs — DECLARES_METHOD → tutorial.control.context.StartReqs.isEnabled (Runtime class dictionary)
- tutorial.control.context.StartReqs — DECLARES_METHOD → tutorial.control.context.StartReqs.prepare (Runtime class dictionary)
- tutorial.control.context.StartReqs — DECLARES_METHOD → tutorial.control.context.StartReqs.process (Runtime class dictionary)
- tutorial.control.context.StartReqs — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.context.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.context.TutorialProxyHolder._bonuses (Runtime property descriptor)
- tutorial.control.context.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.context.TutorialProxyHolder._cache (Runtime property descriptor)
- tutorial.control.context.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.context.TutorialProxyHolder._ctrlFactory (Runtime property descriptor)
- tutorial.control.context.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.context.TutorialProxyHolder._data (Runtime property descriptor)
- tutorial.control.context.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.context.TutorialProxyHolder._descriptor (Runtime property descriptor)
- tutorial.control.context.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.context.TutorialProxyHolder._funcChapterCtx (Runtime property descriptor)
- tutorial.control.context.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.context.TutorialProxyHolder._funcScene (Runtime property descriptor)
- tutorial.control.context.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.context.TutorialProxyHolder._gui (Runtime property descriptor)
- tutorial.control.context.TutorialProxyHolder — DECLARES_PROPERTY → tutorial.control.context.TutorialProxyHolder._sound (Runtime property descriptor)
- tutorial.control.context.TutorialProxyHolder — INHERITS → __builtin__.object (Runtime class __bases__)
- tutorial.control.context — IMPORTS → Event (Runtime module namespace reference)
- tutorial.control.context — IMPORTS → SoundGroups (Runtime module namespace reference)
- tutorial.control.context — IMPORTS → helpers.dependency (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:36:58Z | runtime_introspection | Read-only REPL inventory: 82 symbols and 81 relationships.
