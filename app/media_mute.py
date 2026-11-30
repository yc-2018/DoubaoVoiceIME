#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""录音期间静音其他程序正在播放的声音（WASAPI 会话级静音）。"""

import traceback
from ctypes import POINTER, c_float, c_int, c_ulong, c_void_p, c_wchar_p

import comtypes
from comtypes import (CLSCTX_INPROC_SERVER, COMMETHOD, GUID, HRESULT, IUnknown,
                      CoCreateInstance)

CLSID_MMDeviceEnumerator = GUID("{BCDE0395-E52F-467C-8E3D-C4579291692E}")
IID_IMMDeviceEnumerator = GUID("{A95664D2-9614-4F35-A746-DE8DB63617E6}")
IID_IMMDevice = GUID("{D666063F-1587-4E43-81F1-B948E807363F}")
IID_IAudioSessionManager2 = GUID("{77AA99A0-1BD6-484F-8BC7-2C654C9A9B6F}")
IID_IAudioSessionEnumerator = GUID("{E2F5BB11-0570-40CA-ACDD-3AA01277DEE8}")
IID_IAudioSessionControl = GUID("{F4B1A599-7266-4319-A8CA-E70ACB11E8CD}")
IID_ISimpleAudioVolume = GUID("{87CE5498-68D6-44E5-9215-6DA47EF883D8}")

ERENDER = 0
ECONSOLE = 0
CLSCTX_ALL = 23
SESSION_STATE_ACTIVE = 1


class ISimpleAudioVolume(IUnknown):
    _iid_ = IID_ISimpleAudioVolume
    _methods_ = [
        COMMETHOD([], HRESULT, "SetMasterVolume",
                  (["in"], c_float, "fLevel"),
                  (["in"], POINTER(GUID), "EventContext")),
        COMMETHOD([], HRESULT, "GetMasterVolume", (["out"], POINTER(c_float), "pfLevel")),
        COMMETHOD([], HRESULT, "SetMute",
                  (["in"], c_int, "bMute"),
                  (["in"], POINTER(GUID), "EventContext")),
        COMMETHOD([], HRESULT, "GetMute", (["out"], POINTER(c_int), "pbMute")),
    ]


class IAudioSessionControl(IUnknown):
    _iid_ = IID_IAudioSessionControl
    _methods_ = [
        COMMETHOD([], HRESULT, "GetState", (["out"], POINTER(c_int), "pRetVal")),
        COMMETHOD([], HRESULT, "GetDisplayName", (["out"], POINTER(c_wchar_p), "pRetVal")),
        COMMETHOD([], HRESULT, "SetDisplayName",
                  (["in"], c_wchar_p, "newName"),
                  (["in"], POINTER(GUID), "EventContext"),
                  (["out"], POINTER(c_int), "pRetVal")),
        COMMETHOD([], HRESULT, "GetIconPath", (["out"], POINTER(c_wchar_p), "pRetVal")),
        COMMETHOD([], HRESULT, "SetIconPath",
                  (["in"], c_wchar_p, "newPath"),
                  (["in"], POINTER(GUID), "EventContext"),
                  (["out"], POINTER(c_int), "pRetVal")),
        COMMETHOD([], HRESULT, "GetGroupingParam", (["out"], POINTER(GUID), "pRetVal")),
        COMMETHOD([], HRESULT, "SetGroupingParam",
                  (["in"], POINTER(GUID), "Override"),
                  (["in"], POINTER(GUID), "EventContext"),
                  (["out"], POINTER(c_int), "pRetVal")),
        COMMETHOD([], HRESULT, "RegisterAudioSessionNotification",
                  (["in"], c_void_p, "NewNotifications")),
        COMMETHOD([], HRESULT, "UnregisterAudioSessionNotification",
                  (["in"], c_void_p, "NewNotifications")),
    ]


class IAudioSessionEnumerator(IUnknown):
    _iid_ = IID_IAudioSessionEnumerator
    _methods_ = [
        COMMETHOD([], HRESULT, "GetCount", (["out"], POINTER(c_int), "SessionCount")),
        COMMETHOD([], HRESULT, "GetSession",
                  (["in"], c_int, "SessionCount"),
                  (["out"], POINTER(POINTER(IAudioSessionControl)), "Session")),
    ]


