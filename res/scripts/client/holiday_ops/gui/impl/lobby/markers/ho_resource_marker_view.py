# Embedded file name: holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/markers/ho_resource_marker_view.py
from __future__ import absolute_import
from wg_async import delay, wg_async, wg_await
from frameworks.wulf import ViewSettings
from skeletons.gui.lobby_context import ILobbyContext
from skeletons.gui.shared import IItemsCache
from gui.impl.gen import R
from gui.shared import EVENT_BUS_SCOPE, g_eventBus
from helpers import dependency, time_utils
from helpers.server_settings import serverSettingsChangeListener
from holiday_ops.gui.ho_constants import HOObjects, SyncDataKeys
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.ho_constants import Resource
from holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.markers.ho_resource_marker_model import AnimationState, HoResourceMarkerModel, MarkerType
from holiday_ops.gui.impl.lobby.markers.ho_hangar_marker_view import HOHangarMarkerView
from holiday_ops.gui.shared.events import ResourcesEvent
from holiday_ops.helpers.ho_resource_collecting_helper import getAvgResourcesByCollecting, getCollectingCooldownTime, isCollectingAvailable
from holiday_ops.helpers.holiday_ops_helper import getHOGeneralConfig
from holiday_ops.helpers.navigation import HolidayOpsNavigation
from holiday_ops.skeletons.game_control import IFriendServiceController
from holiday_ops_common.settings import CONFIG_NAME, ResourceCollectingConsts

class HOResourceMarkerView(HOHangarMarkerView):
    RESOURCE_NAME = ''
    __lobbyContext = dependency.descriptor(ILobbyContext)
    __friendService = dependency.descriptor(IFriendServiceController)
    __itemsCache = dependency.descriptor(IItemsCache)

    def __init__(self, *args, **kwargs):
        settings = ViewSettings(R.views.holiday_ops.mono.holiday_ops_marker.ho_resource_marker(), model=HoResourceMarkerModel(), args=args, kwargs=kwargs)
        self.__lockForCustomAnimation = False
        super(HOResourceMarkerView, self).__init__(settings)

    @property
    def viewModel(self):
        return self.getViewModel()

    def _onLoading(self, *args, **kwargs):
        super(HOResourceMarkerView, self)._onLoading(*args, **kwargs)
        self.viewModel.setResourceType(self.RESOURCE_NAME.value)
        self.__initAnimState()
        self.__updateData()

    def _setMarkerVisible(self, isVisible):
        with self.viewModel.transaction() as model:
            model.setIsVisible(isVisible and HolidayOpsNavigation.getCurrentObject() == HOObjects.RESOURCES)

    def _canShowMarkers--- This code section failed: ---

0	LOAD_GLOBAL       'getCollectingCooldownTime'
3	CALL_FUNCTION_0   None
6	STORE_FAST        'cooldownTime'

9	LOAD_GLOBAL       'getHOGeneralConfig'
12	CALL_FUNCTION_0   None
15	LOAD_ATTR         'getEventEndTime'
18	CALL_FUNCTION_0   None
21	LOAD_GLOBAL       'time_utils'
24	LOAD_ATTR         'getServerUTCTime'
27	CALL_FUNCTION_0   None
30	BINARY_SUBTRACT   None
31	STORE_FAST        'eventEndTimeTill'

34	LOAD_FAST         'self'
37	LOAD_ATTR         '__friendService'
40	LOAD_ATTR         'isInFriendHangar'
43	STORE_FAST        'isInFriendHangar'

46	LOAD_FAST         'self'
49	LOAD_ATTR         '__friendService'
52	LOAD_ATTR         'friendHangarSpaId'
55	LOAD_FAST         'self'
58	LOAD_ATTR         '__friendService'
61	LOAD_ATTR         'bestFriendList'
64	COMPARE_OP        'in'
67	STORE_FAST        'isBestFriend'

70	LOAD_FAST         'self'
73	LOAD_ATTR         '__friendService'
76	LOAD_ATTR         'getFriendCollectingCooldownTime'
79	CALL_FUNCTION_0   None
82	STORE_FAST        'friendCooldown'

85	LOAD_GLOBAL       'super'
88	LOAD_GLOBAL       'HOResourceMarkerView'
91	LOAD_FAST         'self'
94	CALL_FUNCTION_2   None
97	LOAD_ATTR         '_canShowMarkers'
100	CALL_FUNCTION_0   None
103	JUMP_IF_FALSE_OR_POP '137'

106	LOAD_FAST         'isInFriendHangar'
109	POP_JUMP_IF_FALSE '128'
112	LOAD_FAST         'isBestFriend'
115	JUMP_IF_FALSE_OR_POP '137'
118	LOAD_FAST         'friendCooldown'
121	LOAD_FAST         'eventEndTimeTill'
124	COMPARE_OP        '<'
127	RETURN_END_IF     None
128_0	COME_FROM         '115'
128	LOAD_FAST         'cooldownTime'
131	LOAD_FAST         'eventEndTimeTill'
134	COMPARE_OP        '<'
137_0	COME_FROM         '103'
137	RETURN_VALUE      None
-1	RETURN_LAST       None

