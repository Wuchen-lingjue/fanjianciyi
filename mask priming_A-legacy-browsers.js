/***************** 
 * Untitled *
 *****************/


// store info about the experiment session:
let expName = 'untitled';  // from the Builder filename that created this script
let expInfo = {
    'participant': `${util.pad(Number.parseFloat(util.randint(0, 999999)).toFixed(0), 6)}`,
    'session': '001',
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'
// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: true,
  color: new util.Color([0,0,0]),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(startup_delayRoutineBegin());
flowScheduler.add(startup_delayRoutineEachFrame());
flowScheduler.add(startup_delayRoutineEnd());
flowScheduler.add(instraction01RoutineBegin());
flowScheduler.add(instraction01RoutineEachFrame());
flowScheduler.add(instraction01RoutineEnd());
flowScheduler.add(instraction02RoutineBegin());
flowScheduler.add(instraction02RoutineEachFrame());
flowScheduler.add(instraction02RoutineEnd());
flowScheduler.add(instraction03RoutineBegin());
flowScheduler.add(instraction03RoutineEachFrame());
flowScheduler.add(instraction03RoutineEnd());
flowScheduler.add(instraction04RoutineBegin());
flowScheduler.add(instraction04RoutineEachFrame());
flowScheduler.add(instraction04RoutineEnd());
const trials_2LoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(trials_2LoopBegin(trials_2LoopScheduler));
flowScheduler.add(trials_2LoopScheduler);
flowScheduler.add(trials_2LoopEnd);





flowScheduler.add(instraction05RoutineBegin());
flowScheduler.add(instraction05RoutineEachFrame());
flowScheduler.add(instraction05RoutineEnd());
const trialsLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(trialsLoopBegin(trialsLoopScheduler));
flowScheduler.add(trialsLoopScheduler);
flowScheduler.add(trialsLoopEnd);





flowScheduler.add(instraction06RoutineBegin());
flowScheduler.add(instraction06RoutineEachFrame());
flowScheduler.add(instraction06RoutineEnd());
flowScheduler.add(quitPsychoJS, 'Thank you for your patience.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // resources:
    {'name': 'practice.csv', 'path': 'practice.csv'},
    {'name': 'test_a.csv', 'path': 'test_a.csv'},
  ]
});

psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.INFO);


var currentLoop;
var frameDur;
async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2025.1.1';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + `data/${expInfo["participant"]}_${expName}_${expInfo["date"]}`);
  psychoJS.experiment.field_separator = '\t';


  return Scheduler.Event.NEXT;
}


