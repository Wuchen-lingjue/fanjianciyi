#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.1.1),
    on Fri Nov 14 01:21:47 2025
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import experiment
experiment._license = "non-commercial"
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
prefs.hardware['audioLib'] = 'ptb'
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2025.1.1'
expName = 'untitled'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': f"{randint(0, 999999):06.0f}",
    'session': '001',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = [1710, 1112]
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='/Users/wuchen/Desktop/mask_pr/mask priming_A_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=False,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    if deviceManager.getDevice('startup') is None:
        # initialise startup
        startup = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='startup',
        )
    if deviceManager.getDevice('instraction_1') is None:
        # initialise instraction_1
        instraction_1 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='instraction_1',
        )
    if deviceManager.getDevice('instraction_2') is None:
        # initialise instraction_2
        instraction_2 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='instraction_2',
        )
    if deviceManager.getDevice('instruction_3') is None:
        # initialise instruction_3
        instruction_3 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='instruction_3',
        )
    if deviceManager.getDevice('instraction_4') is None:
        # initialise instraction_4
        instraction_4 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='instraction_4',
        )
    if deviceManager.getDevice('pra_key') is None:
        # initialise pra_key
        pra_key = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='pra_key',
        )
    if deviceManager.getDevice('instraction5key') is None:
        # initialise instraction5key
        instraction5key = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='instraction5key',
        )
    if deviceManager.getDevice('key_resp') is None:
        # initialise key_resp
        key_resp = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='key_resp',
        )
    if deviceManager.getDevice('end_key') is None:
        # initialise end_key
        end_key = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='end_key',
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    maskClock = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "startup_delay" ---
    startup = keyboard.Keyboard(deviceName='startup')
    
    # --- Initialize components for Routine "instraction01" ---
    text = visual.TextStim(win=win, name='text',
        text='在这个实验中\n\n你被要求判断前后出现的两个词（出现在屏幕中央）\n\n是否语义相关。\n\n（请按 “空格键” 继续）',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    instraction_1 = keyboard.Keyboard(deviceName='instraction_1')
    
    # --- Initialize components for Routine "instraction02" ---
    instraction1 = visual.TextStim(win=win, name='instraction1',
        text='\n为此，如果您看到的是语义相关的，请按 F，\n如果不是语义相关的，请按 J。\n\n（请按 “空格键” 继续）',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    instraction_2 = keyboard.Keyboard(deviceName='instraction_2')
    
    # --- Initialize components for Routine "instraction03" ---
    text_2 = visual.TextStim(win=win, name='text_2',
        text='你应该尽可能快速地做出判断\n\n（请按 “空格键” 继续）',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    instruction_3 = keyboard.Keyboard(deviceName='instruction_3')
    
    # --- Initialize components for Routine "instraction04" ---
    text_3 = visual.TextStim(win=win, name='text_3',
        text='如已准备好，请按空格键进行练习。',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    instraction_4 = keyboard.Keyboard(deviceName='instraction_4')
    
    # --- Initialize components for Routine "trialpr" ---
    trial_pr = visual.TextStim(win=win, name='trial_pr',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "maskpr" ---
    mask_pr = visual.TextStim(win=win, name='mask_pr',
        text='####',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "primepr" ---
    prime_pr = visual.TextStim(win=win, name='prime_pr',
        text='',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='RTL',
        depth=0.0);
    
    # --- Initialize components for Routine "targetpr" ---
    target_pra = visual.TextStim(win=win, name='target_pra',
        text='',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    pra_key = keyboard.Keyboard(deviceName='pra_key')
    
    # --- Initialize components for Routine "instraction05" ---
    instraction5 = visual.TextStim(win=win, name='instraction5',
        text='接下来将进入正式测验\n\n如已准备好，请按“空格键”\n\n作答过程中，“F”为相关，“J”为不相关',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    instraction5key = keyboard.Keyboard(deviceName='instraction5key')
    
    # --- Initialize components for Routine "trial" ---
    fixation = visual.TextStim(win=win, name='fixation',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "mask_" ---
    mask_a = visual.TextStim(win=win, name='mask_a',
        text='#####',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    
    # --- Initialize components for Routine "prime_" ---
    prime = visual.TextStim(win=win, name='prime',
        text='',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='RTL',
        depth=0.0);
    
    # --- Initialize components for Routine "target_" ---
    target = visual.TextStim(win=win, name='target',
        text='',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    key_resp = keyboard.Keyboard(deviceName='key_resp')
    
    # --- Initialize components for Routine "instraction06" ---
    text_4 = visual.TextStim(win=win, name='text_4',
        text='测试已完成！\n\n按“空格”键即可退出',
        font='STHeiti',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    end_key = keyboard.Keyboard(deviceName='end_key')
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "startup_delay" ---
    # create an object to store info about Routine startup_delay
    startup_delay = data.Routine(
        name='startup_delay',
        components=[startup],
    )
    startup_delay.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for startup
    startup.keys = []
    startup.rt = []
    _startup_allKeys = []
    # store start times for startup_delay
    startup_delay.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    startup_delay.tStart = globalClock.getTime(format='float')
    startup_delay.status = STARTED
    thisExp.addData('startup_delay.started', startup_delay.tStart)
    startup_delay.maxDuration = None
    # keep track of which components have finished
    startup_delayComponents = startup_delay.components
    for thisComponent in startup_delay.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "startup_delay" ---
    startup_delay.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 5.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *startup* updates
        waitOnFlip = False
        
        # if startup is starting this frame...
        if startup.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
            # keep track of start time/frame for later
            startup.frameNStart = frameN  # exact frame index
            startup.tStart = t  # local t and not account for scr refresh
            startup.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(startup, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'startup.started')
            # update status
            startup.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(startup.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(startup.clearEvents, eventType='keyboard')  # clear events on next screen flip
        
        # if startup is stopping this frame...
        if startup.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > startup.tStartRefresh + 5.0-frameTolerance:
                # keep track of stop time/frame for later
                startup.tStop = t  # not accounting for scr refresh
                startup.tStopRefresh = tThisFlipGlobal  # on global time
                startup.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'startup.stopped')
                # update status
                startup.status = FINISHED
                startup.status = FINISHED
        if startup.status == STARTED and not waitOnFlip:
            theseKeys = startup.getKeys(keyList=["space"], ignoreKeys=["escape"], waitRelease=False)
            _startup_allKeys.extend(theseKeys)
            if len(_startup_allKeys):
                startup.keys = _startup_allKeys[-1].name  # just the last key pressed
                startup.rt = _startup_allKeys[-1].rt
                startup.duration = _startup_allKeys[-1].duration
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=startup_delay,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            startup_delay.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in startup_delay.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "startup_delay" ---
    for thisComponent in startup_delay.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for startup_delay
    startup_delay.tStop = globalClock.getTime(format='float')
    startup_delay.tStopRefresh = tThisFlipGlobal
    thisExp.addData('startup_delay.stopped', startup_delay.tStop)
    # check responses
    if startup.keys in ['', [], None]:  # No response was made
        startup.keys = None
    thisExp.addData('startup.keys',startup.keys)
    if startup.keys != None:  # we had a response
        thisExp.addData('startup.rt', startup.rt)
        thisExp.addData('startup.duration', startup.duration)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if startup_delay.maxDurationReached:
        routineTimer.addTime(-startup_delay.maxDuration)
    elif startup_delay.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-5.000000)
    thisExp.nextEntry()
    
    # --- Prepare to start Routine "instraction01" ---
    # create an object to store info about Routine instraction01
    instraction01 = data.Routine(
        name='instraction01',
        components=[text, instraction_1],
    )
    instraction01.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for instraction_1
    instraction_1.keys = []
    instraction_1.rt = []
    _instraction_1_allKeys = []
    # store start times for instraction01
    instraction01.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instraction01.tStart = globalClock.getTime(format='float')
    instraction01.status = STARTED
    thisExp.addData('instraction01.started', instraction01.tStart)
    instraction01.maxDuration = None
    # keep track of which components have finished
    instraction01Components = instraction01.components
    for thisComponent in instraction01.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instraction01" ---
    instraction01.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text* updates
        
        # if text is starting this frame...
        if text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text.frameNStart = frameN  # exact frame index
            text.tStart = t  # local t and not account for scr refresh
            text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text.started')
            # update status
            text.status = STARTED
            text.setAutoDraw(True)
        
        # if text is active this frame...
        if text.status == STARTED:
            # update params
            pass
        
        # *instraction_1* updates
        waitOnFlip = False
        
        # if instraction_1 is starting this frame...
        if instraction_1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instraction_1.frameNStart = frameN  # exact frame index
            instraction_1.tStart = t  # local t and not account for scr refresh
            instraction_1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instraction_1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instraction_1.started')
            # update status
            instraction_1.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(instraction_1.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(instraction_1.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if instraction_1.status == STARTED and not waitOnFlip:
            theseKeys = instraction_1.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _instraction_1_allKeys.extend(theseKeys)
            if len(_instraction_1_allKeys):
                instraction_1.keys = _instraction_1_allKeys[-1].name  # just the last key pressed
                instraction_1.rt = _instraction_1_allKeys[-1].rt
                instraction_1.duration = _instraction_1_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instraction01,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instraction01.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instraction01.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instraction01" ---
    for thisComponent in instraction01.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instraction01
    instraction01.tStop = globalClock.getTime(format='float')
    instraction01.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instraction01.stopped', instraction01.tStop)
    # check responses
    if instraction_1.keys in ['', [], None]:  # No response was made
        instraction_1.keys = None
    thisExp.addData('instraction_1.keys',instraction_1.keys)
    if instraction_1.keys != None:  # we had a response
        thisExp.addData('instraction_1.rt', instraction_1.rt)
        thisExp.addData('instraction_1.duration', instraction_1.duration)
    thisExp.nextEntry()
    # the Routine "instraction01" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "instraction02" ---
    # create an object to store info about Routine instraction02
    instraction02 = data.Routine(
        name='instraction02',
        components=[instraction1, instraction_2],
    )
    instraction02.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for instraction_2
    instraction_2.keys = []
    instraction_2.rt = []
    _instraction_2_allKeys = []
    # store start times for instraction02
    instraction02.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instraction02.tStart = globalClock.getTime(format='float')
    instraction02.status = STARTED
    thisExp.addData('instraction02.started', instraction02.tStart)
    instraction02.maxDuration = None
    # keep track of which components have finished
    instraction02Components = instraction02.components
    for thisComponent in instraction02.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instraction02" ---
    instraction02.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instraction1* updates
        
        # if instraction1 is starting this frame...
        if instraction1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instraction1.frameNStart = frameN  # exact frame index
            instraction1.tStart = t  # local t and not account for scr refresh
            instraction1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instraction1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instraction1.started')
            # update status
            instraction1.status = STARTED
            instraction1.setAutoDraw(True)
        
        # if instraction1 is active this frame...
        if instraction1.status == STARTED:
            # update params
            pass
        
        # *instraction_2* updates
        waitOnFlip = False
        
        # if instraction_2 is starting this frame...
        if instraction_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instraction_2.frameNStart = frameN  # exact frame index
            instraction_2.tStart = t  # local t and not account for scr refresh
            instraction_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instraction_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instraction_2.started')
            # update status
            instraction_2.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(instraction_2.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(instraction_2.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if instraction_2.status == STARTED and not waitOnFlip:
            theseKeys = instraction_2.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _instraction_2_allKeys.extend(theseKeys)
            if len(_instraction_2_allKeys):
                instraction_2.keys = _instraction_2_allKeys[-1].name  # just the last key pressed
                instraction_2.rt = _instraction_2_allKeys[-1].rt
                instraction_2.duration = _instraction_2_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instraction02,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instraction02.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instraction02.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instraction02" ---
    for thisComponent in instraction02.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instraction02
    instraction02.tStop = globalClock.getTime(format='float')
    instraction02.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instraction02.stopped', instraction02.tStop)
    # check responses
    if instraction_2.keys in ['', [], None]:  # No response was made
        instraction_2.keys = None
    thisExp.addData('instraction_2.keys',instraction_2.keys)
    if instraction_2.keys != None:  # we had a response
        thisExp.addData('instraction_2.rt', instraction_2.rt)
        thisExp.addData('instraction_2.duration', instraction_2.duration)
    thisExp.nextEntry()
    # the Routine "instraction02" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "instraction03" ---
    # create an object to store info about Routine instraction03
    instraction03 = data.Routine(
        name='instraction03',
        components=[text_2, instruction_3],
    )
    instraction03.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for instruction_3
    instruction_3.keys = []
    instruction_3.rt = []
    _instruction_3_allKeys = []
    # store start times for instraction03
    instraction03.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instraction03.tStart = globalClock.getTime(format='float')
    instraction03.status = STARTED
    thisExp.addData('instraction03.started', instraction03.tStart)
    instraction03.maxDuration = None
    # keep track of which components have finished
    instraction03Components = instraction03.components
    for thisComponent in instraction03.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instraction03" ---
    instraction03.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_2* updates
        
        # if text_2 is starting this frame...
        if text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_2.frameNStart = frameN  # exact frame index
            text_2.tStart = t  # local t and not account for scr refresh
            text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_2.started')
            # update status
            text_2.status = STARTED
            text_2.setAutoDraw(True)
        
        # if text_2 is active this frame...
        if text_2.status == STARTED:
            # update params
            pass
        
        # *instruction_3* updates
        waitOnFlip = False
        
        # if instruction_3 is starting this frame...
        if instruction_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_3.frameNStart = frameN  # exact frame index
            instruction_3.tStart = t  # local t and not account for scr refresh
            instruction_3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_3, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_3.started')
            # update status
            instruction_3.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(instruction_3.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(instruction_3.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if instruction_3.status == STARTED and not waitOnFlip:
            theseKeys = instruction_3.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _instruction_3_allKeys.extend(theseKeys)
            if len(_instruction_3_allKeys):
                instruction_3.keys = _instruction_3_allKeys[-1].name  # just the last key pressed
                instruction_3.rt = _instruction_3_allKeys[-1].rt
                instruction_3.duration = _instruction_3_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instraction03,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instraction03.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instraction03.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instraction03" ---
    for thisComponent in instraction03.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instraction03
    instraction03.tStop = globalClock.getTime(format='float')
    instraction03.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instraction03.stopped', instraction03.tStop)
    # check responses
    if instruction_3.keys in ['', [], None]:  # No response was made
        instruction_3.keys = None
    thisExp.addData('instruction_3.keys',instruction_3.keys)
    if instruction_3.keys != None:  # we had a response
        thisExp.addData('instruction_3.rt', instruction_3.rt)
        thisExp.addData('instruction_3.duration', instruction_3.duration)
    thisExp.nextEntry()
    # the Routine "instraction03" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "instraction04" ---
    # create an object to store info about Routine instraction04
    instraction04 = data.Routine(
        name='instraction04',
        components=[text_3, instraction_4],
    )
    instraction04.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for instraction_4
    instraction_4.keys = []
    instraction_4.rt = []
    _instraction_4_allKeys = []
    # store start times for instraction04
    instraction04.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instraction04.tStart = globalClock.getTime(format='float')
    instraction04.status = STARTED
    thisExp.addData('instraction04.started', instraction04.tStart)
    instraction04.maxDuration = None
    # keep track of which components have finished
    instraction04Components = instraction04.components
    for thisComponent in instraction04.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instraction04" ---
    instraction04.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_3* updates
        
        # if text_3 is starting this frame...
        if text_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_3.frameNStart = frameN  # exact frame index
            text_3.tStart = t  # local t and not account for scr refresh
            text_3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_3, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_3.started')
            # update status
            text_3.status = STARTED
            text_3.setAutoDraw(True)
        
        # if text_3 is active this frame...
        if text_3.status == STARTED:
            # update params
            pass
        
        # *instraction_4* updates
        waitOnFlip = False
        
        # if instraction_4 is starting this frame...
        if instraction_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instraction_4.frameNStart = frameN  # exact frame index
            instraction_4.tStart = t  # local t and not account for scr refresh
            instraction_4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instraction_4, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instraction_4.started')
            # update status
            instraction_4.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(instraction_4.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(instraction_4.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if instraction_4.status == STARTED and not waitOnFlip:
            theseKeys = instraction_4.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _instraction_4_allKeys.extend(theseKeys)
            if len(_instraction_4_allKeys):
                instraction_4.keys = _instraction_4_allKeys[-1].name  # just the last key pressed
                instraction_4.rt = _instraction_4_allKeys[-1].rt
                instraction_4.duration = _instraction_4_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instraction04,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instraction04.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instraction04.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instraction04" ---
    for thisComponent in instraction04.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instraction04
    instraction04.tStop = globalClock.getTime(format='float')
    instraction04.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instraction04.stopped', instraction04.tStop)
    # check responses
    if instraction_4.keys in ['', [], None]:  # No response was made
        instraction_4.keys = None
    thisExp.addData('instraction_4.keys',instraction_4.keys)
    if instraction_4.keys != None:  # we had a response
        thisExp.addData('instraction_4.rt', instraction_4.rt)
        thisExp.addData('instraction_4.duration', instraction_4.duration)
    thisExp.nextEntry()
    # the Routine "instraction04" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_2 = data.TrialHandler2(
        name='trials_2',
        nReps=1.0, 
        method='fullRandom', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('practice.csv'), 
        seed=None, 
    )
    thisExp.addLoop(trials_2)  # add the loop to the experiment
    thisTrial_2 = trials_2.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
    if thisTrial_2 != None:
        for paramName in thisTrial_2:
            globals()[paramName] = thisTrial_2[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial_2 in trials_2:
        trials_2.status = STARTED
        if hasattr(thisTrial_2, 'status'):
            thisTrial_2.status = STARTED
        currentLoop = trials_2
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial_2.rgb)
        if thisTrial_2 != None:
            for paramName in thisTrial_2:
                globals()[paramName] = thisTrial_2[paramName]
        
        # --- Prepare to start Routine "trialpr" ---
        # create an object to store info about Routine trialpr
        trialpr = data.Routine(
            name='trialpr',
            components=[trial_pr],
        )
        trialpr.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for trialpr
        trialpr.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        trialpr.tStart = globalClock.getTime(format='float')
        trialpr.status = STARTED
        thisExp.addData('trialpr.started', trialpr.tStart)
        trialpr.maxDuration = None
        # keep track of which components have finished
        trialprComponents = trialpr.components
        for thisComponent in trialpr.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "trialpr" ---
        trialpr.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.5:
            # if trial has changed, end Routine now
            if hasattr(thisTrial_2, 'status') and thisTrial_2.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *trial_pr* updates
            
            # if trial_pr is starting this frame...
            if trial_pr.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                trial_pr.frameNStart = frameN  # exact frame index
                trial_pr.tStart = t  # local t and not account for scr refresh
                trial_pr.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(trial_pr, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'trial_pr.started')
                # update status
                trial_pr.status = STARTED
                trial_pr.setAutoDraw(True)
            
            # if trial_pr is active this frame...
            if trial_pr.status == STARTED:
                # update params
                pass
            
            # if trial_pr is stopping this frame...
            if trial_pr.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > trial_pr.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    trial_pr.tStop = t  # not accounting for scr refresh
                    trial_pr.tStopRefresh = tThisFlipGlobal  # on global time
                    trial_pr.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'trial_pr.stopped')
                    # update status
                    trial_pr.status = FINISHED
                    trial_pr.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=trialpr,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                trialpr.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in trialpr.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "trialpr" ---
        for thisComponent in trialpr.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for trialpr
        trialpr.tStop = globalClock.getTime(format='float')
        trialpr.tStopRefresh = tThisFlipGlobal
        thisExp.addData('trialpr.stopped', trialpr.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if trialpr.maxDurationReached:
            routineTimer.addTime(-trialpr.maxDuration)
        elif trialpr.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.500000)
        
        # --- Prepare to start Routine "maskpr" ---
        # create an object to store info about Routine maskpr
        maskpr = data.Routine(
            name='maskpr',
            components=[mask_pr],
        )
        maskpr.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for maskpr
        maskpr.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        maskpr.tStart = globalClock.getTime(format='float')
        maskpr.status = STARTED
        thisExp.addData('maskpr.started', maskpr.tStart)
        maskpr.maxDuration = None
        # keep track of which components have finished
        maskprComponents = maskpr.components
        for thisComponent in maskpr.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "maskpr" ---
        maskpr.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.4:
            # if trial has changed, end Routine now
            if hasattr(thisTrial_2, 'status') and thisTrial_2.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *mask_pr* updates
            
            # if mask_pr is starting this frame...
            if mask_pr.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                mask_pr.frameNStart = frameN  # exact frame index
                mask_pr.tStart = t  # local t and not account for scr refresh
                mask_pr.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(mask_pr, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'mask_pr.started')
                # update status
                mask_pr.status = STARTED
                mask_pr.setAutoDraw(True)
            
            # if mask_pr is active this frame...
            if mask_pr.status == STARTED:
                # update params
                pass
            
            # if mask_pr is stopping this frame...
            if mask_pr.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > mask_pr.tStartRefresh + 0.4-frameTolerance:
                    # keep track of stop time/frame for later
                    mask_pr.tStop = t  # not accounting for scr refresh
                    mask_pr.tStopRefresh = tThisFlipGlobal  # on global time
                    mask_pr.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'mask_pr.stopped')
                    # update status
                    mask_pr.status = FINISHED
                    mask_pr.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=maskpr,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                maskpr.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in maskpr.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "maskpr" ---
        for thisComponent in maskpr.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for maskpr
        maskpr.tStop = globalClock.getTime(format='float')
        maskpr.tStopRefresh = tThisFlipGlobal
        thisExp.addData('maskpr.stopped', maskpr.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if maskpr.maxDurationReached:
            routineTimer.addTime(-maskpr.maxDuration)
        elif maskpr.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.400000)
        
        # --- Prepare to start Routine "primepr" ---
        # create an object to store info about Routine primepr
        primepr = data.Routine(
            name='primepr',
            components=[prime_pr],
        )
        primepr.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        prime_pr.setText(primeword_pr )
        # store start times for primepr
        primepr.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        primepr.tStart = globalClock.getTime(format='float')
        primepr.status = STARTED
        thisExp.addData('primepr.started', primepr.tStart)
        primepr.maxDuration = None
        # keep track of which components have finished
        primeprComponents = primepr.components
        for thisComponent in primepr.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "primepr" ---
        primepr.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.21000000000000002:
            # if trial has changed, end Routine now
            if hasattr(thisTrial_2, 'status') and thisTrial_2.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *prime_pr* updates
            
            # if prime_pr is starting this frame...
            if prime_pr.status == NOT_STARTED and tThisFlip >= 0.01-frameTolerance:
                # keep track of start time/frame for later
                prime_pr.frameNStart = frameN  # exact frame index
                prime_pr.tStart = t  # local t and not account for scr refresh
                prime_pr.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prime_pr, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'prime_pr.started')
                # update status
                prime_pr.status = STARTED
                prime_pr.setAutoDraw(True)
            
            # if prime_pr is active this frame...
            if prime_pr.status == STARTED:
                # update params
                pass
            
            # if prime_pr is stopping this frame...
            if prime_pr.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > prime_pr.tStartRefresh + 0.2-frameTolerance:
                    # keep track of stop time/frame for later
                    prime_pr.tStop = t  # not accounting for scr refresh
                    prime_pr.tStopRefresh = tThisFlipGlobal  # on global time
                    prime_pr.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'prime_pr.stopped')
                    # update status
                    prime_pr.status = FINISHED
                    prime_pr.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=primepr,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                primepr.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in primepr.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "primepr" ---
        for thisComponent in primepr.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for primepr
        primepr.tStop = globalClock.getTime(format='float')
        primepr.tStopRefresh = tThisFlipGlobal
        thisExp.addData('primepr.stopped', primepr.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if primepr.maxDurationReached:
            routineTimer.addTime(-primepr.maxDuration)
        elif primepr.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.210000)
        
        # --- Prepare to start Routine "targetpr" ---
        # create an object to store info about Routine targetpr
        targetpr = data.Routine(
            name='targetpr',
            components=[target_pra, pra_key],
        )
        targetpr.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        target_pra.setText(targetword_pr )
        # create starting attributes for pra_key
        pra_key.keys = []
        pra_key.rt = []
        _pra_key_allKeys = []
        # store start times for targetpr
        targetpr.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        targetpr.tStart = globalClock.getTime(format='float')
        targetpr.status = STARTED
        thisExp.addData('targetpr.started', targetpr.tStart)
        targetpr.maxDuration = None
        # keep track of which components have finished
        targetprComponents = targetpr.components
        for thisComponent in targetpr.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "targetpr" ---
        targetpr.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisTrial_2, 'status') and thisTrial_2.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *target_pra* updates
            
            # if target_pra is starting this frame...
            if target_pra.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                target_pra.frameNStart = frameN  # exact frame index
                target_pra.tStart = t  # local t and not account for scr refresh
                target_pra.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(target_pra, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'target_pra.started')
                # update status
                target_pra.status = STARTED
                target_pra.setAutoDraw(True)
            
            # if target_pra is active this frame...
            if target_pra.status == STARTED:
                # update params
                pass
            
            # if target_pra is stopping this frame...
            if target_pra.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > target_pra.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    target_pra.tStop = t  # not accounting for scr refresh
                    target_pra.tStopRefresh = tThisFlipGlobal  # on global time
                    target_pra.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'target_pra.stopped')
                    # update status
                    target_pra.status = FINISHED
                    target_pra.setAutoDraw(False)
            
            # *pra_key* updates
            waitOnFlip = False
            
            # if pra_key is starting this frame...
            if pra_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                pra_key.frameNStart = frameN  # exact frame index
                pra_key.tStart = t  # local t and not account for scr refresh
                pra_key.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pra_key, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'pra_key.started')
                # update status
                pra_key.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(pra_key.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(pra_key.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if pra_key.status == STARTED and not waitOnFlip:
                theseKeys = pra_key.getKeys(keyList=['f','j'], ignoreKeys=["escape"], waitRelease=False)
                _pra_key_allKeys.extend(theseKeys)
                if len(_pra_key_allKeys):
                    pra_key.keys = _pra_key_allKeys[-1].name  # just the last key pressed
                    pra_key.rt = _pra_key_allKeys[-1].rt
                    pra_key.duration = _pra_key_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=targetpr,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                targetpr.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in targetpr.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "targetpr" ---
        for thisComponent in targetpr.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for targetpr
        targetpr.tStop = globalClock.getTime(format='float')
        targetpr.tStopRefresh = tThisFlipGlobal
        thisExp.addData('targetpr.stopped', targetpr.tStop)
        # check responses
        if pra_key.keys in ['', [], None]:  # No response was made
            pra_key.keys = None
        trials_2.addData('pra_key.keys',pra_key.keys)
        if pra_key.keys != None:  # we had a response
            trials_2.addData('pra_key.rt', pra_key.rt)
            trials_2.addData('pra_key.duration', pra_key.duration)
        # the Routine "targetpr" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisTrial_2 as finished
        if hasattr(thisTrial_2, 'status'):
            thisTrial_2.status = FINISHED
        # if awaiting a pause, pause now
        if trials_2.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_2.status = STARTED
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'trials_2'
    trials_2.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "instraction05" ---
    # create an object to store info about Routine instraction05
    instraction05 = data.Routine(
        name='instraction05',
        components=[instraction5, instraction5key],
    )
    instraction05.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for instraction5key
    instraction5key.keys = []
    instraction5key.rt = []
    _instraction5key_allKeys = []
    # store start times for instraction05
    instraction05.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instraction05.tStart = globalClock.getTime(format='float')
    instraction05.status = STARTED
    thisExp.addData('instraction05.started', instraction05.tStart)
    instraction05.maxDuration = None
    # keep track of which components have finished
    instraction05Components = instraction05.components
    for thisComponent in instraction05.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instraction05" ---
    instraction05.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instraction5* updates
        
        # if instraction5 is starting this frame...
        if instraction5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instraction5.frameNStart = frameN  # exact frame index
            instraction5.tStart = t  # local t and not account for scr refresh
            instraction5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instraction5, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instraction5.started')
            # update status
            instraction5.status = STARTED
            instraction5.setAutoDraw(True)
        
        # if instraction5 is active this frame...
        if instraction5.status == STARTED:
            # update params
            pass
        
        # *instraction5key* updates
        waitOnFlip = False
        
        # if instraction5key is starting this frame...
        if instraction5key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instraction5key.frameNStart = frameN  # exact frame index
            instraction5key.tStart = t  # local t and not account for scr refresh
            instraction5key.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instraction5key, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instraction5key.started')
            # update status
            instraction5key.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(instraction5key.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(instraction5key.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if instraction5key.status == STARTED and not waitOnFlip:
            theseKeys = instraction5key.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _instraction5key_allKeys.extend(theseKeys)
            if len(_instraction5key_allKeys):
                instraction5key.keys = _instraction5key_allKeys[-1].name  # just the last key pressed
                instraction5key.rt = _instraction5key_allKeys[-1].rt
                instraction5key.duration = _instraction5key_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instraction05,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instraction05.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instraction05.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instraction05" ---
    for thisComponent in instraction05.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instraction05
    instraction05.tStop = globalClock.getTime(format='float')
    instraction05.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instraction05.stopped', instraction05.tStop)
    # check responses
    if instraction5key.keys in ['', [], None]:  # No response was made
        instraction5key.keys = None
    thisExp.addData('instraction5key.keys',instraction5key.keys)
    if instraction5key.keys != None:  # we had a response
        thisExp.addData('instraction5key.rt', instraction5key.rt)
        thisExp.addData('instraction5key.duration', instraction5key.duration)
    thisExp.nextEntry()
    # the Routine "instraction05" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials = data.TrialHandler2(
        name='trials',
        nReps=1.0, 
        method='fullRandom', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('test_a.csv'), 
        seed=None, 
    )
    thisExp.addLoop(trials)  # add the loop to the experiment
    thisTrial = trials.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
    if thisTrial != None:
        for paramName in thisTrial:
            globals()[paramName] = thisTrial[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrial in trials:
        trials.status = STARTED
        if hasattr(thisTrial, 'status'):
            thisTrial.status = STARTED
        currentLoop = trials
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrial.rgb)
        if thisTrial != None:
            for paramName in thisTrial:
                globals()[paramName] = thisTrial[paramName]
        
        # --- Prepare to start Routine "trial" ---
        # create an object to store info about Routine trial
        trial = data.Routine(
            name='trial',
            components=[fixation],
        )
        trial.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # store start times for trial
        trial.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        trial.tStart = globalClock.getTime(format='float')
        trial.status = STARTED
        thisExp.addData('trial.started', trial.tStart)
        trial.maxDuration = None
        # keep track of which components have finished
        trialComponents = trial.components
        for thisComponent in trial.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "trial" ---
        trial.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.5:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *fixation* updates
            
            # if fixation is starting this frame...
            if fixation.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fixation.frameNStart = frameN  # exact frame index
                fixation.tStart = t  # local t and not account for scr refresh
                fixation.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fixation, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fixation.started')
                # update status
                fixation.status = STARTED
                fixation.setAutoDraw(True)
            
            # if fixation is active this frame...
            if fixation.status == STARTED:
                # update params
                pass
            
            # if fixation is stopping this frame...
            if fixation.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fixation.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    fixation.tStop = t  # not accounting for scr refresh
                    fixation.tStopRefresh = tThisFlipGlobal  # on global time
                    fixation.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fixation.stopped')
                    # update status
                    fixation.status = FINISHED
                    fixation.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=trial,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                trial.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in trial.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "trial" ---
        for thisComponent in trial.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for trial
        trial.tStop = globalClock.getTime(format='float')
        trial.tStopRefresh = tThisFlipGlobal
        thisExp.addData('trial.stopped', trial.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if trial.maxDurationReached:
            routineTimer.addTime(-trial.maxDuration)
        elif trial.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.500000)
        
        # --- Prepare to start Routine "mask_" ---
        # create an object to store info about Routine mask_
        mask_ = data.Routine(
            name='mask_',
            components=[mask_a],
        )
        mask_.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from code
        # ✅ 在 "Each Frame" 中直接使用
        if t > 0.5:  # 注意：这里写 t，不是 $t
            mask.setOpacity(0.5)
        
        # store start times for mask_
        mask_.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        mask_.tStart = globalClock.getTime(format='float')
        mask_.status = STARTED
        thisExp.addData('mask_.started', mask_.tStart)
        mask_.maxDuration = None
        # skip Routine mask_ if its 'Skip if' condition is True
        mask_.skipped = continueRoutine and not (0.6)
        continueRoutine = mask_.skipped
        # keep track of which components have finished
        mask_Components = mask_.components
        for thisComponent in mask_.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "mask_" ---
        mask_.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.5:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *mask_a* updates
            
            # if mask_a is starting this frame...
            if mask_a.status == NOT_STARTED and tThisFlip >= 0.1-frameTolerance:
                # keep track of start time/frame for later
                mask_a.frameNStart = frameN  # exact frame index
                mask_a.tStart = t  # local t and not account for scr refresh
                mask_a.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(mask_a, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'mask_a.started')
                # update status
                mask_a.status = STARTED
                mask_a.setAutoDraw(True)
            
            # if mask_a is active this frame...
            if mask_a.status == STARTED:
                # update params
                pass
            
            # if mask_a is stopping this frame...
            if mask_a.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > mask_a.tStartRefresh + 0.4-frameTolerance:
                    # keep track of stop time/frame for later
                    mask_a.tStop = t  # not accounting for scr refresh
                    mask_a.tStopRefresh = tThisFlipGlobal  # on global time
                    mask_a.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'mask_a.stopped')
                    # update status
                    mask_a.status = FINISHED
                    mask_a.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=mask_,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                mask_.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in mask_.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "mask_" ---
        for thisComponent in mask_.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for mask_
        mask_.tStop = globalClock.getTime(format='float')
        mask_.tStopRefresh = tThisFlipGlobal
        thisExp.addData('mask_.stopped', mask_.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if mask_.maxDurationReached:
            routineTimer.addTime(-mask_.maxDuration)
        elif mask_.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.500000)
        
        # --- Prepare to start Routine "prime_" ---
        # create an object to store info about Routine prime_
        prime_ = data.Routine(
            name='prime_',
            components=[prime],
        )
        prime_.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        prime.setText(primeword_a
        )
        # store start times for prime_
        prime_.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        prime_.tStart = globalClock.getTime(format='float')
        prime_.status = STARTED
        thisExp.addData('prime_.started', prime_.tStart)
        prime_.maxDuration = None
        # keep track of which components have finished
        prime_Components = prime_.components
        for thisComponent in prime_.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "prime_" ---
        prime_.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 0.2:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *prime* updates
            
            # if prime is starting this frame...
            if prime.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                prime.frameNStart = frameN  # exact frame index
                prime.tStart = t  # local t and not account for scr refresh
                prime.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prime, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'prime.started')
                # update status
                prime.status = STARTED
                prime.setAutoDraw(True)
            
            # if prime is active this frame...
            if prime.status == STARTED:
                # update params
                pass
            
            # if prime is stopping this frame...
            if prime.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > prime.tStartRefresh + 0.2-frameTolerance:
                    # keep track of stop time/frame for later
                    prime.tStop = t  # not accounting for scr refresh
                    prime.tStopRefresh = tThisFlipGlobal  # on global time
                    prime.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'prime.stopped')
                    # update status
                    prime.status = FINISHED
                    prime.setAutoDraw(False)
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=prime_,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                prime_.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in prime_.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "prime_" ---
        for thisComponent in prime_.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for prime_
        prime_.tStop = globalClock.getTime(format='float')
        prime_.tStopRefresh = tThisFlipGlobal
        thisExp.addData('prime_.stopped', prime_.tStop)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if prime_.maxDurationReached:
            routineTimer.addTime(-prime_.maxDuration)
        elif prime_.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-0.200000)
        
        # --- Prepare to start Routine "target_" ---
        # create an object to store info about Routine target_
        target_ = data.Routine(
            name='target_',
            components=[target, key_resp],
        )
        target_.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        target.setText(targetword_a
        
        )
        # create starting attributes for key_resp
        key_resp.keys = []
        key_resp.rt = []
        _key_resp_allKeys = []
        # store start times for target_
        target_.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        target_.tStart = globalClock.getTime(format='float')
        target_.status = STARTED
        thisExp.addData('target_.started', target_.tStart)
        target_.maxDuration = None
        # keep track of which components have finished
        target_Components = target_.components
        for thisComponent in target_.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "target_" ---
        target_.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisTrial, 'status') and thisTrial.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *target* updates
            
            # if target is starting this frame...
            if target.status == NOT_STARTED and tThisFlip >= 0.01-frameTolerance:
                # keep track of start time/frame for later
                target.frameNStart = frameN  # exact frame index
                target.tStart = t  # local t and not account for scr refresh
                target.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(target, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'target.started')
                # update status
                target.status = STARTED
                target.setAutoDraw(True)
            
            # if target is active this frame...
            if target.status == STARTED:
                # update params
                pass
            
            # if target is stopping this frame...
            if target.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > target.tStartRefresh + 0.5-frameTolerance:
                    # keep track of stop time/frame for later
                    target.tStop = t  # not accounting for scr refresh
                    target.tStopRefresh = tThisFlipGlobal  # on global time
                    target.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'target.stopped')
                    # update status
                    target.status = FINISHED
                    target.setAutoDraw(False)
            
            # *key_resp* updates
            waitOnFlip = False
            
            # if key_resp is starting this frame...
            if key_resp.status == NOT_STARTED and tThisFlip >= 0-frameTolerance:
                # keep track of start time/frame for later
                key_resp.frameNStart = frameN  # exact frame index
                key_resp.tStart = t  # local t and not account for scr refresh
                key_resp.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp.started')
                # update status
                key_resp.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if key_resp.status == STARTED and not waitOnFlip:
                theseKeys = key_resp.getKeys(keyList=['f','j'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_allKeys.extend(theseKeys)
                if len(_key_resp_allKeys):
                    key_resp.keys = _key_resp_allKeys[-1].name  # just the last key pressed
                    key_resp.rt = _key_resp_allKeys[-1].rt
                    key_resp.duration = _key_resp_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=target_,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                target_.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in target_.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "target_" ---
        for thisComponent in target_.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for target_
        target_.tStop = globalClock.getTime(format='float')
        target_.tStopRefresh = tThisFlipGlobal
        thisExp.addData('target_.stopped', target_.tStop)
        # check responses
        if key_resp.keys in ['', [], None]:  # No response was made
            key_resp.keys = None
        trials.addData('key_resp.keys',key_resp.keys)
        if key_resp.keys != None:  # we had a response
            trials.addData('key_resp.rt', key_resp.rt)
            trials.addData('key_resp.duration', key_resp.duration)
        # the Routine "target_" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisTrial as finished
        if hasattr(thisTrial, 'status'):
            thisTrial.status = FINISHED
        # if awaiting a pause, pause now
        if trials.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials.status = STARTED
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'trials'
    trials.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "instraction06" ---
    # create an object to store info about Routine instraction06
    instraction06 = data.Routine(
        name='instraction06',
        components=[text_4, end_key],
    )
    instraction06.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for end_key
    end_key.keys = []
    end_key.rt = []
    _end_key_allKeys = []
    # store start times for instraction06
    instraction06.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instraction06.tStart = globalClock.getTime(format='float')
    instraction06.status = STARTED
    thisExp.addData('instraction06.started', instraction06.tStart)
    instraction06.maxDuration = None
    # keep track of which components have finished
    instraction06Components = instraction06.components
    for thisComponent in instraction06.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instraction06" ---
    instraction06.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *text_4* updates
        
        # if text_4 is starting this frame...
        if text_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_4.frameNStart = frameN  # exact frame index
            text_4.tStart = t  # local t and not account for scr refresh
            text_4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_4, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_4.started')
            # update status
            text_4.status = STARTED
            text_4.setAutoDraw(True)
        
        # if text_4 is active this frame...
        if text_4.status == STARTED:
            # update params
            pass
        
        # *end_key* updates
        waitOnFlip = False
        
        # if end_key is starting this frame...
        if end_key.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            end_key.frameNStart = frameN  # exact frame index
            end_key.tStart = t  # local t and not account for scr refresh
            end_key.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(end_key, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'end_key.started')
            # update status
            end_key.status = STARTED
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(end_key.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(end_key.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if end_key.status == STARTED and not waitOnFlip:
            theseKeys = end_key.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _end_key_allKeys.extend(theseKeys)
            if len(_end_key_allKeys):
                end_key.keys = _end_key_allKeys[-1].name  # just the last key pressed
                end_key.rt = _end_key_allKeys[-1].rt
                end_key.duration = _end_key_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instraction06,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instraction06.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instraction06.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instraction06" ---
    for thisComponent in instraction06.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instraction06
    instraction06.tStop = globalClock.getTime(format='float')
    instraction06.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instraction06.stopped', instraction06.tStop)
    # check responses
    if end_key.keys in ['', [], None]:  # No response was made
        end_key.keys = None
    thisExp.addData('end_key.keys',end_key.keys)
    if end_key.keys != None:  # we had a response
        thisExp.addData('end_key.rt', end_key.rt)
        thisExp.addData('end_key.duration', end_key.duration)
    thisExp.nextEntry()
    # the Routine "instraction06" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
