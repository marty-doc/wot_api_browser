# gui.IngameSoundNotifications runtime API

- Module: gui.IngameSoundNotifications
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:25:18Z
- Symbols: 121
- Resources: 0

## Runtime symbols

### gui.IngameSoundNotifications

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 34, 
  "attribute_names": [
    "AccountSettings", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "ComplexSoundNotifications", 
    "Event", 
    "IngameSoundNotifications", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "LOG_VO", 
    "LOG_WARNING", 
    "Math", 
    "ResMgr", 
    "SOUND", 
    "SoundGroups", 
    "TimeDeltaMeter", 
    "VSE", 
    "WWISE", 
    "_ENABLE_VO_LOGS", 
    "_SUBTITLES_END_MARKER", 
    "_SUBTITLE_PREFIX", 
    "absolute_import", 
    "importlib", 
    "isPlayerAvatar", 
    "namedtuple", 
    "partial", 
    "randrange", 
    "viewitems"
  ]
}

### gui.IngameSoundNotifications.AccountSettings

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__checkUserKeyBinding

- Kind: method
- Signature: (key=, command=, commandSectionItems=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__getPlayerName

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__getUserSessionSettings

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings._AccountSettings__setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings._getValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings._readSection

- Kind: method
- Signature: (ds, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings._readUserSection

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings._setValue

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.checkAndResetFireKeyIfInUse

- Kind: method
- Signature: (expectedCommand, expectedKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.clearCache

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.clearKeyAndSetNewCommand

- Kind: method
- Signature: (newCommand, commandKey)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.clearVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.clearVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.completeVersionedRules

- Kind: method
- Signature: (cls, ruleIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.convert

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getBattleMattersSetting

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getCompletedVersionedRules

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getCounters

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getFavorites

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getFilter

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getFilterDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getFilterDefaults

- Kind: method
- Signature: (names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getManualData

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getManualUnreadPages

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getNotificationDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getSessionSettings

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getSessionSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getSettings

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getSettingsDefault

- Kind: method
- Signature: (name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getUIFlag

- Kind: method
- Signature: (cls, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.getVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.invalidateNewSettingsCounter

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.isCleanPC

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.isVersionedRuleCompleted

- Kind: method
- Signature: (cls, ruleID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.overrideDefaultSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.rebindKey

- Kind: method
- Signature: (key, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.removeOldCommandAndReuseFireKey

- Kind: method
- Signature: (oldCommand, newCommand)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setBattleHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setBattleMattersSetting

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setCounters

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setFavorites

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setFilter

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setManualData

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setManualUnreadPages

- Kind: method
- Signature: (content)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setNewbieHints

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setNotifications

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setSessionSettings

- Kind: method
- Signature: (name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setSettings

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setUIFlag

- Kind: method
- Signature: (cls, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.setVehicleViewedModules

- Kind: method
- Signature: (cls, vehIntCD, modules)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.AccountSettings.updateNewSettingsCounter

- Kind: method
- Signature: (defaultDict, savedDict)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.AccountSettings"
}

### gui.IngameSoundNotifications.CallbackDelayer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### gui.IngameSoundNotifications.CallbackDelayer._CallbackDelayer__funcWrapper

- Kind: method
- Signature: (self, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

### gui.IngameSoundNotifications.CallbackDelayer.clearCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

### gui.IngameSoundNotifications.CallbackDelayer.delayCallback

- Kind: method
- Signature: (self, seconds, func, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

### gui.IngameSoundNotifications.CallbackDelayer.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

### gui.IngameSoundNotifications.CallbackDelayer.hasDelayedCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

### gui.IngameSoundNotifications.CallbackDelayer.stopCallback

- Kind: method
- Signature: (self, func)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.CallbackDelayer"
}

### gui.IngameSoundNotifications.ComplexSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "RTPC_EXT_SPG_SIGHT", 
    "SPG_DISTANT_THREAT_SOUND", 
    "_ComplexSoundNotifications__endSoundCallback", 
    "destroy", 
    "notifyEnemySPGShotSound"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.IngameSoundNotifications.ComplexSoundNotifications._ComplexSoundNotifications__endSoundCallback

- Kind: method
- Signature: (self, soundID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.ComplexSoundNotifications"
}

### gui.IngameSoundNotifications.ComplexSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.ComplexSoundNotifications"
}

### gui.IngameSoundNotifications.ComplexSoundNotifications.notifyEnemySPGShotSound

- Kind: method
- Signature: (self, distToTarget, shooterPosition)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.ComplexSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 46, 
  "attribute_names": [
    "PlayingEvent", 
    "QueueItem", 
    "_IngameSoundNotifications__CIRCUMSTANCES_PATH", 
    "_IngameSoundNotifications__DEFAULT_LIFETIME", 
    "_IngameSoundNotifications__EVENTS_PATH", 
    "_IngameSoundNotifications__TICK_DELAY", 
    "_IngameSoundNotifications__checkLifetime", 
    "_IngameSoundNotifications__checkPause", 
    "_IngameSoundNotifications__importVSEContextClass", 
    "_IngameSoundNotifications__onTimeWarpStart", 
    "_IngameSoundNotifications__playDelayed", 
    "_IngameSoundNotifications__playFX", 
    "_IngameSoundNotifications__playFirstFromQueue", 
    "_IngameSoundNotifications__readConfigs", 
    "_IngameSoundNotifications__resetDelayedCallbacks", 
    "_IngameSoundNotifications__tick", 
    "_IngameSoundNotifications__tickGroup", 
    "_hideSubtitle", 
    "_showSubtitle", 
    "_soundMarkerHandler", 
    "clear", 
    "clearQueue", 
    "destroy", 
    "enableFX", 
    "enableVoices", 
    "getCircumstanceIndex", 
    "getCircumstanceInfo", 
    "getEventInfo", 
    "getFirstQueueEvent", 
    "getPlayingEventData", 
    "isCategoryEnabled", 
    "isPlaying", 
    "log", 
    "onNotificationBegins", 
    "play", 
    "playNextQueueEvent", 
    "replayLastQueueEvent", 
    "setCircumstanceGroupWeight", 
    "setCircumstanceWeight", 
    "setEventCooldown", 
    "setEventPriority", 
    "setRemapping", 
    "start"
  ], 
  "bases": [
    "helpers.CallbackDelayer.CallbackDelayer", 
    "helpers.CallbackDelayer.TimeDeltaMeter"
  ]
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkLifetime

- Kind: method
- Signature: (self, queueItem)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkPause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__importVSEContextClass

- Kind: method
- Signature: (contextPath)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__onTimeWarpStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playDelayed

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFX

- Kind: method
- Signature: (self, eventName, vehicleID, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFirstFromQueue

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__readConfigs

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__resetDelayedCallbacks

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tickGroup

- Kind: method
- Signature: (group, delta)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._hideSubtitle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._showSubtitle

- Kind: method
- Signature: (self, subtitle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications._soundMarkerHandler

- Kind: method
- Signature: (self, marker)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.clearQueue

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.enableFX

- Kind: method
- Signature: (self, isEnabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.enableVoices

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceIndex

- Kind: method
- Signature: (self, circGroup, circName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceInfo

- Kind: method
- Signature: (self, circIndex, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getEventInfo

- Kind: method
- Signature: (self, eventName, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getFirstQueueEvent

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.getPlayingEventData

- Kind: method
- Signature: (self, queueNum, parameter)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.isCategoryEnabled

- Kind: method
- Signature: (self, category)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.isPlaying

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.log

- Kind: method
- Signature: (self, msg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.onNotificationBegins

- Kind: method
- Signature: (self, eventName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.play

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.playNextQueueEvent

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.replayLastQueueEvent

- Kind: method
- Signature: (self, queueNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceGroupWeight

- Kind: method
- Signature: (self, groupName, weight, hold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceWeight

- Kind: method
- Signature: (self, circIndex, weight, hold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setEventCooldown

- Kind: method
- Signature: (self, eventName, cooldown)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setEventPriority

- Kind: method
- Signature: (self, eventName, priority, hold)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.setRemapping

- Kind: method
- Signature: (self, remap)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.IngameSoundNotifications.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.IngameSoundNotifications"
}

### gui.IngameSoundNotifications.LOG_DEBUG

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.IngameSoundNotifications.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.IngameSoundNotifications.LOG_VO

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.IngameSoundNotifications.LOG_WARNING

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.IngameSoundNotifications.SOUND

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 37, 
  "attribute_names": [
    "ALT_VOICES", 
    "AMBIENT", 
    "ARTY_SHOT_ALERT_SOUND", 
    "BASS_BOOST", 
    "CAPTURE_DEVICES", 
    "DETECTION_ALERT_SOUND", 
    "EFFECTS", 
    "GAME_EVENT_AMBIENT", 
    "GAME_EVENT_EFFECTS", 
    "GAME_EVENT_GUI", 
    "GAME_EVENT_MUSIC", 
    "GAME_EVENT_VEHICLES", 
    "GAME_EVENT_VOICE", 
    "GUI", 
    "LOW_QUALITY", 
    "MASTER", 
    "MASTER_TOGGLE", 
    "MUSIC", 
    "MUSIC_HANGAR", 
    "NATIONS_VOICES", 
    "NIGHT_MODE", 
    "PHYSICS_QUALITY", 
    "SOUND_DEVICE", 
    "SOUND_QUALITY", 
    "SOUND_QUALITY_VISIBLE", 
    "SOUND_SPEAKERS", 
    "SUBTITLES", 
    "VEHICLES", 
    "VOICE_NOTIFICATION", 
    "VOIP_ENABLE", 
    "VOIP_ENABLE_CHANNEL", 
    "VOIP_MASTER", 
    "VOIP_MASTER_FADE", 
    "VOIP_MIC", 
    "VOIP_SUPPORTED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.IngameSoundNotifications.TimeDeltaMeter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "measureDeltaTime"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.IngameSoundNotifications.TimeDeltaMeter.measureDeltaTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "gui.IngameSoundNotifications.TimeDeltaMeter"
}

### gui.IngameSoundNotifications._ENABLE_VO_LOGS

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.bool"
}

### gui.IngameSoundNotifications._SUBTITLES_END_MARKER

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.IngameSoundNotifications._SUBTITLE_PREFIX

- Kind: constant
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_type": "__builtin__.str"
}

### gui.IngameSoundNotifications.isPlayerAvatar

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.IngameSoundNotifications.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.IngameSoundNotifications.partial

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.


Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.IngameSoundNotifications.randrange

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### gui.IngameSoundNotifications.viewitems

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

- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._getValue (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._readSection (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._readUserSection (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings._setValue (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.clearCache (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.convert (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getCounters (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getFavorites (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getFilter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getManualData (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getNotifications (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.rebindKey (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setCounters (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setFavorites (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setFilter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setManualData (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setNotifications (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setSettings (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — DECLARES_METHOD → gui.IngameSoundNotifications.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.IngameSoundNotifications.AccountSettings — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.destroy (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — DECLARES_METHOD → gui.IngameSoundNotifications.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.CallbackDelayer — INHERITS → helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.IngameSoundNotifications.ComplexSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.ComplexSoundNotifications._ComplexSoundNotifications__endSoundCallback (Runtime class dictionary)
- gui.IngameSoundNotifications.ComplexSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.ComplexSoundNotifications.destroy (Runtime class dictionary)
- gui.IngameSoundNotifications.ComplexSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.ComplexSoundNotifications.notifyEnemySPGShotSound (Runtime class dictionary)
- gui.IngameSoundNotifications.ComplexSoundNotifications — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkLifetime (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__checkPause (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__importVSEContextClass (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__onTimeWarpStart (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playDelayed (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFX (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__playFirstFromQueue (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__readConfigs (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__resetDelayedCallbacks (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tick (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._IngameSoundNotifications__tickGroup (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._hideSubtitle (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._showSubtitle (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications._soundMarkerHandler (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.clear (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.clearQueue (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.destroy (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.enableFX (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.enableVoices (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceIndex (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getCircumstanceInfo (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getEventInfo (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getFirstQueueEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.getPlayingEventData (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.isCategoryEnabled (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.isPlaying (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.log (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.onNotificationBegins (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.play (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.playNextQueueEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.replayLastQueueEvent (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceGroupWeight (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setCircumstanceWeight (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setEventCooldown (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setEventPriority (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.setRemapping (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — DECLARES_METHOD → gui.IngameSoundNotifications.IngameSoundNotifications.start (Runtime class dictionary)
- gui.IngameSoundNotifications.IngameSoundNotifications — INHERITS → helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.IngameSoundNotifications.IngameSoundNotifications — INHERITS → helpers.CallbackDelayer.TimeDeltaMeter (Runtime class __bases__)
- gui.IngameSoundNotifications.SOUND — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.IngameSoundNotifications.TimeDeltaMeter — DECLARES_METHOD → gui.IngameSoundNotifications.TimeDeltaMeter.measureDeltaTime (Runtime class dictionary)
- gui.IngameSoundNotifications.TimeDeltaMeter — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications.partial — INHERITS → __builtin__.object (Runtime class __bases__)
- gui.IngameSoundNotifications — IMPORTS → BattleReplay (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → BigWorld (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → Event (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → Math (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → ResMgr (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → SoundGroups (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → VSE (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → WWISE (Runtime module namespace reference)
- gui.IngameSoundNotifications — IMPORTS → importlib (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:25:18Z | runtime_introspection | Read-only REPL inventory: 121 symbols and 119 relationships.