var startup_delayClock;
var startup;
var instraction01Clock;
var text;
var instraction_1;
var instraction02Clock;
var instraction1;
var instraction_2;
var instraction03Clock;
var text_2;
var instruction_3;
var instraction04Clock;
var text_3;
var instraction_4;
var trialprClock;
var trial_pr;
var maskprClock;
var mask_pr;
var primeprClock;
var prime_pr;
var targetprClock;
var target_pra;
var pra_key;
var instraction05Clock;
var instraction5;
var instraction5key;
var trialClock;
var fixation;
var mask_Clock;
var mask_a;
var prime_Clock;
var prime;
var target_Clock;
var target;
var key_resp;
var instraction06Clock;
var text_4;
var end_key;
var globalClock;
var routineTimer;
async function experimentInit() {
  // Initialize components for Routine "startup_delay"
  startup_delayClock = new util.Clock();
  startup = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "instraction01"
  instraction01Clock = new util.Clock();
  text = new visual.TextStim({
    win: psychoJS.window,
    name: 'text',
    text: '在这个实验中\n\n你被要求判断前后出现的两个词（出现在屏幕中央）\n\n是否语义相关。\n\n（请按 “空格键” 继续）',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  instraction_1 = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "instraction02"
  instraction02Clock = new util.Clock();
  instraction1 = new visual.TextStim({
    win: psychoJS.window,
    name: 'instraction1',
    text: '\n为此，如果您看到的是语义相关的，请按 F，\n如果不是语义相关的，请按 J。\n\n（请按 “空格键” 继续）',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  instraction_2 = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "instraction03"
  instraction03Clock = new util.Clock();
  text_2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_2',
    text: '你应该尽可能快速地做出判断\n\n（请按 “空格键” 继续）',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  instruction_3 = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "instraction04"
  instraction04Clock = new util.Clock();
  text_3 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_3',
    text: '如已准备好，请按空格键进行练习。',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  instraction_4 = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "trialpr"
  trialprClock = new util.Clock();
  trial_pr = new visual.TextStim({
    win: psychoJS.window,
    name: 'trial_pr',
    text: '+',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "maskpr"
  maskprClock = new util.Clock();
  mask_pr = new visual.TextStim({
    win: psychoJS.window,
    name: 'mask_pr',
    text: '####',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "primepr"
  primeprClock = new util.Clock();
  prime_pr = new visual.TextStim({
    win: psychoJS.window,
    name: 'prime_pr',
    text: '',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'RTL',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "targetpr"
  targetprClock = new util.Clock();
  target_pra = new visual.TextStim({
    win: psychoJS.window,
    name: 'target_pra',
    text: '',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  pra_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "instraction05"
  instraction05Clock = new util.Clock();
  instraction5 = new visual.TextStim({
    win: psychoJS.window,
    name: 'instraction5',
    text: '接下来将进入正式测验\n\n如已准备好，请按“空格键”\n\n作答过程中，“F”为相关，“J”为不相关',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  instraction5key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "trial"
  trialClock = new util.Clock();
  fixation = new visual.TextStim({
    win: psychoJS.window,
    name: 'fixation',
    text: '+',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "mask_"
  mask_Clock = new util.Clock();
  mask_a = new visual.TextStim({
    win: psychoJS.window,
    name: 'mask_a',
    text: '#####',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "prime_"
  prime_Clock = new util.Clock();
  prime = new visual.TextStim({
    win: psychoJS.window,
    name: 'prime',
    text: '',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'RTL',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  // Initialize components for Routine "target_"
  target_Clock = new util.Clock();
  target = new visual.TextStim({
    win: psychoJS.window,
    name: 'target',
    text: '',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  key_resp = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "instraction06"
  instraction06Clock = new util.Clock();
  text_4 = new visual.TextStim({
    win: psychoJS.window,
    name: 'text_4',
    text: '测试已完成！\n\n按“空格”键即可退出',
    font: 'STHeiti',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  end_key = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}


var t;
var frameN;
var continueRoutine;
var routineForceEnded;
var startup_delayMaxDurationReached;
var _startup_allKeys;
var startup_delayMaxDuration;
var startup_delayComponents;
function startup_delayRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'startup_delay' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    startup_delayClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    startup_delayMaxDurationReached = false;
    // update component parameters for each repeat
    startup.keys = undefined;
    startup.rt = undefined;
    _startup_allKeys = [];
    psychoJS.experiment.addData('startup_delay.started', globalClock.getTime());
    startup_delayMaxDuration = null
    // keep track of which components have finished
    startup_delayComponents = [];
    startup_delayComponents.push(startup);
    
    startup_delayComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


var frameRemains;
function startup_delayRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'startup_delay' ---
    // get current time
    t = startup_delayClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *startup* updates
    if (t >= 0 && startup.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      startup.tStart = t;  // (not accounting for frame time here)
      startup.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      psychoJS.window.callOnFlip(function() { startup.clock.reset(); });  // t=0 on next screen flip
      psychoJS.window.callOnFlip(function() { startup.start(); }); // start on screen flip
      psychoJS.window.callOnFlip(function() { startup.clearEvents(); });
    }
    frameRemains = 0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (startup.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      startup.tStop = t;  // not accounting for scr refresh
      startup.frameNStop = frameN;  // exact frame index
      // update status
      startup.status = PsychoJS.Status.FINISHED;
      frameRemains = 0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (startup.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        startup.tStop = t;  // not accounting for scr refresh
        startup.frameNStop = frameN;  // exact frame index
        // update status
        startup.status = PsychoJS.Status.FINISHED;
        startup.status = PsychoJS.Status.FINISHED;
          }
        
      }
      
      // if startup is active this frame...
      if (startup.status === PsychoJS.Status.STARTED) {
        let theseKeys = startup.getKeys({keyList: "space", waitRelease: false});
        _startup_allKeys = _startup_allKeys.concat(theseKeys);
        if (_startup_allKeys.length > 0) {
          startup.keys = _startup_allKeys[_startup_allKeys.length - 1].name;  // just the last key pressed
          startup.rt = _startup_allKeys[_startup_allKeys.length - 1].rt;
          startup.duration = _startup_allKeys[_startup_allKeys.length - 1].duration;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      startup_delayComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function startup_delayRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'startup_delay' ---
      startup_delayComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('startup_delay.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(startup.corr, level);
      }
      psychoJS.experiment.addData('startup.keys', startup.keys);
      if (typeof startup.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('startup.rt', startup.rt);
          psychoJS.experiment.addData('startup.duration', startup.duration);
          }
      
      startup.stop();
      if (routineForceEnded) {
          routineTimer.reset();} else if (startup_delayMaxDurationReached) {
          startup_delayClock.add(startup_delayMaxDuration);
      } else {
          startup_delayClock.add(1.000000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var instraction01MaxDurationReached;
var _instraction_1_allKeys;
var instraction01MaxDuration;
var instraction01Components;
function instraction01RoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'instraction01' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      instraction01Clock.reset();
      routineTimer.reset();
      instraction01MaxDurationReached = false;
      // update component parameters for each repeat
      instraction_1.keys = undefined;
      instraction_1.rt = undefined;
      _instraction_1_allKeys = [];
      psychoJS.experiment.addData('instraction01.started', globalClock.getTime());
      instraction01MaxDuration = null
      // keep track of which components have finished
      instraction01Components = [];
      instraction01Components.push(text);
      instraction01Components.push(instraction_1);
      
      instraction01Components.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function instraction01RoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'instraction01' ---
      // get current time
      t = instraction01Clock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *text* updates
      if (t >= 0.0 && text.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        text.tStart = t;  // (not accounting for frame time here)
        text.frameNStart = frameN;  // exact frame index
        
        text.setAutoDraw(true);
      }
      
      
      // if text is active this frame...
      if (text.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *instraction_1* updates
      if (t >= 0.0 && instraction_1.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        instraction_1.tStart = t;  // (not accounting for frame time here)
        instraction_1.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { instraction_1.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { instraction_1.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { instraction_1.clearEvents(); });
      }
      
      // if instraction_1 is active this frame...
      if (instraction_1.status === PsychoJS.Status.STARTED) {
        let theseKeys = instraction_1.getKeys({keyList: 'space', waitRelease: false});
        _instraction_1_allKeys = _instraction_1_allKeys.concat(theseKeys);
        if (_instraction_1_allKeys.length > 0) {
          instraction_1.keys = _instraction_1_allKeys[_instraction_1_allKeys.length - 1].name;  // just the last key pressed
          instraction_1.rt = _instraction_1_allKeys[_instraction_1_allKeys.length - 1].rt;
          instraction_1.duration = _instraction_1_allKeys[_instraction_1_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      instraction01Components.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function instraction01RoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'instraction01' ---
      instraction01Components.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('instraction01.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(instraction_1.corr, level);
      }
      psychoJS.experiment.addData('instraction_1.keys', instraction_1.keys);
      if (typeof instraction_1.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('instraction_1.rt', instraction_1.rt);
          psychoJS.experiment.addData('instraction_1.duration', instraction_1.duration);
          routineTimer.reset();
          }
      
      instraction_1.stop();
      // the Routine "instraction01" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var instraction02MaxDurationReached;
var _instraction_2_allKeys;
var instraction02MaxDuration;
var instraction02Components;
function instraction02RoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'instraction02' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      instraction02Clock.reset();
      routineTimer.reset();
      instraction02MaxDurationReached = false;
      // update component parameters for each repeat
      instraction_2.keys = undefined;
      instraction_2.rt = undefined;
      _instraction_2_allKeys = [];
      psychoJS.experiment.addData('instraction02.started', globalClock.getTime());
      instraction02MaxDuration = null
      // keep track of which components have finished
      instraction02Components = [];
      instraction02Components.push(instraction1);
      instraction02Components.push(instraction_2);
      
      instraction02Components.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function instraction02RoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'instraction02' ---
      // get current time
      t = instraction02Clock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *instraction1* updates
      if (t >= 0.0 && instraction1.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        instraction1.tStart = t;  // (not accounting for frame time here)
        instraction1.frameNStart = frameN;  // exact frame index
        
        instraction1.setAutoDraw(true);
      }
      
      
      // if instraction1 is active this frame...
      if (instraction1.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *instraction_2* updates
      if (t >= 0.0 && instraction_2.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        instraction_2.tStart = t;  // (not accounting for frame time here)
        instraction_2.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { instraction_2.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { instraction_2.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { instraction_2.clearEvents(); });
      }
      
      // if instraction_2 is active this frame...
      if (instraction_2.status === PsychoJS.Status.STARTED) {
        let theseKeys = instraction_2.getKeys({keyList: 'space', waitRelease: false});
        _instraction_2_allKeys = _instraction_2_allKeys.concat(theseKeys);
        if (_instraction_2_allKeys.length > 0) {
          instraction_2.keys = _instraction_2_allKeys[_instraction_2_allKeys.length - 1].name;  // just the last key pressed
          instraction_2.rt = _instraction_2_allKeys[_instraction_2_allKeys.length - 1].rt;
          instraction_2.duration = _instraction_2_allKeys[_instraction_2_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      instraction02Components.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function instraction02RoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'instraction02' ---
      instraction02Components.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('instraction02.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(instraction_2.corr, level);
      }
      psychoJS.experiment.addData('instraction_2.keys', instraction_2.keys);
      if (typeof instraction_2.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('instraction_2.rt', instraction_2.rt);
          psychoJS.experiment.addData('instraction_2.duration', instraction_2.duration);
          routineTimer.reset();
          }
      
      instraction_2.stop();
      // the Routine "instraction02" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var instraction03MaxDurationReached;
var _instruction_3_allKeys;
var instraction03MaxDuration;
var instraction03Components;
function instraction03RoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'instraction03' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      instraction03Clock.reset();
      routineTimer.reset();
      instraction03MaxDurationReached = false;
      // update component parameters for each repeat
      instruction_3.keys = undefined;
      instruction_3.rt = undefined;
      _instruction_3_allKeys = [];
      psychoJS.experiment.addData('instraction03.started', globalClock.getTime());
      instraction03MaxDuration = null
      // keep track of which components have finished
      instraction03Components = [];
      instraction03Components.push(text_2);
      instraction03Components.push(instruction_3);
      
      instraction03Components.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function instraction03RoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'instraction03' ---
      // get current time
      t = instraction03Clock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *text_2* updates
      if (t >= 0.0 && text_2.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        text_2.tStart = t;  // (not accounting for frame time here)
        text_2.frameNStart = frameN;  // exact frame index
        
        text_2.setAutoDraw(true);
      }
      
      
      // if text_2 is active this frame...
      if (text_2.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *instruction_3* updates
      if (t >= 0.0 && instruction_3.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        instruction_3.tStart = t;  // (not accounting for frame time here)
        instruction_3.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { instruction_3.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { instruction_3.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { instruction_3.clearEvents(); });
      }
      
      // if instruction_3 is active this frame...
      if (instruction_3.status === PsychoJS.Status.STARTED) {
        let theseKeys = instruction_3.getKeys({keyList: 'space', waitRelease: false});
        _instruction_3_allKeys = _instruction_3_allKeys.concat(theseKeys);
        if (_instruction_3_allKeys.length > 0) {
          instruction_3.keys = _instruction_3_allKeys[_instruction_3_allKeys.length - 1].name;  // just the last key pressed
          instruction_3.rt = _instruction_3_allKeys[_instruction_3_allKeys.length - 1].rt;
          instruction_3.duration = _instruction_3_allKeys[_instruction_3_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      instraction03Components.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function instraction03RoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'instraction03' ---
      instraction03Components.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('instraction03.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(instruction_3.corr, level);
      }
      psychoJS.experiment.addData('instruction_3.keys', instruction_3.keys);
      if (typeof instruction_3.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('instruction_3.rt', instruction_3.rt);
          psychoJS.experiment.addData('instruction_3.duration', instruction_3.duration);
          routineTimer.reset();
          }
      
      instruction_3.stop();
      // the Routine "instraction03" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var instraction04MaxDurationReached;
var _instraction_4_allKeys;
var instraction04MaxDuration;
var instraction04Components;
function instraction04RoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'instraction04' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      instraction04Clock.reset();
      routineTimer.reset();
      instraction04MaxDurationReached = false;
      // update component parameters for each repeat
      instraction_4.keys = undefined;
      instraction_4.rt = undefined;
      _instraction_4_allKeys = [];
      psychoJS.experiment.addData('instraction04.started', globalClock.getTime());
      instraction04MaxDuration = null
      // keep track of which components have finished
      instraction04Components = [];
      instraction04Components.push(text_3);
      instraction04Components.push(instraction_4);
      
      instraction04Components.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function instraction04RoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'instraction04' ---
      // get current time
      t = instraction04Clock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *text_3* updates
      if (t >= 0.0 && text_3.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        text_3.tStart = t;  // (not accounting for frame time here)
        text_3.frameNStart = frameN;  // exact frame index
        
        text_3.setAutoDraw(true);
      }
      
      
      // if text_3 is active this frame...
      if (text_3.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *instraction_4* updates
      if (t >= 0.0 && instraction_4.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        instraction_4.tStart = t;  // (not accounting for frame time here)
        instraction_4.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { instraction_4.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { instraction_4.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { instraction_4.clearEvents(); });
      }
      
      // if instraction_4 is active this frame...
      if (instraction_4.status === PsychoJS.Status.STARTED) {
        let theseKeys = instraction_4.getKeys({keyList: 'space', waitRelease: false});
        _instraction_4_allKeys = _instraction_4_allKeys.concat(theseKeys);
        if (_instraction_4_allKeys.length > 0) {
          instraction_4.keys = _instraction_4_allKeys[_instraction_4_allKeys.length - 1].name;  // just the last key pressed
          instraction_4.rt = _instraction_4_allKeys[_instraction_4_allKeys.length - 1].rt;
          instraction_4.duration = _instraction_4_allKeys[_instraction_4_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      instraction04Components.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function instraction04RoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'instraction04' ---
      instraction04Components.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('instraction04.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(instraction_4.corr, level);
      }
      psychoJS.experiment.addData('instraction_4.keys', instraction_4.keys);
      if (typeof instraction_4.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('instraction_4.rt', instraction_4.rt);
          psychoJS.experiment.addData('instraction_4.duration', instraction_4.duration);
          routineTimer.reset();
          }
      
      instraction_4.stop();
      // the Routine "instraction04" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var trials_2;
function trials_2LoopBegin(trials_2LoopScheduler, snapshot) {
    return async function() {
      TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
      
      // set up handler to look after randomisation of conditions etc
      trials_2 = new TrialHandler({
        psychoJS: psychoJS,
        nReps: 1, method: TrialHandler.Method.FULLRANDOM,
        extraInfo: expInfo, originPath: undefined,
        trialList: 'practice.csv',
        seed: undefined, name: 'trials_2'
      });
      psychoJS.experiment.addLoop(trials_2); // add the loop to the experiment
      currentLoop = trials_2;  // we're now the current loop
      
      // Schedule all the trials in the trialList:
      trials_2.forEach(function() {
        snapshot = trials_2.getSnapshot();
      
        trials_2LoopScheduler.add(importConditions(snapshot));
        trials_2LoopScheduler.add(trialprRoutineBegin(snapshot));
        trials_2LoopScheduler.add(trialprRoutineEachFrame());
        trials_2LoopScheduler.add(trialprRoutineEnd(snapshot));
        trials_2LoopScheduler.add(maskprRoutineBegin(snapshot));
        trials_2LoopScheduler.add(maskprRoutineEachFrame());
        trials_2LoopScheduler.add(maskprRoutineEnd(snapshot));
        trials_2LoopScheduler.add(primeprRoutineBegin(snapshot));
        trials_2LoopScheduler.add(primeprRoutineEachFrame());
        trials_2LoopScheduler.add(primeprRoutineEnd(snapshot));
        trials_2LoopScheduler.add(targetprRoutineBegin(snapshot));
        trials_2LoopScheduler.add(targetprRoutineEachFrame());
        trials_2LoopScheduler.add(targetprRoutineEnd(snapshot));
        trials_2LoopScheduler.add(trials_2LoopEndIteration(trials_2LoopScheduler, snapshot));
      });
      
      return Scheduler.Event.NEXT;
    }
  }
  
  
async function trials_2LoopEnd() {
    // terminate loop
    psychoJS.experiment.removeLoop(trials_2);
    // update the current loop from the ExperimentHandler
    if (psychoJS.experiment._unfinishedLoops.length>0)
      currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
    else
      currentLoop = psychoJS.experiment;  // so we use addData from the experiment
    return Scheduler.Event.NEXT;
  }
  
  
function trials_2LoopEndIteration(scheduler, snapshot) {
    // ------Prepare for next entry------
    return async function () {
      if (typeof snapshot !== 'undefined') {
        // ------Check if user ended loop early------
        if (snapshot.finished) {
          // Check for and save orphaned data
          if (psychoJS.experiment.isEntryEmpty()) {
            psychoJS.experiment.nextEntry(snapshot);
          }
          scheduler.stop();
        } else {
          psychoJS.experiment.nextEntry(snapshot);
        }
      return Scheduler.Event.NEXT;
      }
    };
  }
  
  
var trials;
function trialsLoopBegin(trialsLoopScheduler, snapshot) {
    return async function() {
      TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
      
      // set up handler to look after randomisation of conditions etc
      trials = new TrialHandler({
        psychoJS: psychoJS,
        nReps: 1, method: TrialHandler.Method.FULLRANDOM,
        extraInfo: expInfo, originPath: undefined,
        trialList: 'test_a.csv',
        seed: undefined, name: 'trials'
      });
      psychoJS.experiment.addLoop(trials); // add the loop to the experiment
      currentLoop = trials;  // we're now the current loop
      
      // Schedule all the trials in the trialList:
      trials.forEach(function() {
        snapshot = trials.getSnapshot();
      
        trialsLoopScheduler.add(importConditions(snapshot));
        trialsLoopScheduler.add(trialRoutineBegin(snapshot));
        trialsLoopScheduler.add(trialRoutineEachFrame());
        trialsLoopScheduler.add(trialRoutineEnd(snapshot));
        trialsLoopScheduler.add(maskRoutineBegin(snapshot));
        trialsLoopScheduler.add(maskRoutineEachFrame());
        trialsLoopScheduler.add(maskRoutineEnd(snapshot));
        trialsLoopScheduler.add(primeRoutineBegin(snapshot));
        trialsLoopScheduler.add(primeRoutineEachFrame());
        trialsLoopScheduler.add(primeRoutineEnd(snapshot));
        trialsLoopScheduler.add(targetRoutineBegin(snapshot));
        trialsLoopScheduler.add(targetRoutineEachFrame());
        trialsLoopScheduler.add(targetRoutineEnd(snapshot));
        trialsLoopScheduler.add(trialsLoopEndIteration(trialsLoopScheduler, snapshot));
      });
      
      return Scheduler.Event.NEXT;
    }
  }
  
  
async function trialsLoopEnd() {
    // terminate loop
    psychoJS.experiment.removeLoop(trials);
    // update the current loop from the ExperimentHandler
    if (psychoJS.experiment._unfinishedLoops.length>0)
      currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
    else
      currentLoop = psychoJS.experiment;  // so we use addData from the experiment
    return Scheduler.Event.NEXT;
  }
  
  
function trialsLoopEndIteration(scheduler, snapshot) {
    // ------Prepare for next entry------
    return async function () {
      if (typeof snapshot !== 'undefined') {
        // ------Check if user ended loop early------
        if (snapshot.finished) {
          // Check for and save orphaned data
          if (psychoJS.experiment.isEntryEmpty()) {
            psychoJS.experiment.nextEntry(snapshot);
          }
          scheduler.stop();
        } else {
          psychoJS.experiment.nextEntry(snapshot);
        }
      return Scheduler.Event.NEXT;
      }
    };
  }
  
  
var trialprMaxDurationReached;
var trialprMaxDuration;
var trialprComponents;
function trialprRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'trialpr' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      trialprClock.reset(routineTimer.getTime());
      routineTimer.add(0.500000);
      trialprMaxDurationReached = false;
      // update component parameters for each repeat
      psychoJS.experiment.addData('trialpr.started', globalClock.getTime());
      trialprMaxDuration = null
      // keep track of which components have finished
      trialprComponents = [];
      trialprComponents.push(trial_pr);
      
      trialprComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function trialprRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'trialpr' ---
      // get current time
      t = trialprClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *trial_pr* updates
      if (t >= 0.0 && trial_pr.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        trial_pr.tStart = t;  // (not accounting for frame time here)
        trial_pr.frameNStart = frameN;  // exact frame index
        
        trial_pr.setAutoDraw(true);
      }
      
      
      // if trial_pr is active this frame...
      if (trial_pr.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 0.5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (trial_pr.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        trial_pr.tStop = t;  // not accounting for scr refresh
        trial_pr.frameNStop = frameN;  // exact frame index
        // update status
        trial_pr.status = PsychoJS.Status.FINISHED;
        trial_pr.setAutoDraw(false);
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      trialprComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function trialprRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'trialpr' ---
      trialprComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('trialpr.stopped', globalClock.getTime());
      if (routineForceEnded) {
          routineTimer.reset();} else if (trialprMaxDurationReached) {
          trialprClock.add(trialprMaxDuration);
      } else {
          trialprClock.add(0.500000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var maskprMaxDurationReached;
var maskprMaxDuration;
var maskprComponents;
function maskprRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'maskpr' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      maskprClock.reset(routineTimer.getTime());
      routineTimer.add(0.400000);
      maskprMaxDurationReached = false;
      // update component parameters for each repeat
      psychoJS.experiment.addData('maskpr.started', globalClock.getTime());
      maskprMaxDuration = null
      // keep track of which components have finished
      maskprComponents = [];
      maskprComponents.push(mask_pr);
      
      maskprComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function maskprRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'maskpr' ---
      // get current time
      t = maskprClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *mask_pr* updates
      if (t >= 0.0 && mask_pr.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        mask_pr.tStart = t;  // (not accounting for frame time here)
        mask_pr.frameNStart = frameN;  // exact frame index
        
        mask_pr.setAutoDraw(true);
      }
      
      
      // if mask_pr is active this frame...
      if (mask_pr.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 0.4 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (mask_pr.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        mask_pr.tStop = t;  // not accounting for scr refresh
        mask_pr.frameNStop = frameN;  // exact frame index
        // update status
        mask_pr.status = PsychoJS.Status.FINISHED;
        mask_pr.setAutoDraw(false);
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      maskprComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function maskprRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'maskpr' ---
      maskprComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('maskpr.stopped', globalClock.getTime());
      if (routineForceEnded) {
          routineTimer.reset();} else if (maskprMaxDurationReached) {
          maskprClock.add(maskprMaxDuration);
      } else {
          maskprClock.add(0.400000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var primeprMaxDurationReached;
var primeprMaxDuration;
var primeprComponents;
function primeprRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'primepr' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      primeprClock.reset(routineTimer.getTime());
      routineTimer.add(0.210000);
      primeprMaxDurationReached = false;
      // update component parameters for each repeat
      prime_pr.setText(primeword_pr);
      psychoJS.experiment.addData('primepr.started', globalClock.getTime());
      primeprMaxDuration = null
      // keep track of which components have finished
      primeprComponents = [];
      primeprComponents.push(prime_pr);
      
      primeprComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function primeprRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'primepr' ---
      // get current time
      t = primeprClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *prime_pr* updates
      if (t >= 0.01 && prime_pr.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        prime_pr.tStart = t;  // (not accounting for frame time here)
        prime_pr.frameNStart = frameN;  // exact frame index
        
        prime_pr.setAutoDraw(true);
      }
      
      
      // if prime_pr is active this frame...
      if (prime_pr.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.01 + 0.2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (prime_pr.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        prime_pr.tStop = t;  // not accounting for scr refresh
        prime_pr.frameNStop = frameN;  // exact frame index
        // update status
        prime_pr.status = PsychoJS.Status.FINISHED;
        prime_pr.setAutoDraw(false);
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      primeprComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine && routineTimer.getTime() > 0) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function primeprRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'primepr' ---
      primeprComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('primepr.stopped', globalClock.getTime());
      if (routineForceEnded) {
          routineTimer.reset();} else if (primeprMaxDurationReached) {
          primeprClock.add(primeprMaxDuration);
      } else {
          primeprClock.add(0.210000);
      }
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var targetprMaxDurationReached;
var _pra_key_allKeys;
var targetprMaxDuration;
var targetprComponents;
function targetprRoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'targetpr' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      targetprClock.reset();
      routineTimer.reset();
      targetprMaxDurationReached = false;
      // update component parameters for each repeat
      target_pra.setText(targetword_pr);
      pra_key.keys = undefined;
      pra_key.rt = undefined;
      _pra_key_allKeys = [];
      psychoJS.experiment.addData('targetpr.started', globalClock.getTime());
      targetprMaxDuration = null
      // keep track of which components have finished
      targetprComponents = [];
      targetprComponents.push(target_pra);
      targetprComponents.push(pra_key);
      
      targetprComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function targetprRoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'targetpr' ---
      // get current time
      t = targetprClock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *target_pra* updates
      if (t >= 0.0 && target_pra.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        target_pra.tStart = t;  // (not accounting for frame time here)
        target_pra.frameNStart = frameN;  // exact frame index
        
        target_pra.setAutoDraw(true);
      }
      
      
      // if target_pra is active this frame...
      if (target_pra.status === PsychoJS.Status.STARTED) {
      }
      
      frameRemains = 0.0 + 0.5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (target_pra.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        target_pra.tStop = t;  // not accounting for scr refresh
        target_pra.frameNStop = frameN;  // exact frame index
        // update status
        target_pra.status = PsychoJS.Status.FINISHED;
        target_pra.setAutoDraw(false);
      }
      
      
      // *pra_key* updates
      if (t >= 0.0 && pra_key.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        pra_key.tStart = t;  // (not accounting for frame time here)
        pra_key.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { pra_key.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { pra_key.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { pra_key.clearEvents(); });
      }
      
      // if pra_key is active this frame...
      if (pra_key.status === PsychoJS.Status.STARTED) {
        let theseKeys = pra_key.getKeys({keyList: ['f','j'], waitRelease: false});
        _pra_key_allKeys = _pra_key_allKeys.concat(theseKeys);
        if (_pra_key_allKeys.length > 0) {
          pra_key.keys = _pra_key_allKeys[_pra_key_allKeys.length - 1].name;  // just the last key pressed
          pra_key.rt = _pra_key_allKeys[_pra_key_allKeys.length - 1].rt;
          pra_key.duration = _pra_key_allKeys[_pra_key_allKeys.length - 1].duration;
          // a response ends the routine
          continueRoutine = false;
        }
      }
      
      // check for quit (typically the Esc key)
      if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
        return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
      }
      
      // check if the Routine should terminate
      if (!continueRoutine) {  // a component has requested a forced-end of Routine
        routineForceEnded = true;
        return Scheduler.Event.NEXT;
      }
      
      continueRoutine = false;  // reverts to True if at least one component still running
      targetprComponents.forEach( function(thisComponent) {
        if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
          continueRoutine = true;
        }
      });
      
      // refresh the screen if continuing
      if (continueRoutine) {
        return Scheduler.Event.FLIP_REPEAT;
      } else {
        return Scheduler.Event.NEXT;
      }
    };
  }
  
  
function targetprRoutineEnd(snapshot) {
    return async function () {
      //--- Ending Routine 'targetpr' ---
      targetprComponents.forEach( function(thisComponent) {
        if (typeof thisComponent.setAutoDraw === 'function') {
          thisComponent.setAutoDraw(false);
        }
      });
      psychoJS.experiment.addData('targetpr.stopped', globalClock.getTime());
      // update the trial handler
      if (currentLoop instanceof MultiStairHandler) {
        currentLoop.addResponse(pra_key.corr, level);
      }
      psychoJS.experiment.addData('pra_key.keys', pra_key.keys);
      if (typeof pra_key.keys !== 'undefined') {  // we had a response
          psychoJS.experiment.addData('pra_key.rt', pra_key.rt);
          psychoJS.experiment.addData('pra_key.duration', pra_key.duration);
          routineTimer.reset();
          }
      
      pra_key.stop();
      // the Routine "targetpr" was not non-slip safe, so reset the non-slip timer
      routineTimer.reset();
      
      // Routines running outside a loop should always advance the datafile row
      if (currentLoop === psychoJS.experiment) {
        psychoJS.experiment.nextEntry(snapshot);
      }
      return Scheduler.Event.NEXT;
    }
  }
  
  
var instraction05MaxDurationReached;
var _instraction5key_allKeys;
var instraction05MaxDuration;
var instraction05Components;
function instraction05RoutineBegin(snapshot) {
    return async function () {
      TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
      
      //--- Prepare to start Routine 'instraction05' ---
      t = 0;
      frameN = -1;
      continueRoutine = true; // until we're told otherwise
      // keep track of whether this Routine was forcibly ended
      routineForceEnded = false;
      instraction05Clock.reset();
      routineTimer.reset();
      instraction05MaxDurationReached = false;
      // update component parameters for each repeat
      instraction5key.keys = undefined;
      instraction5key.rt = undefined;
      _instraction5key_allKeys = [];
      psychoJS.experiment.addData('instraction05.started', globalClock.getTime());
      instraction05MaxDuration = null
      // keep track of which components have finished
      instraction05Components = [];
      instraction05Components.push(instraction5);
      instraction05Components.push(instraction5key);
      
      instraction05Components.forEach( function(thisComponent) {
        if ('status' in thisComponent)
          thisComponent.status = PsychoJS.Status.NOT_STARTED;
         });
      return Scheduler.Event.NEXT;
    }
  }
  
  
function instraction05RoutineEachFrame() {
    return async function () {
      //--- Loop for each frame of Routine 'instraction05' ---
      // get current time
      t = instraction05Clock.getTime();
      frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
      // update/draw components on each frame
      
      // *instraction5* updates
      if (t >= 0.0 && instraction5.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        instraction5.tStart = t;  // (not accounting for frame time here)
        instraction5.frameNStart = frameN;  // exact frame index
        
        instraction5.setAutoDraw(true);
      }
      
      
      // if instraction5 is active this frame...
      if (instraction5.status === PsychoJS.Status.STARTED) {
      }
      
      
      // *instraction5key* updates
      if (t >= 0.0 && instraction5key.status === PsychoJS.Status.NOT_STARTED) {
        // keep track of start time/frame for later
        instraction5key.tStart = t;  // (not accounting for frame time here)
        instraction5key.frameNStart = frameN;  // exact frame index
        
        // keyboard checking is just starting
        psychoJS.window.callOnFlip(function() { instraction5key.clock.reset(); });  // t=0 on next screen flip
        psychoJS.window.callOnFlip(function() { instraction5key.start(); }); // start on screen flip
        psychoJS.window.callOnFlip(function() { instraction5key.clearEvents(); });
      }
      frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
      if (instraction5key.status === PsychoJS.Status.STARTED && t >= frameRemains) {
        // keep track of stop time/frame for later
        instraction5key.tStop = t;  // not accounting for scr refresh
        instraction5key.frameNStop = frameN;  // exact frame index
        // update status
        instraction5key.status = PsychoJS.Status.FINISHED;
        frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
        if (instraction5key.status === PsychoJS.Status.STARTED && t >= frameRemains) {
          // keep track of stop time/frame for later
          instraction5key.tStop = t;  // not accounting for scr refresh
          instraction5key.frameNStop = frameN;  // exact frame index
          // update status
          instraction5key.status = PsychoJS.Status.FINISHED;
          instraction5key.status = PsychoJS.Status.FINISHED;
            }
          
        }
        
        // if instraction5key is active this frame...
        if (instraction5key.status === PsychoJS.Status.STARTED) {
          let theseKeys = instraction5key.getKeys({keyList: 'space', waitRelease: false});
          _instraction5key_allKeys = _instraction5key_allKeys.concat(theseKeys);
          if (_instraction5key_allKeys.length > 0) {
            instraction5key.keys = _instraction5key_allKeys[_instraction5key_allKeys.length - 1].name;  // just the last key pressed
            instraction5key.rt = _instraction5key_allKeys[_instraction5key_allKeys.length - 1].rt;
            instraction5key.duration = _instraction5key_allKeys[_instraction5key_allKeys.length - 1].duration;
            // a response ends the routine
            continueRoutine = false;
          }
        }
        
        // check for quit (typically the Esc key)
        if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
          return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
        }
        
        // check if the Routine should terminate
        if (!continueRoutine) {  // a component has requested a forced-end of Routine
          routineForceEnded = true;
          return Scheduler.Event.NEXT;
        }
        
        continueRoutine = false;  // reverts to True if at least one component still running
        instraction05Components.forEach( function(thisComponent) {
          if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
            continueRoutine = true;
          }
        });
        
        // refresh the screen if continuing
        if (continueRoutine) {
          return Scheduler.Event.FLIP_REPEAT;
        } else {
          return Scheduler.Event.NEXT;
        }
      };
    }
    
    
function instraction05RoutineEnd(snapshot) {
      return async function () {
        //--- Ending Routine 'instraction05' ---
        instraction05Components.forEach( function(thisComponent) {
          if (typeof thisComponent.setAutoDraw === 'function') {
            thisComponent.setAutoDraw(false);
          }
        });
        psychoJS.experiment.addData('instraction05.stopped', globalClock.getTime());
        // update the trial handler
        if (currentLoop instanceof MultiStairHandler) {
          currentLoop.addResponse(instraction5key.corr, level);
        }
        psychoJS.experiment.addData('instraction5key.keys', instraction5key.keys);
        if (typeof instraction5key.keys !== 'undefined') {  // we had a response
            psychoJS.experiment.addData('instraction5key.rt', instraction5key.rt);
            psychoJS.experiment.addData('instraction5key.duration', instraction5key.duration);
            routineTimer.reset();
            }
        
        instraction5key.stop();
        // the Routine "instraction05" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset();
        
        // Routines running outside a loop should always advance the datafile row
        if (currentLoop === psychoJS.experiment) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        return Scheduler.Event.NEXT;
      }
    }
    
    
var trialMaxDurationReached;
var trialMaxDuration;
var trialComponents;
function trialRoutineBegin(snapshot) {
      return async function () {
        TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
        
        //--- Prepare to start Routine 'trial' ---
        t = 0;
        frameN = -1;
        continueRoutine = true; // until we're told otherwise
        // keep track of whether this Routine was forcibly ended
        routineForceEnded = false;
        trialClock.reset(routineTimer.getTime());
        routineTimer.add(0.500000);
        trialMaxDurationReached = false;
        // update component parameters for each repeat
        psychoJS.experiment.addData('trial.started', globalClock.getTime());
        trialMaxDuration = null
        // keep track of which components have finished
        trialComponents = [];
        trialComponents.push(fixation);
        
        trialComponents.forEach( function(thisComponent) {
          if ('status' in thisComponent)
            thisComponent.status = PsychoJS.Status.NOT_STARTED;
           });
        return Scheduler.Event.NEXT;
      }
    }
    
    
function trialRoutineEachFrame() {
      return async function () {
        //--- Loop for each frame of Routine 'trial' ---
        // get current time
        t = trialClock.getTime();
        frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
        // update/draw components on each frame
        
        // *fixation* updates
        if (t >= 0.0 && fixation.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          fixation.tStart = t;  // (not accounting for frame time here)
          fixation.frameNStart = frameN;  // exact frame index
          
          fixation.setAutoDraw(true);
        }
        
        
        // if fixation is active this frame...
        if (fixation.status === PsychoJS.Status.STARTED) {
        }
        
        frameRemains = 0.0 + 0.5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
        if (fixation.status === PsychoJS.Status.STARTED && t >= frameRemains) {
          // keep track of stop time/frame for later
          fixation.tStop = t;  // not accounting for scr refresh
          fixation.frameNStop = frameN;  // exact frame index
          // update status
          fixation.status = PsychoJS.Status.FINISHED;
          fixation.setAutoDraw(false);
        }
        
        // check for quit (typically the Esc key)
        if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
          return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
        }
        
        // check if the Routine should terminate
        if (!continueRoutine) {  // a component has requested a forced-end of Routine
          routineForceEnded = true;
          return Scheduler.Event.NEXT;
        }
        
        continueRoutine = false;  // reverts to True if at least one component still running
        trialComponents.forEach( function(thisComponent) {
          if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
            continueRoutine = true;
          }
        });
        
        // refresh the screen if continuing
        if (continueRoutine && routineTimer.getTime() > 0) {
          return Scheduler.Event.FLIP_REPEAT;
        } else {
          return Scheduler.Event.NEXT;
        }
      };
    }
    
    
function trialRoutineEnd(snapshot) {
      return async function () {
        //--- Ending Routine 'trial' ---
        trialComponents.forEach( function(thisComponent) {
          if (typeof thisComponent.setAutoDraw === 'function') {
            thisComponent.setAutoDraw(false);
          }
        });
        psychoJS.experiment.addData('trial.stopped', globalClock.getTime());
        if (routineForceEnded) {
            routineTimer.reset();} else if (trialMaxDurationReached) {
            trialClock.add(trialMaxDuration);
        } else {
            trialClock.add(0.500000);
        }
        // Routines running outside a loop should always advance the datafile row
        if (currentLoop === psychoJS.experiment) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        return Scheduler.Event.NEXT;
      }
    }
    
    
var maskMaxDurationReached;
var maskMaxDuration;
var maskComponents;
function maskRoutineBegin(snapshot) {
      return async function () {
        TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
        
        //--- Prepare to start Routine 'mask' ---
        t = 0;
        frameN = -1;
        continueRoutine = true; // until we're told otherwise
        // keep track of whether this Routine was forcibly ended
        routineForceEnded = false;
        maskClock.reset(routineTimer.getTime());
        routineTimer.add(0.400000);
        maskMaxDurationReached = false;
        // update component parameters for each repeat
        psychoJS.experiment.addData('mask.started', globalClock.getTime());
        maskMaxDuration = null
        // keep track of which components have finished
        maskComponents = [];
        mask_Components.push(mask_a);
        
        maskComponents.forEach( function(thisComponent) {
          if ('status' in thisComponent)
            thisComponent.status = PsychoJS.Status.NOT_STARTED;
           });
        return Scheduler.Event.NEXT;
      }
    }
    
    
function maskRoutineEachFrame() {
      return async function () {
        //--- Loop for each frame of Routine 'mask' ---
        // get current time
        t = maskClock.getTime();
        frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
        // update/draw components on each frame
        
        // *mask_a* updates
        if (t >= 0 && mask_a.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          mask_a.tStart = t;  // (not accounting for frame time here)
          mask_a.frameNStart = frameN;  // exact frame index
          
          mask_a.setAutoDraw(true);
        }
        
        
        // if mask_a is active this frame...
        if (mask_a.status === PsychoJS.Status.STARTED) {
        }
        
        frameRemains = 0 + 0.4 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
        if (mask_a.status === PsychoJS.Status.STARTED && t >= frameRemains) {
          // keep track of stop time/frame for later
          mask_a.tStop = t;  // not accounting for scr refresh
          mask_a.frameNStop = frameN;  // exact frame index
          // update status
          mask_a.status = PsychoJS.Status.FINISHED;
          mask_a.setAutoDraw(false);
        }
        
        // check for quit (typically the Esc key)
        if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
          return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
        }
        
        // check if the Routine should terminate
        if (!continueRoutine) {  // a component has requested a forced-end of Routine
          routineForceEnded = true;
          return Scheduler.Event.NEXT;
        }
        
        continueRoutine = false;  // reverts to True if at least one component still running
        maskComponents.forEach( function(thisComponent) {
          if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
            continueRoutine = true;
          }
        });
        
        // refresh the screen if continuing
        if (continueRoutine && routineTimer.getTime() > 0) {
          return Scheduler.Event.FLIP_REPEAT;
        } else {
          return Scheduler.Event.NEXT;
        }
      };
    }
    
    
function maskRoutineEnd(snapshot) {
      return async function () {
        //--- Ending Routine 'mask' ---
        maskComponents.forEach( function(thisComponent) {
          if (typeof thisComponent.setAutoDraw === 'function') {
            thisComponent.setAutoDraw(false);
          }
        });
        psychoJS.experiment.addData('mask.stopped', globalClock.getTime());
        if (routineForceEnded) {
            routineTimer.reset();} else if (maskMaxDurationReached) {
            maskClock.add(maskMaxDuration);
        } else {
            maskClock.add(0.400000);
        }
        // Routines running outside a loop should always advance the datafile row
        if (currentLoop === psychoJS.experiment) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        return Scheduler.Event.NEXT;
      }
    }
    
    
var primeMaxDurationReached;
var primeMaxDuration;
var primeComponents;
function primeRoutineBegin(snapshot) {
      return async function () {
        TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
        
        //--- Prepare to start Routine 'prime' ---
        t = 0;
        frameN = -1;
        continueRoutine = true; // until we're told otherwise
        // keep track of whether this Routine was forcibly ended
        routineForceEnded = false;
        primeClock.reset(routineTimer.getTime());
        routineTimer.add(0.200000);
        primeMaxDurationReached = false;
        // update component parameters for each repeat
        prime.setText(primeword_a);
        psychoJS.experiment.addData('prime.started', globalClock.getTime());
        primeMaxDuration = null
        // keep track of which components have finished
        primeComponents = [];
        prime_Components.push(prime);
        
        primeComponents.forEach( function(thisComponent) {
          if ('status' in thisComponent)
            thisComponent.status = PsychoJS.Status.NOT_STARTED;
           });
        return Scheduler.Event.NEXT;
      }
    }
    
    
function primeRoutineEachFrame() {
      return async function () {
        //--- Loop for each frame of Routine 'prime' ---
        // get current time
        t = primeClock.getTime();
        frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
        // update/draw components on each frame
        
        // *prime* updates
        if (t >= 0 && prime.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          prime.tStart = t;  // (not accounting for frame time here)
          prime.frameNStart = frameN;  // exact frame index
          
          prime.setAutoDraw(true);
        }
        
        
        // if prime is active this frame...
        if (prime.status === PsychoJS.Status.STARTED) {
        }
        
        frameRemains = 0 + 0.2 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
        if (prime.status === PsychoJS.Status.STARTED && t >= frameRemains) {
          // keep track of stop time/frame for later
          prime.tStop = t;  // not accounting for scr refresh
          prime.frameNStop = frameN;  // exact frame index
          // update status
          prime.status = PsychoJS.Status.FINISHED;
          prime.setAutoDraw(false);
        }
        
        // check for quit (typically the Esc key)
        if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
          return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
        }
        
        // check if the Routine should terminate
        if (!continueRoutine) {  // a component has requested a forced-end of Routine
          routineForceEnded = true;
          return Scheduler.Event.NEXT;
        }
        
        continueRoutine = false;  // reverts to True if at least one component still running
        primeComponents.forEach( function(thisComponent) {
          if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
            continueRoutine = true;
          }
        });
        
        // refresh the screen if continuing
        if (continueRoutine && routineTimer.getTime() > 0) {
          return Scheduler.Event.FLIP_REPEAT;
        } else {
          return Scheduler.Event.NEXT;
        }
      };
    }
    
    
function primeRoutineEnd(snapshot) {
      return async function () {
        //--- Ending Routine 'prime' ---
        primeComponents.forEach( function(thisComponent) {
          if (typeof thisComponent.setAutoDraw === 'function') {
            thisComponent.setAutoDraw(false);
          }
        });
        psychoJS.experiment.addData('prime.stopped', globalClock.getTime());
        if (routineForceEnded) {
            routineTimer.reset();} else if (primeMaxDurationReached) {
            primeClock.add(primeMaxDuration);
        } else {
            primeClock.add(0.200000);
        }
        // Routines running outside a loop should always advance the datafile row
        if (currentLoop === psychoJS.experiment) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        return Scheduler.Event.NEXT;
      }
    }
    
    
var targetMaxDurationReached;
var _key_resp_allKeys;
var targetMaxDuration;
var targetComponents;
function targetRoutineBegin(snapshot) {
      return async function () {
        TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
        
        //--- Prepare to start Routine 'target' ---
        t = 0;
        frameN = -1;
        continueRoutine = true; // until we're told otherwise
        // keep track of whether this Routine was forcibly ended
        routineForceEnded = false;
        targetClock.reset();
        routineTimer.reset();
        targetMaxDurationReached = false;
        // update component parameters for each repeat
        target.setText(targetword_a);
        key_resp.keys = undefined;
        key_resp.rt = undefined;
        _key_resp_allKeys = [];
        psychoJS.experiment.addData('target.started', globalClock.getTime());
        targetMaxDuration = null
        // keep track of which components have finished
        targetComponents = [];
        target_Components.push(target);
        target_Components.push(key_resp);
        
        targetComponents.forEach( function(thisComponent) {
          if ('status' in thisComponent)
            thisComponent.status = PsychoJS.Status.NOT_STARTED;
           });
        return Scheduler.Event.NEXT;
      }
    }
    
    
function targetRoutineEachFrame() {
      return async function () {
        //--- Loop for each frame of Routine 'target' ---
        // get current time
        t = targetClock.getTime();
        frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
        // update/draw components on each frame
        
        // *target* updates
        if (t >= 0.01 && target.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          target.tStart = t;  // (not accounting for frame time here)
          target.frameNStart = frameN;  // exact frame index
          
          target.setAutoDraw(true);
        }
        
        
        // if target is active this frame...
        if (target.status === PsychoJS.Status.STARTED) {
        }
        
        frameRemains = 0.01 + 0.5 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
        if (target.status === PsychoJS.Status.STARTED && t >= frameRemains) {
          // keep track of stop time/frame for later
          target.tStop = t;  // not accounting for scr refresh
          target.frameNStop = frameN;  // exact frame index
          // update status
          target.status = PsychoJS.Status.FINISHED;
          target.setAutoDraw(false);
        }
        
        
        // *key_resp* updates
        if (t >= 0 && key_resp.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          key_resp.tStart = t;  // (not accounting for frame time here)
          key_resp.frameNStart = frameN;  // exact frame index
          
          // keyboard checking is just starting
          psychoJS.window.callOnFlip(function() { key_resp.clock.reset(); });  // t=0 on next screen flip
          psychoJS.window.callOnFlip(function() { key_resp.start(); }); // start on screen flip
          psychoJS.window.callOnFlip(function() { key_resp.clearEvents(); });
        }
        
        // if key_resp is active this frame...
        if (key_resp.status === PsychoJS.Status.STARTED) {
          let theseKeys = key_resp.getKeys({keyList: ['f','j'], waitRelease: false});
          _key_resp_allKeys = _key_resp_allKeys.concat(theseKeys);
          if (_key_resp_allKeys.length > 0) {
            key_resp.keys = _key_resp_allKeys[_key_resp_allKeys.length - 1].name;  // just the last key pressed
            key_resp.rt = _key_resp_allKeys[_key_resp_allKeys.length - 1].rt;
            key_resp.duration = _key_resp_allKeys[_key_resp_allKeys.length - 1].duration;
            // a response ends the routine
            continueRoutine = false;
          }
        }
        
        // check for quit (typically the Esc key)
        if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
          return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
        }
        
        // check if the Routine should terminate
        if (!continueRoutine) {  // a component has requested a forced-end of Routine
          routineForceEnded = true;
          return Scheduler.Event.NEXT;
        }
        
        continueRoutine = false;  // reverts to True if at least one component still running
        targetComponents.forEach( function(thisComponent) {
          if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
            continueRoutine = true;
          }
        });
        
        // refresh the screen if continuing
        if (continueRoutine) {
          return Scheduler.Event.FLIP_REPEAT;
        } else {
          return Scheduler.Event.NEXT;
        }
      };
    }
    
    
function targetRoutineEnd(snapshot) {
      return async function () {
        //--- Ending Routine 'target' ---
        targetComponents.forEach( function(thisComponent) {
          if (typeof thisComponent.setAutoDraw === 'function') {
            thisComponent.setAutoDraw(false);
          }
        });
        psychoJS.experiment.addData('target.stopped', globalClock.getTime());
        // update the trial handler
        if (currentLoop instanceof MultiStairHandler) {
          currentLoop.addResponse(key_resp.corr, level);
        }
        psychoJS.experiment.addData('key_resp.keys', key_resp.keys);
        if (typeof key_resp.keys !== 'undefined') {  // we had a response
            psychoJS.experiment.addData('key_resp.rt', key_resp.rt);
            psychoJS.experiment.addData('key_resp.duration', key_resp.duration);
            routineTimer.reset();
            }
        
        key_resp.stop();
        // the Routine "target_" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset();
        
        // Routines running outside a loop should always advance the datafile row
        if (currentLoop === psychoJS.experiment) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        return Scheduler.Event.NEXT;
      }
    }
    
    
var instraction06MaxDurationReached;
var _end_key_allKeys;
var instraction06MaxDuration;
var instraction06Components;
function instraction06RoutineBegin(snapshot) {
      return async function () {
        TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
        
        //--- Prepare to start Routine 'instraction06' ---
        t = 0;
        frameN = -1;
        continueRoutine = true; // until we're told otherwise
        // keep track of whether this Routine was forcibly ended
        routineForceEnded = false;
        instraction06Clock.reset();
        routineTimer.reset();
        instraction06MaxDurationReached = false;
        // update component parameters for each repeat
        end_key.keys = undefined;
        end_key.rt = undefined;
        _end_key_allKeys = [];
        psychoJS.experiment.addData('instraction06.started', globalClock.getTime());
        instraction06MaxDuration = null
        // keep track of which components have finished
        instraction06Components = [];
        instraction06Components.push(text_4);
        instraction06Components.push(end_key);
        
        instraction06Components.forEach( function(thisComponent) {
          if ('status' in thisComponent)
            thisComponent.status = PsychoJS.Status.NOT_STARTED;
           });
        return Scheduler.Event.NEXT;
      }
    }
    
    
function instraction06RoutineEachFrame() {
      return async function () {
        //--- Loop for each frame of Routine 'instraction06' ---
        // get current time
        t = instraction06Clock.getTime();
        frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
        // update/draw components on each frame
        
        // *text_4* updates
        if (t >= 0.0 && text_4.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          text_4.tStart = t;  // (not accounting for frame time here)
          text_4.frameNStart = frameN;  // exact frame index
          
          text_4.setAutoDraw(true);
        }
        
        
        // if text_4 is active this frame...
        if (text_4.status === PsychoJS.Status.STARTED) {
        }
        
        
        // *end_key* updates
        if (t >= 0.0 && end_key.status === PsychoJS.Status.NOT_STARTED) {
          // keep track of start time/frame for later
          end_key.tStart = t;  // (not accounting for frame time here)
          end_key.frameNStart = frameN;  // exact frame index
          
          // keyboard checking is just starting
          psychoJS.window.callOnFlip(function() { end_key.clock.reset(); });  // t=0 on next screen flip
          psychoJS.window.callOnFlip(function() { end_key.start(); }); // start on screen flip
          psychoJS.window.callOnFlip(function() { end_key.clearEvents(); });
        }
        
        // if end_key is active this frame...
        if (end_key.status === PsychoJS.Status.STARTED) {
          let theseKeys = end_key.getKeys({keyList: 'space', waitRelease: false});
          _end_key_allKeys = _end_key_allKeys.concat(theseKeys);
          if (_end_key_allKeys.length > 0) {
            end_key.keys = _end_key_allKeys[_end_key_allKeys.length - 1].name;  // just the last key pressed
            end_key.rt = _end_key_allKeys[_end_key_allKeys.length - 1].rt;
            end_key.duration = _end_key_allKeys[_end_key_allKeys.length - 1].duration;
            // a response ends the routine
            continueRoutine = false;
          }
        }
        
        // check for quit (typically the Esc key)
        if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
          return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
        }
        
        // check if the Routine should terminate
        if (!continueRoutine) {  // a component has requested a forced-end of Routine
          routineForceEnded = true;
          return Scheduler.Event.NEXT;
        }
        
        continueRoutine = false;  // reverts to True if at least one component still running
        instraction06Components.forEach( function(thisComponent) {
          if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
            continueRoutine = true;
          }
        });
        
        // refresh the screen if continuing
        if (continueRoutine) {
          return Scheduler.Event.FLIP_REPEAT;
        } else {
          return Scheduler.Event.NEXT;
        }
      };
    }
    
    
function instraction06RoutineEnd(snapshot) {
      return async function () {
        //--- Ending Routine 'instraction06' ---
        instraction06Components.forEach( function(thisComponent) {
          if (typeof thisComponent.setAutoDraw === 'function') {
            thisComponent.setAutoDraw(false);
          }
        });
        psychoJS.experiment.addData('instraction06.stopped', globalClock.getTime());
        // update the trial handler
        if (currentLoop instanceof MultiStairHandler) {
          currentLoop.addResponse(end_key.corr, level);
        }
        psychoJS.experiment.addData('end_key.keys', end_key.keys);
        if (typeof end_key.keys !== 'undefined') {  // we had a response
            psychoJS.experiment.addData('end_key.rt', end_key.rt);
            psychoJS.experiment.addData('end_key.duration', end_key.duration);
            routineTimer.reset();
            }
        
        end_key.stop();
        // the Routine "instraction06" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset();
        
        // Routines running outside a loop should always advance the datafile row
        if (currentLoop === psychoJS.experiment) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        return Scheduler.Event.NEXT;
      }
    }
    
    
function importConditions(currentLoop) {
      return async function () {
        psychoJS.importAttributes(currentLoop.getCurrentTrial());
        return Scheduler.Event.NEXT;
        };
    }
    
    
async function quitPsychoJS(message, isCompleted) {
      // Check for and save orphaned data
      if (psychoJS.experiment.isEntryEmpty()) {
        psychoJS.experiment.nextEntry();
      }
      psychoJS.window.close();
      psychoJS.quit({message: message, isCompleted: isCompleted});
      
      return Scheduler.Event.QUIT;
    }
