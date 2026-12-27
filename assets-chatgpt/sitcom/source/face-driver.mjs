// For renderer integration, use time in seconds and atlas map states.
export function createFaceDriver(seed=12345) {
  let state=seed>>>0, next=0, stop=0, initialized=false;
  const rand=()=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return state/4294967296;};
  return function faceAt(t, defaults, clip, phoneme) {
    if (!initialized) { next=t+2+3*rand();initialized=true; }
    if (t>=next && t>=stop) { stop=next+(rand()<.5?3:4)/30;next=stop+2+3*rand(); }
    const flags={shock_jump:{eyes:'wide',brows:'raised',mouth:'shout'},head_tilt_confused:{eyes:'open',brows:'worried',mouth:'O'},laugh:{eyes:'happy',brows:'raised',mouth:'smile'},facepalm:{eyes:'half',brows:'worried',mouth:'frown'}};
    let f={...defaults,...(flags[clip]||{})};
    if (clip==='talk_gesture' && ['A','E','O','M','rest'].includes(phoneme)) f.mouth=phoneme;
    if (t<stop && t>=stop-4/30 && clip!=='shock_jump') f.eyes='blink';
    return f;
  };
}
