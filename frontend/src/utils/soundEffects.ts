// Audio FX disabled for C-RANK Arena

class SoundManager {
  public isMuted: boolean = true;

  public toggleMute(): boolean {
    this.isMuted = true;
    return true;
  }

  public playClick(): void {}

  public playSuccess(): void {}

  public playError(): void {}

  public playBossAlarm(): void {}

  public playVictory(): void {}
}

export const sounds = new SoundManager();