class IAudioSessionManager2(IUnknown):
    _iid_ = IID_IAudioSessionManager2
    _methods_ = [
        COMMETHOD([], HRESULT, "GetAudioSessionControl",
                  (["in"], POINTER(GUID), "AudioSessionGuid"),
                  (["in"], c_ulong, "StreamFlags"),
                  (["out"], POINTER(POINTER(IAudioSessionControl)), "SessionControl")),
        COMMETHOD([], HRESULT, "GetSimpleAudioVolume",
                  (["in"], POINTER(GUID), "AudioSessionGuid"),
                  (["in"], c_ulong, "StreamFlags"),
                  (["out"], POINTER(POINTER(ISimpleAudioVolume)), "AudioVolume")),
        COMMETHOD([], HRESULT, "GetSessionEnumerator",
                  (["out"], POINTER(POINTER(IAudioSessionEnumerator)), "SessionEnum")),
        COMMETHOD([], HRESULT, "RegisterSessionNotification",
                  (["in"], c_void_p, "SessionNotification")),
        COMMETHOD([], HRESULT, "UnregisterSessionNotification",
                  (["in"], c_void_p, "SessionNotification")),
        COMMETHOD([], HRESULT, "RegisterDuckNotification",
                  (["in"], c_wchar_p, "sessionID"),
                  (["in"], c_void_p, "duckNotification")),
        COMMETHOD([], HRESULT, "UnregisterDuckNotification",
                  (["in"], c_void_p, "duckNotification")),
    ]


class IMMDevice(IUnknown):
    _iid_ = IID_IMMDevice
    _methods_ = [
        COMMETHOD([], HRESULT, "Activate",
                  (["in"], POINTER(GUID), "iid"),
                  (["in"], c_ulong, "dwClsCtx"),
                  (["in"], c_void_p, "pActivationParams"),
                  (["out"], POINTER(POINTER(IUnknown)), "ppInterface")),
        COMMETHOD([], HRESULT, "OpenPropertyStore",
                  (["in"], c_ulong, "stgmAccess"),
                  (["out"], POINTER(c_void_p), "ppProperties")),
        COMMETHOD([], HRESULT, "GetId", (["out"], POINTER(c_wchar_p), "ppstrId")),
        COMMETHOD([], HRESULT, "GetState", (["out"], POINTER(c_ulong), "pdwState")),
    ]


class IMMDeviceEnumerator(IUnknown):
    _iid_ = IID_IMMDeviceEnumerator
    _methods_ = [
        COMMETHOD([], HRESULT, "EnumAudioEndpoints",
                  (["in"], c_int, "dataFlow"),
                  (["in"], c_ulong, "dwStateMask"),
                  (["out"], POINTER(c_void_p), "ppDevices")),
        COMMETHOD([], HRESULT, "GetDefaultAudioEndpoint",
                  (["in"], c_int, "dataFlow"),
                  (["in"], c_int, "role"),
                  (["out"], POINTER(POINTER(IMMDevice)), "ppEndpoint")),
        COMMETHOD([], HRESULT, "GetDevice",
                  (["in"], c_wchar_p, "pwstrId"),
                  (["out"], POINTER(POINTER(IMMDevice)), "ppDevice")),
        COMMETHOD([], HRESULT, "RegisterEndpointNotificationCallback",
                  (["in"], c_void_p, "pClient")),
        COMMETHOD([], HRESULT, "UnregisterEndpointNotificationCallback",
                  (["in"], c_void_p, "pClient")),
    ]


def _session_manager():
    en = CoCreateInstance(CLSID_MMDeviceEnumerator, interface=IMMDeviceEnumerator,
                          clsctx=CLSCTX_INPROC_SERVER)
    dev = en.GetDefaultAudioEndpoint(ERENDER, ECONSOLE)
    unk = dev.Activate(IID_IAudioSessionManager2, CLSCTX_ALL, None)
    return unk.QueryInterface(IAudioSessionManager2)


class MediaMuter:
    """在一次录音会话内静音正在播放的应用，并在结束时恢复。需在同一线程使用。"""

    def __init__(self, log=None):
        self._log = log or (lambda msg: None)
        self._inited = False
        self._muted = []

    def mute_playing(self):
        self._release()
        try:
            comtypes.CoInitialize()
            self._inited = True
        except Exception:
            self._inited = False
        try:
            enum = _session_manager().GetSessionEnumerator()
            for i in range(enum.GetCount()):
                try:
                    ctrl = enum.GetSession(i)
                    if ctrl.GetState() != SESSION_STATE_ACTIVE:
                        continue
                    vol = ctrl.QueryInterface(ISimpleAudioVolume)
                    if vol.GetMute():
                        continue
                    vol.SetMute(1, None)
                    self._muted.append(vol)
                except Exception:
                    continue
        except Exception:
            self._log("media mute error " + traceback.format_exc().replace("\n", " | "))
        return len(self._muted)

    def restore(self):
        for vol in self._muted:
            try:
                vol.SetMute(0, None)
            except Exception:
                pass
        self._muted = []
        self._release()

    def _release(self):
        self._muted = []
        if self._inited:
            try:
                comtypes.CoUninitialize()
            except Exception:
                pass
            self._inited = False
