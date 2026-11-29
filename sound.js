// Short tones for route events. Web Audio, no files.
// The AudioContext is made only after the first real user gesture (no autoplay warnings); before it, no tone.
let audioContext = null;

function tone(freqs, opts = {}) {
  const { dur = 0.5, type = 'sine', vol = 0.06 } = opts;
  if (!navigator.userActivation?.hasBeenActive) return;
  audioContext = audioContext || new AudioContext();
  freqs.forEach((f, i) => {
    const osc = audioContext.createOscillator(), gain = audioContext.createGain();
    const t = audioContext.currentTime + i * 0.07;
    osc.type = type;
    osc.frequency.value = f;
    gain.gain.setValueAtTime(0, t);
    gain.gain.linearRampToValueAtTime(vol, t + 0.02);
    gain.gain.exponentialRampToValueAtTime(0.0001, t + dur);
    osc.connect(gain).connect(audioContext.destination);
    osc.start(t);
    osc.stop(t + dur);
  });
}

const SOUND = {
  accept: () => tone([523, 784]),
  reject: () => tone([330, 247], { dur: 0.4, type: 'triangle' }),
  clash: () => tone([311, 329, 349], { dur: 0.9, type: 'sawtooth', vol: 0.03 }),
  done: () => tone([392, 523, 659, 784], { dur: 1.4 }),
};
