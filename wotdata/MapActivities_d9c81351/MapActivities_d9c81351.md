# MapActivities runtime API

- Module: MapActivities
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:34:01Z
- Symbols: 118
- Resources: 0

## Runtime symbols

### MapActivities

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 31, 
  "attribute_names": [
    "ARENA_PERIOD", 
    "BaseMapActivity", 
    "BigWorld", 
    "ExplosionActivity", 
    "IMapActivities", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "MapActivities", 
    "PixieBG", 
    "PlayerEvents", 
    "ResMgr", 
    "ScenarioActivity", 
    "SoundGroups", 
    "Timer", 
    "WarplaneActivity", 
    "WaveImpulse", 
    "_createActivity", 
    "absolute_import", 
    "dependency", 
    "division", 
    "makeCallbackWeak", 
    "math", 
    "random", 
    "startActivity", 
    "sys"
  ]
}

### MapActivities.ARENA_PERIOD

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

### MapActivities.BaseMapActivity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_readInterval", 
    "_readName", 
    "arenaPeriod", 
    "canPauseVisuals", 
    "canResumeVisuals", 
    "canStart", 
    "create", 
    "destroy", 
    "isActive", 
    "isOver", 
    "isPaused", 
    "isRepeating", 
    "isVisualsPaused", 
    "name", 
    "pauseVisuals", 
    "resumeVisuals", 
    "setStartTime", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MapActivities.BaseMapActivity._readInterval

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity._readName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.arenaPeriod

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.canPauseVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.canResumeVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.canStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.create

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.isOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.isRepeating

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.isVisualsPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.name

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.pauseVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.resumeVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.setStartTime

- Kind: method
- Signature: (self, startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.BaseMapActivity.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.BaseMapActivity"
}

### MapActivities.ExplosionActivity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 18, 
  "attribute_names": [
    "_ExplosionActivity__endEventCallback", 
    "_ExplosionActivity__onModelLoaded", 
    "_ExplosionActivity__playSound", 
    "_ExplosionActivity__update", 
    "_ExplosionActivity__waitEnterWorld", 
    "canStart", 
    "clampStartTime", 
    "create", 
    "isActive", 
    "isOver", 
    "pause", 
    "setPeriod", 
    "setStartTime", 
    "start", 
    "stop"
  ], 
  "bases": [
    "MapActivities.BaseMapActivity"
  ]
}

### MapActivities.ExplosionActivity._ExplosionActivity__endEventCallback

- Kind: method
- Signature: (self, sound)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity._ExplosionActivity__onModelLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity._ExplosionActivity__playSound

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity._ExplosionActivity__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity._ExplosionActivity__waitEnterWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.canStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.clampStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.create

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.isOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.setPeriod

- Kind: method
- Signature: (self, interval)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.setStartTime

- Kind: method
- Signature: (self, startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.ExplosionActivity.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ExplosionActivity"
}

### MapActivities.IMapActivities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MapActivities.IMapActivities.generateOfflineActivities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.IMapActivities"
}

### MapActivities.IMapActivities.setPauseVisuals

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.IMapActivities"
}

### MapActivities.IMapActivities.start

- Kind: method
- Signature: (self, name, targetTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.IMapActivities"
}

### MapActivities.IMapActivities.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.IMapActivities"
}

### MapActivities.LOG_CURRENT_EXCEPTION

- Kind: function
- Signature: (tags=())
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### MapActivities.LOG_ERROR

- Kind: function
- Signature: (msg, *kargs, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### MapActivities.MapActivities

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 24, 
  "attribute_names": [
    "_MapActivities__generateActivities", 
    "_MapActivities__onArenaPeriodChange", 
    "_MapActivities__onAvatarBecomeNonPlayer", 
    "_MapActivities__onAvatarBecomePlayer", 
    "_MapActivities__onAvatarReady", 
    "_MapActivities__onPeriodicTimer", 
    "_MapActivities__setStartTimes", 
    "_MapActivities__startArenaPeriodSpecificActivities", 
    "_generateArenaActivities", 
    "_pauseActivitiesVisuals", 
    "_pauseActivityVisuals", 
    "_resumeActivitiesVisuals", 
    "_resumeActivityVisuals", 
    "destroy", 
    "generateArenaActivitiesTests", 
    "generateOfflineActivities", 
    "setPauseVisuals", 
    "start", 
    "stop"
  ], 
  "bases": [
    "skeletons.map_activities.IMapActivities"
  ]
}

