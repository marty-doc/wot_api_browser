# holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress runtime API

- Module: holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress
- Status: runtime_inspected
- Last researched (UTC): 2026-12-13T12:31:59Z
- Symbols: 293
- Resources: 0

## Runtime symbols

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress

- Kind: module
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 55, 
  "attribute_names": [
    "BATTLE_PROGRESS_CATEGORY", 
    "CGF", 
    "Cumulativable", 
    "HOObjects", 
    "HangarCameraSystem", 
    "HoPbsChallengesProgressModel", 
    "HoPbsQuestProgressModel", 
    "IEventsCache", 
    "IHangarSpace", 
    "IProgressionCategoryPresenter", 
    "ISettingsCore", 
    "NewYearStorageKeys", 
    "NyChallengeTokenTooltip", 
    "NyGiftMachineTokenTooltip", 
    "ProgressPresenterEntry", 
    "QuestHelper", 
    "QuestTypes", 
    "R", 
    "StageModel", 
    "TokenType", 
    "ViewComponent", 
    "_HoPbsChallengeProgressPresenter", 
    "_ProgressInfo", 
    "_error", 
    "_getRewardQuestIDFromQuestsProgress", 
    "_groupProgressInfoByStages", 
    "_makeProgressInfos", 
    "_packBonusModels", 
    "_packCumulativeProgress", 
    "_packQuestModelFromBattleResults", 
    "_packQuestModelFromCache", 
    "_packStageModels", 
    "_tokensMap", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "defaultdict", 
    "dependency", 
    "fillViewModelsArray", 
    "getBattleResults", 
    "getCelebrityQuestBonusesByFullQuestID", 
    "instance", 
    "isQuestCompleted", 
    "logging", 
    "namedtuple", 
    "packHoChallengeBonuses", 
    "parseHoChallengeQuestsParams", 
    "registerHoPbsProgressionPresenter", 
    "registerProgressionPresenter", 
    "typing"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.BATTLE_PROGRESS_CATEGORY

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "HO_CHALLENGE", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.BATTLE_PROGRESS_CATEGORY", 
    "constants_utils.ConstInjector"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_Cumulativable__getCurrentBattleProgDiff", 
    "_Cumulativable__getProgDiff", 
    "_Cumulativable__isProgressCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_parseProgress", 
    "getBonusData", 
    "getKey", 
    "getProgressPerGroup", 
    "getTotalValue", 
    "getUserString"
  ], 
  "bases": [
    "gui.server_events.conditions._Condition"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__getCurrentBattleProgDiff

- Kind: method
- Signature: (self, curProg, prevProg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__getProgDiff

- Kind: method
- Signature: (self, curProg, prevProg)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__isProgressCompleted

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._parseProgress

- Kind: method
- Signature: (self, curProgData, prevProgData, isCurrentProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getBonusData

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getProgressPerGroup

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getTotalValue

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getUserString

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HOObjects

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 62, 
  "attribute_names": [
    "ActiveCameraAccess", 
    "ActiveCameraIterate", 
    "CameraAccess", 
    "CameraActivated", 
    "CameraFlightAccess", 
    "CameraIterate", 
    "DofAccess", 
    "FlyByAccess", 
    "FovAccess", 
    "IdleAccess", 
    "OrbitAccess", 
    "OrbitActivated", 
    "OrbitIterate", 
    "ParallaxAccess", 
    "Reactions", 
    "ShiftAccess", 
    "TransformAccess", 
    "VehicleToCameraAlignmentAccess", 
    "_HangarCameraSystem__activateDOF", 
    "_HangarCameraSystem__calculateDynamicFov", 
    "_HangarCameraSystem__deactivateCameraComponents", 
    "_HangarCameraSystem__handleLobbyViewMouseEvent", 
    "_HangarCameraSystem__interpolateDOF", 
    "_HangarCameraSystem__interpolateFOV", 
    "_HangarCameraSystem__normaliseAngle", 
    "_HangarCameraSystem__onCameraSwitched", 
    "_HangarCameraSystem__onFlybyFinished", 
    "_HangarCameraSystem__onSetFovSetting", 
    "_HangarCameraSystem__setCameraShift", 
    "_HangarCameraSystem__setupCamera", 
    "_HangarCameraSystem__setupFlightParams", 
    "_HangarCameraSystem__startFlight", 
    "_HangarCameraSystem__switchByCameraName", 
    "_hangarSpace", 
    "_settingsCore", 
    "activateCamera", 
    "activateCameraFlyby", 
    "cameraExists", 
    "deactivateCameraFlyby", 
    "enableMovementByMouse", 
    "enablePlatoonMode", 
    "findCameraGameObjectByName", 
    "getCameraFlyBy", 
    "getCurrentCameraName", 
    "isCameraAdded", 
    "isCameraSwitching", 
    "moveCamera", 
    "onCameraAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onOrbitCameraActivated", 
    "resetCameraTarget", 
    "setDOFParams", 
    "setMinDist", 
    "switchByCameraName", 
    "switchToTank", 
    "tick", 
    "update"
  ], 
  "bases": [
    "CGF.System"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__activateDOF

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__interpolateDOF

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__interpolateFOV

- Kind: method
- Signature: (self, progress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__normaliseAngle

- Kind: method
- Signature: (self, angle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onCameraSwitched

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onFlybyFinished

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onSetFovSetting

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setCameraShift

- Kind: method
- Signature: (self, shiftComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setupCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setupFlightParams

- Kind: method
- Signature: (self, gameObject, prevCameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__startFlight

- Kind: method
- Signature: (self, prevMatrix, targetMatrix)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.activateCamera

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.activateCameraFlyby

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.cameraExists

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.deactivateCameraFlyby

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.enableMovementByMouse

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.enablePlatoonMode

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.findCameraGameObjectByName

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.getCameraFlyBy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.getCurrentCameraName

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.isCameraAdded

- Kind: method
- Signature: (self, cameraName)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.isCameraSwitching

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.moveCamera

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onCameraAdded

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onMappingLoaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onMappingUnloaded

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onOrbitCameraActivated

- Kind: method
- Signature: (self, cameraComponent)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.resetCameraTarget

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.setDOFParams

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.setMinDist

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.switchByCameraName

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.switchToTank

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.tick

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.update

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 10, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "getStages", 
    "getStagesType", 
    "onNavigate", 
    "setStages"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.getStages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.getStagesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.setStages

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCurrentProgress", 
    "getDescription", 
    "getEarned", 
    "getIconKey", 
    "getIsCumulative", 
    "getTotalProgress", 
    "setCurrentProgress", 
    "setDescription", 
    "setEarned", 
    "setIconKey", 
    "setIsCumulative", 
    "setTotalProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getCurrentProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getDescription

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getEarned

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getIconKey

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getIsCumulative

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getTotalProgress

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setCurrentProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setDescription

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setEarned

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setIconKey

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setIsCumulative

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setTotalProgress

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.dailyQuests

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActionEntities

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActions

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAdvisableQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAffectedAction

- Kind: method
- Signature: (self, item)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAllEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAllQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAnnouncedActions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBalancedSquadBounds

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBattleQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBoosterAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getCompensation

- Kind: method
- Signature: (self, tokenID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getCurrentEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getDailyEpicQuest

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getDailyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getEconomicsAction

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getEvents

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getFutureEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getGroups

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getHiddenQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getItemAction

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLobbyHeaderTabCounter

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLockedPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLockedQuestTypes

- Kind: method
- Signature: (self, branch)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getMotiveQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getPersonalMissions

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getPremiumQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getProgressiveReward

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByIDs

- Kind: method
- Signature: (self, qIDs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByTokenBonus

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByTokenRequirement

- Kind: method
- Signature: (self, token)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsDossierBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getRankedQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getRentAction

- Kind: method
- Signature: (self, item, rentPackage)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadBonusLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadPenaltyLevelDistance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadXPFactor

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadZeroBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getUngroupedBasicQuestByID

- Kind: method
- Signature: (self, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getWeeklyQuests

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.hasQuestDelayedRewards

- Kind: method
- Signature: (self, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isBalancedSquadEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isSquadXpFactorsEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isStarted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.prefetcher

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.questsProgress

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.start

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.stop

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.update

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.waitForSync

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 51, 
  "attribute_names": [
    "destroy", 
    "getAnchorParams", 
    "getCentralPointForArea", 
    "getVehicleEntity", 
    "getVehicleEntityAppearance", 
    "init", 
    "inited", 
    "isCursorOver3DScene", 
    "isModelLoaded", 
    "isPremium", 
    "isSelectionEnabled", 
    "lockVehicleSelectable", 
    "onHeroTankReady", 
    "onMouseDown", 
    "onMouseEnter", 
    "onMouseExit", 
    "onMouseUp", 
    "onNotifyCursorOver3dScene", 
    "onPremiumChanged", 
    "onSpaceChanged", 
    "onSpaceChangedByAction", 
    "onSpaceCreate", 
    "onSpaceCreating", 
    "onSpaceDestroy", 
    "onSpaceRefresh", 
    "onSpaceRefreshCompleted", 
    "onStatsReceived", 
    "onVehicleChangeStarted", 
    "onVehicleChanged", 
    "refreshSpace", 
    "removeVehicle", 
    "resetLastUpdatedVehicle", 
    "setSelectionEnabled", 
    "space", 
    "spaceID", 
    "spaceInited", 
    "spaceLoading", 
    "spacePath", 
    "startToUpdateVehicle", 
    "unlockVehicleSelectable", 
    "updateAnchorsParams", 
    "updatePreviewVehicle", 
    "updateVehicle", 
    "updateVehicleDescriptor", 
    "updateVehicleOutfit", 
    "videoCameraController", 
    "visibilityMask"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.destroy

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getAnchorParams

- Kind: method
- Signature: (self, slotId, areaId, regionId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getCentralPointForArea

- Kind: method
- Signature: (self, areaID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getVehicleEntity

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getVehicleEntityAppearance

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.init

- Kind: method
- Signature: (self, isPremium)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.inited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isCursorOver3DScene

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isModelLoaded

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isPremium

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isSelectionEnabled

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.lockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.onPremiumChanged

- Kind: method
- Signature: (self, isPremium, attrs, premiumExpiryTime)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.refreshSpace

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.removeVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.resetLastUpdatedVehicle

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.setSelectionEnabled

- Kind: method
- Signature: (self, enabled)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.space

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceID

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceInited

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceLoading

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spacePath

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.startToUpdateVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.unlockVehicleSelectable

- Kind: method
- Signature: (self, consumer)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateAnchorsParams

- Kind: method
- Signature: (self, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updatePreviewVehicle

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicle

- Kind: method
- Signature: (self, vehicle)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicleDescriptor

- Kind: method
- Signature: (self, descr)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicleOutfit

- Kind: method
- Signature: (self, outfit)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.videoCameraController

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.visibilityMask

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "getPathToResource", 
    "getViewAlias"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applySetting

- Kind: method
- Signature: (self, key, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applySettings

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applyStorages

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.clear

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.clearStorages

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.confirmChanges

- Kind: method
- Signature: (self, confirmators)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.fini

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.getApplyMethod

- Kind: method
- Signature: (self, diff)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.getSetting

- Kind: method
- Signature: (self, name)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.init

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.interfaceScale

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.isReady

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.isSettingChanged

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.options

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.packSettings

- Kind: method
- Signature: (self, names)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.previewSetting

- Kind: method
- Signature: (self, name, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.revertSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.serverSettings

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.setOverrideSettings

- Kind: method
- Signature: (self, overrideDict, disableStorages)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.storages

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.unsetOverrideSettings

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NewYearStorageKeys

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 4, 
  "attribute_names": [
    "BOOL_FLAGS", 
    "NY_INTRO_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyChallengeTokenTooltip__celebritySceneController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip._onLoading

- Kind: method
- Signature: (self, tokenType)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip._initialize

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

ProgressPresenterEntry(progressFilter, presenter)

Attributes JSON:
{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "presenter", 
    "progressFilter"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new ProgressPresenterEntry object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new ProgressPresenterEntry object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry.presenter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry.progressFilter

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 45, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper._CelebrityQuestTokenParts__splitQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestIDSortKey

- Kind: method
- Signature: (cls, qID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestInfo

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestOrderInfo

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getTypeFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isBattleQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isCelebrityFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isDayQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isRerollQuestsID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isRewardQuestID

- Kind: method
- Signature: (cls, questID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestID

- Kind: method
- Signature: (cls, *args)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestIDFromDigits

- Kind: method
- Signature: (cls, typeNum, questNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestIDFromFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestRerollToken

- Kind: method
- Signature: (cls, questInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestRerollTokenByFullQuestID

- Kind: method
- Signature: (cls, fullQuestID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeRewardsQuestIDFromFullQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeRewardsQuestIDFromQuestID

- Kind: method
- Signature: (cls, questID, tokens)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeUpcomingRewardsQuestID

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestTypes

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 6, 
  "attribute_names": [
    "DILIGENCE", 
    "SKILL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getBonuses", 
    "getBonusesType", 
    "getQuests", 
    "getQuestsType", 
    "setBonuses", 
    "setQuests"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel._initialize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getBonuses

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getBonusesType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getQuests

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getQuestsType

- Kind: method
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.setBonuses

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.setQuests

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.TokenType

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 13, 
  "attribute_names": [
    "MASTERY", 
    "SIMPLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._ViewComponent__constructChildFromFactory

- Kind: method
- Signature: (self, resId, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._ViewComponent__onChildEnabledChanged

- Kind: method
- Signature: (self, uid)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._constructChild

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getChild

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getChildComponents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getRoot

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._initChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._prepareChild

- Kind: method
- Signature: (self, uid, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._prepareChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._registerChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._removeChildren

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._setChild

- Kind: method
- Signature: (self, posId, child)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._unregisterChild

- Kind: method
- Signature: (self, uid, destroy)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.dependencies

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.dependents

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.getChildByPosId

- Kind: method
- Signature: (self, posId)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.isEnabled

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.prepare

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.setEnabled

- Kind: method
- Signature: (self, value)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "attribute_count": 20, 
  "attribute_names": [
    "_HoPbsChallengeProgressPresenter__hangarSpace", 
    "_HoPbsChallengeProgressPresenter__moveToChallenge", 
    "_HoPbsChallengeProgressPresenter__settingsCore", 
    "_HoPbsChallengeProgressPresenter__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "getPathToResource", 
    "getViewAlias", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._HoPbsChallengeProgressPresenter__moveToChallenge

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._HoPbsChallengeProgressPresenter__updateModel

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._finalize

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._getEvents

- Kind: method
- Signature: (self)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._onLoading

- Kind: method
- Signature: (self, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.createToolTip

- Kind: method
- Signature: (self, event)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.createToolTipContent

- Kind: method
- Signature: (self, event, contentID)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.getPathToResource

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.getViewAlias

- Kind: method
- Signature: (cls)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.viewModel

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

_ProgressInfo(quest, pPrev, pCur, isReset, isCompleted, qNum, qType)

Attributes JSON:
{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isCompleted", 
    "isReset", 
    "pCur", 
    "pPrev", 
    "qNum", 
    "qType", 
    "quest"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._asdict

- Kind: method
- Signature: (t)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._make

- Kind: method
- Evidence: RUNTIME_INTROSPECTION

Make a new _ProgressInfo object from a sequence or iterable

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._replace

- Kind: method
- Signature: (_self, **kwds)
- Evidence: RUNTIME_INTROSPECTION

Return a new _ProgressInfo object replacing specified fields with new values

Attributes JSON:
{
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.isCompleted

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 4

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.isReset

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 3

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.pCur

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 2

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.pPrev

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 1

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.qNum

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 5

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.qType

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 6

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.quest

- Kind: property
- Evidence: RUNTIME_INTROSPECTION

Alias for field number 0

Attributes JSON:
{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._error

- Kind: function
- Signature: (self, msg, *args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._getRewardQuestIDFromQuestsProgress

- Kind: function
- Signature: (pInfo, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._groupProgressInfoByStages

- Kind: function
- Signature: (pInfoByQids)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._makeProgressInfos

- Kind: function
- Signature: (questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packBonusModels

- Kind: function
- Signature: (stage, stageModel, tooltipsData, pCntByQNum, questsProgress)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packCumulativeProgress

- Kind: function
- Signature: (pInfo, questModel)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packQuestModelFromBattleResults

- Kind: function
- Signature: (pInfo)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packQuestModelFromCache

- Kind: function
- Signature: (quest)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._packStageModels

- Kind: function
- Signature: (questsProgress, pInfos, pCntByQNum)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._tokensMap

- Kind: redacted_sensitive
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "value_collected": false, 
  "value_type": "__builtin__.dict"
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.backportTooltipDecorator

- Kind: function
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.defaultdict

- Kind: class
- Evidence: RUNTIME_INTROSPECTION

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.


Attributes JSON:
{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.fillViewModelsArray

- Kind: function
- Signature: (viewModels, array)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.getBattleResults

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.getCelebrityQuestBonusesByFullQuestID

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.instance

- Kind: function
- Signature: (class_)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.isQuestCompleted

- Kind: function
- Signature: (_, pPrev, pCur)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.namedtuple

- Kind: function
- Signature: (*args, **kwargs)
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.packHoChallengeBonuses

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.parseHoChallengeQuestsParams

- Kind: function
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.registerHoPbsProgressionPresenter

- Kind: function
- Signature: ()
- Evidence: RUNTIME_INTROSPECTION

Attributes JSON:
{
  "callable": true
}

### holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.registerProgressionPresenter

- Kind: function
- Signature: (questCategory, itemClsTuplesList)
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

- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.BATTLE_PROGRESS_CATEGORY — INHERITS → constants.BATTLE_PROGRESS_CATEGORY (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.BATTLE_PROGRESS_CATEGORY — INHERITS → constants_utils.ConstInjector (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__getCurrentBattleProgDiff (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__getProgDiff (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._Cumulativable__isProgressCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable._parseProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getBonusData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getProgressPerGroup (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getTotalValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable.getUserString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.Cumulativable — INHERITS → gui.server_events.conditions._Condition (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HOObjects — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__activateDOF (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__calculateDynamicFov (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__deactivateCameraComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__handleLobbyViewMouseEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__interpolateDOF (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__interpolateFOV (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__normaliseAngle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onCameraSwitched (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onFlybyFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__onSetFovSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setCameraShift (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setupCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__setupFlightParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__startFlight (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem._HangarCameraSystem__switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.activateCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.activateCameraFlyby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.cameraExists (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.deactivateCameraFlyby (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.enableMovementByMouse (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.enablePlatoonMode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.findCameraGameObjectByName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.getCameraFlyBy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.getCurrentCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.isCameraAdded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.isCameraSwitching (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.moveCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onCameraAdded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onMappingLoaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onMappingUnloaded (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.onOrbitCameraActivated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.resetCameraTarget (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.setDOFParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.setMinDist (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.switchByCameraName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.switchToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.tick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HangarCameraSystem — INHERITS → CGF.System (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.getStages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.getStagesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel.setStages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsChallengesProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getCurrentProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getEarned (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getIconKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getIsCumulative (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.getTotalProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setCurrentProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setEarned (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setIconKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setIsCumulative (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel.setTotalProgress (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.HoPbsQuestProgressModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.start (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IEventsCache — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.destroy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getAnchorParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getCentralPointForArea (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getVehicleEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.getVehicleEntityAppearance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.lockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.onPremiumChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.refreshSpace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.removeVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.resetLastUpdatedVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.setSelectionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.startToUpdateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.unlockVehicleSelectable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateAnchorsParams (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updatePreviewVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicleDescriptor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.updateVehicleOutfit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.inited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isCursorOver3DScene (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isModelLoaded (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isPremium (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.isSelectionEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.space (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spaceInited (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.spacePath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.videoCameraController (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace.visibilityMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IHangarSpace — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter.getPathToResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter.getViewAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.IProgressionCategoryPresenter — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applySetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applySettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.applyStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.clearStorages (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.confirmChanges (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.getApplyMethod (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.getSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.isSettingChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.packSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.previewSetting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.revertSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.interfaceScale (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.isReady (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.options (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore.storages (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ISettingsCore — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NewYearStorageKeys — INHERITS → shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyChallengeTokenTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.NyGiftMachineTokenTooltip — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry.presenter (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry.progressFilter (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ProgressPresenterEntry — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestHelper — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.QuestTypes — INHERITS → __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.getQuestsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.setBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel.setQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.StageModel — INHERITS → frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.TokenType — INHERITS → enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.ViewComponent — INHERITS → gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._HoPbsChallengeProgressPresenter__moveToChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._HoPbsChallengeProgressPresenter__updateModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.getPathToResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.getViewAlias (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — INHERITS → gui.impl.lobby.battle_results.missions_progress.progression_presenter_interface.IProgressionCategoryPresenter (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._HoPbsChallengeProgressPresenter — INHERITS → gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._asdict (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._make (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_METHOD → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo._replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.isCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.isReset (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.pCur (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.pPrev (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.qNum (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.qType (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — DECLARES_PROPERTY → holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo.quest (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress._ProgressInfo — INHERITS → __builtin__.tuple (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress.defaultdict — INHERITS → __builtin__.dict (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress — IMPORTS → CGF (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress — IMPORTS → helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress — IMPORTS → logging (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.battle_results.missions_progress.ho_pbs_challenge_progress — IMPORTS → typing (Runtime module namespace reference)

## Unknowns and follow-up


## Evidence

- 2026-12-13T12:31:59Z | runtime_introspection | Read-only REPL inventory: 293 symbols and 277 relationships.