Syntax error at or near `RETURN_END_IF' token at offset 127

    def _getEvents(self):
        resHelper = self._hoController.resourceCollecting
        return super(HOResourceMarkerView, self)._getEvents() + ((self.viewModel.onAnimationEnd, self.__onCollectingAnimationEnd),
         (self.viewModel.onAnimationStart, self.__onCollectingAnimationStart),
         (self._hoController.onDataUpdated, self.__onDataUpdated),
         (self.__friendService.onFriendHangarEnter, self.__onFriendHangarEnter),
         (self.__friendService.onFriendHangarExit, self.__onFriendHangarExit),
         (self.__friendService.onBestFriendsUpdated, self.__onBestFriendsUpdated),
         (resHelper.onStartCollectingAnim, self.__onCollectingAnimStart),
         (resHelper.onStartCollectingAvailableAnim, self.__onStartCollectingAvailableAnim),
         (resHelper.onCancelCollectingAnim, self.__onCancelCollectingAnim),
         (resHelper.onCollectingUpdateLock, self.__onCollectingUpdateLock),
         (self.__lobbyContext.getServerSettings().onServerSettingsChange, self.__onServerSettingsChanged),
         (self.__itemsCache.onSyncCompleted, self.__onSyncCompleted))

    def __initAnimState(self):
        self.viewModel.setAnimationState(AnimationState.AVAILABLE if isCollectingAvailable() else AnimationState.DISABLED)

    @wg_async
    def __onCollectingAnimStart(self, resourceName, waitAnim):
        if resourceName != self.RESOURCE_NAME:
            return
        self.viewModel.setAnimationState(AnimationState.COLLECTING)
        if not waitAnim:
            yield wg_await(delay(0.1))
            if self.viewModel:
                self.__initAnimState()

    def __onStartCollectingAvailableAnim(self):
        self.viewModel.setAnimationState(AnimationState.AVAILABLE)

    def __onCancelCollectingAnim(self):
        if self.viewModel.getAnimationState() == AnimationState.COLLECTING:
            self.__initAnimState()

    def __onCollectingAnimationEnd(self):
        self.viewModel.setAnimationState(AnimationState.DISABLED)
        self.__updateVisibility()

    def __onCollectingAnimationStart(self):
        g_eventBus.handleEvent(ResourcesEvent(eventType=ResourcesEvent.RESOURCE_COLLECTED, ctx={'resource': self.RESOURCE_NAME}), scope=EVENT_BUS_SCOPE.LOBBY)

    def __onFriendHangarEnter(self, *_):
        self.__lockForCustomAnimation = False
        self.__updateData()
        self.__initAnimState()

    def __onFriendHangarExit(self, *_):
        self.__lockForCustomAnimation = False
        self.__updateData()
        self.__initAnimState()

    def __onDataUpdated(self, keys, _):
        if SyncDataKeys.RESOURCE_COLLECTING in keys and self.__lockForCustomAnimation is False:
            self.__updateData()

    def __onSyncCompleted(self, *_):
        if self.__lockForCustomAnimation is False:
            self.__updateData()

    def __onBestFriendsUpdated(self):
        if not self.__lockForCustomAnimation:
            self.__updateVisibility()
            self.__initAnimState()

    def __onCollectingUpdateLock(self, enable):
        self.__lockForCustomAnimation = enable
        if enable is False:
            self.__updateData()

    def __updateData(self):
        self.__updateVisibility()
        with self.viewModel.transaction() as model:
            if not self.__friendService.isInFriendHangar:
                self.viewModel.setMarkerType(MarkerType.DEFAULT)
            else:
                self.viewModel.setMarkerType(MarkerType.FRIEND)
            model.setCollectAmount(getAvgResourcesByCollecting())

    def __updateVisibility(self):
        self._setMarkerVisible(self._canShowMarkers())

    @serverSettingsChangeListener(CONFIG_NAME)
    def __onServerSettingsChanged(self, diff):
        if diff.get(CONFIG_NAME).get(ResourceCollectingConsts.CONFIG_NAME):
            self.__updateData()


class HOCrystalMarkerView(HOResourceMarkerView):
    RESOURCE_NAME = Resource.CRYSTAL


class HOEmeraldMarkerView(HOResourceMarkerView):
    RESOURCE_NAME = Resource.EMERALD


class HOAmberMarkerView(HOResourceMarkerView):
    RESOURCE_NAME = Resource.AMBER


class HOIronMarkerView(HOResourceMarkerView):
    RESOURCE_NAME = Resource.IRON