### MapActivities.MapActivities._MapActivities__generateActivities

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._MapActivities__onArenaPeriodChange

- Kind: method
- Signature: (self, period, periodEndTime, periodLength, periodAdditionalInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._MapActivities__onAvatarBecomeNonPlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._MapActivities__onAvatarBecomePlayer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._MapActivities__onAvatarReady

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._MapActivities__onPeriodicTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._MapActivities__setStartTimes

- Kind: method
- Signature: (self, startTimes)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._MapActivities__startArenaPeriodSpecificActivities

- Kind: method
- Signature: (self, period, periodStartTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._generateArenaActivities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._pauseActivitiesVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._pauseActivityVisuals

- Kind: method
- Signature: (activity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._resumeActivitiesVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities._resumeActivityVisuals

- Kind: method
- Signature: (activity)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.generateArenaActivitiesTests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.generateOfflineActivities

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.setPauseVisuals

- Kind: method
- Signature: (self, isPause)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.start

- Kind: method
- Signature: (self, name, targetTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.MapActivities.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.MapActivities"
}

### MapActivities.PixieBG

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_PixieBG__callback", 
    "_PixieBG__data", 
    "_PixieBG__loader", 
    "clear", 
    "destroy", 
    "enablePixie", 
    "force", 
    "name", 
    "onLoad", 
    "onPixieLoaded", 
    "pixie", 
    "scale", 
    "stopEmission", 
    "stopLoading"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MapActivities.PixieBG.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.destroy

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.enablePixie

- Kind: method
- Signature: (pixie, turnOn)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.force

- Kind: method
- Signature: (self, force)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.onLoad

- Kind: method
- Signature: (pixieBGRef, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.onPixieLoaded

- Kind: method
- Signature: (self, newPixie)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.scale

- Kind: method
- Signature: (self, scale)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.stopEmission

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.PixieBG.stopLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.PixieBG"
}

### MapActivities.ScenarioActivity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_ScenarioActivity__onPeriodicTimer", 
    "canStart", 
    "create", 
    "isActive", 
    "isOver", 
    "isVisualsPaused", 
    "pauseVisuals", 
    "resumeVisuals", 
    "setStartTime", 
    "start", 
    "stop"
  ], 
  "bases": [
    "MapActivities.BaseMapActivity"
  ]
}

### MapActivities.ScenarioActivity._ScenarioActivity__onPeriodicTimer

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.canStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.create

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.isOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.isVisualsPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.pauseVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.resumeVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.setStartTime

- Kind: method
- Signature: (self, startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.ScenarioActivity.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.ScenarioActivity"
}

### MapActivities.Timer

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 7, 
  "attribute_names": [
    "_Timer__timeMethod", 
    "getTime", 
    "init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MapActivities.Timer._Timer__timeMethod

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

time() -> float


Attributes JSON:
{
  "owner_class": "MapActivities.Timer"
}

### MapActivities.Timer.getTime

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.Timer"
}

### MapActivities.Timer.init

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.Timer"
}

### MapActivities.WarplaneActivity

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 23, 
  "attribute_names": [
    "FADE_TIME", 
    "_WarplaneActivity__loadEffects", 
    "_WarplaneActivity__onModelLoaded", 
    "_WarplaneActivity__onParticlesLoaded", 
    "_WarplaneActivity__update", 
    "_WarplaneActivity__waitEnterWorld", 
    "canStart", 
    "clampStartTime", 
    "create", 
    "isActive", 
    "isOver", 
    "isPaused", 
    "isVisualsPaused", 
    "pause", 
    "pauseVisuals", 
    "resumeVisuals", 
    "setPeriod", 
    "setStartTime", 
    "start", 
    "stop"
  ], 
  "bases": [
    "MapActivities.BaseMapActivity"
  ]
}

### MapActivities.WarplaneActivity._WarplaneActivity__loadEffects

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity._WarplaneActivity__onModelLoaded

- Kind: method
- Signature: (self, resourceRefs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity._WarplaneActivity__onParticlesLoaded

- Kind: method
- Signature: (self, pixieBG)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity._WarplaneActivity__update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity._WarplaneActivity__waitEnterWorld

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.canStart

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.clampStartTime

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.create

- Kind: method
- Signature: (self, settings)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.isActive

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.isOver

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.isPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.isVisualsPaused

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.pause

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.pauseVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.resumeVisuals

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.setPeriod

- Kind: method
- Signature: (self, period)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.setStartTime

- Kind: method
- Signature: (self, startTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WarplaneActivity.stop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WarplaneActivity"
}

### MapActivities.WaveImpulse

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 8, 
  "attribute_names": [
    "_WaveImpulse__loop", 
    "destroy", 
    "start"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### MapActivities.WaveImpulse._WaveImpulse__loop

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WaveImpulse"
}

### MapActivities.WaveImpulse.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WaveImpulse"
}

### MapActivities.WaveImpulse.start

- Kind: method
- Signature: (self, position)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "MapActivities.WaveImpulse"
}

### MapActivities._createActivity

- Kind: function
- Signature: (typeName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### MapActivities.makeCallbackWeak

- Kind: function
- Signature: (callback, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### MapActivities.startActivity

- Kind: function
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

- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity._readInterval (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity._readName (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.canPauseVisuals (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.canResumeVisuals (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.canStart (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.create (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.destroy (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.isActive (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.isOver (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.isPaused (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.isRepeating (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.isVisualsPaused (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.pauseVisuals (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.resumeVisuals (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.setStartTime (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.start (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_METHOD → MapActivities.BaseMapActivity.stop (Runtime class dictionary)
- MapActivities.BaseMapActivity — DECLARES_PROPERTY → MapActivities.BaseMapActivity.arenaPeriod (Runtime property descriptor)
- MapActivities.BaseMapActivity — DECLARES_PROPERTY → MapActivities.BaseMapActivity.name (Runtime property descriptor)
- MapActivities.BaseMapActivity — INHERITS → __builtin__.object (Runtime class __bases__)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity._ExplosionActivity__endEventCallback (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity._ExplosionActivity__onModelLoaded (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity._ExplosionActivity__playSound (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity._ExplosionActivity__update (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity._ExplosionActivity__waitEnterWorld (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.canStart (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.clampStartTime (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.create (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.isActive (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.isOver (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.pause (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.setPeriod (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.setStartTime (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.start (Runtime class dictionary)
- MapActivities.ExplosionActivity — DECLARES_METHOD → MapActivities.ExplosionActivity.stop (Runtime class dictionary)
- MapActivities.ExplosionActivity — INHERITS → MapActivities.BaseMapActivity (Runtime class __bases__)
- MapActivities.IMapActivities — DECLARES_METHOD → MapActivities.IMapActivities.generateOfflineActivities (Runtime class dictionary)
- MapActivities.IMapActivities — DECLARES_METHOD → MapActivities.IMapActivities.setPauseVisuals (Runtime class dictionary)
- MapActivities.IMapActivities — DECLARES_METHOD → MapActivities.IMapActivities.start (Runtime class dictionary)
- MapActivities.IMapActivities — DECLARES_METHOD → MapActivities.IMapActivities.stop (Runtime class dictionary)
- MapActivities.IMapActivities — INHERITS → __builtin__.object (Runtime class __bases__)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._MapActivities__generateActivities (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._MapActivities__onArenaPeriodChange (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._MapActivities__onAvatarBecomeNonPlayer (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._MapActivities__onAvatarBecomePlayer (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._MapActivities__onAvatarReady (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._MapActivities__onPeriodicTimer (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._MapActivities__setStartTimes (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._MapActivities__startArenaPeriodSpecificActivities (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._generateArenaActivities (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._pauseActivitiesVisuals (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._pauseActivityVisuals (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._resumeActivitiesVisuals (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities._resumeActivityVisuals (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities.destroy (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities.generateArenaActivitiesTests (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities.generateOfflineActivities (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities.setPauseVisuals (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities.start (Runtime class dictionary)
- MapActivities.MapActivities — DECLARES_METHOD → MapActivities.MapActivities.stop (Runtime class dictionary)
- MapActivities.MapActivities — INHERITS → skeletons.map_activities.IMapActivities (Runtime class __bases__)
- MapActivities.PixieBG — DECLARES_METHOD → MapActivities.PixieBG.clear (Runtime class dictionary)
- MapActivities.PixieBG — DECLARES_METHOD → MapActivities.PixieBG.destroy (Runtime class dictionary)
- MapActivities.PixieBG — DECLARES_METHOD → MapActivities.PixieBG.enablePixie (Runtime class dictionary)
- MapActivities.PixieBG — DECLARES_METHOD → MapActivities.PixieBG.force (Runtime class dictionary)
- MapActivities.PixieBG — DECLARES_METHOD → MapActivities.PixieBG.onLoad (Runtime class dictionary)
- MapActivities.PixieBG — DECLARES_METHOD → MapActivities.PixieBG.onPixieLoaded (Runtime class dictionary)
- MapActivities.PixieBG — DECLARES_METHOD → MapActivities.PixieBG.scale (Runtime class dictionary)
- MapActivities.PixieBG — DECLARES_METHOD → MapActivities.PixieBG.stopEmission (Runtime class dictionary)
- MapActivities.PixieBG — DECLARES_METHOD → MapActivities.PixieBG.stopLoading (Runtime class dictionary)
- MapActivities.PixieBG — INHERITS → __builtin__.object (Runtime class __bases__)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity._ScenarioActivity__onPeriodicTimer (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.canStart (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.create (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.isActive (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.isOver (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.isVisualsPaused (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.pauseVisuals (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.resumeVisuals (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.setStartTime (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.start (Runtime class dictionary)
- MapActivities.ScenarioActivity — DECLARES_METHOD → MapActivities.ScenarioActivity.stop (Runtime class dictionary)
- MapActivities.ScenarioActivity — INHERITS → MapActivities.BaseMapActivity (Runtime class __bases__)
- MapActivities.Timer — DECLARES_METHOD → MapActivities.Timer._Timer__timeMethod (Runtime class dictionary)
- MapActivities.Timer — DECLARES_METHOD → MapActivities.Timer.getTime (Runtime class dictionary)
- MapActivities.Timer — DECLARES_METHOD → MapActivities.Timer.init (Runtime class dictionary)
- MapActivities.Timer — INHERITS → __builtin__.object (Runtime class __bases__)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity._WarplaneActivity__loadEffects (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity._WarplaneActivity__onModelLoaded (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity._WarplaneActivity__onParticlesLoaded (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity._WarplaneActivity__update (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity._WarplaneActivity__waitEnterWorld (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.canStart (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.clampStartTime (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.create (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.isActive (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.isOver (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.isPaused (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.isVisualsPaused (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.pause (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.pauseVisuals (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.resumeVisuals (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.setPeriod (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.setStartTime (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.start (Runtime class dictionary)
- MapActivities.WarplaneActivity — DECLARES_METHOD → MapActivities.WarplaneActivity.stop (Runtime class dictionary)
- MapActivities.WarplaneActivity — INHERITS → MapActivities.BaseMapActivity (Runtime class __bases__)
- MapActivities.WaveImpulse — DECLARES_METHOD → MapActivities.WaveImpulse._WaveImpulse__loop (Runtime class dictionary)
- MapActivities.WaveImpulse — DECLARES_METHOD → MapActivities.WaveImpulse.destroy (Runtime class dictionary)
- MapActivities.WaveImpulse — DECLARES_METHOD → MapActivities.WaveImpulse.start (Runtime class dictionary)
- MapActivities.WaveImpulse — INHERITS → __builtin__.object (Runtime class __bases__)
- MapActivities — IMPORTS → BigWorld (Runtime module namespace reference)
- MapActivities — IMPORTS → PlayerEvents (Runtime module namespace reference)
- MapActivities — IMPORTS → ResMgr (Runtime module namespace reference)
- MapActivities — IMPORTS → SoundGroups (Runtime module namespace reference)
- MapActivities — IMPORTS → helpers.dependency (Runtime module namespace reference)
- MapActivities — IMPORTS → math (Runtime module namespace reference)
- MapActivities — IMPORTS → random (Runtime module namespace reference)
- MapActivities — IMPORTS → sys (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:34:01Z | runtime_introspection | Read-only REPL inventory: 118 symbols and 119 relationships.
