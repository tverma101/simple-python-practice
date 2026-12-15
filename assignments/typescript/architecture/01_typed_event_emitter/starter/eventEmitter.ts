// Events for this lesson: { login: [string, number]; logout: [string] }.
// Trap: emit must call every handler for that event, and off must remove only the given handler.
class EventEmitter<Events extends Record<string, unknown[]>> {
  handlers: Map<string, Array<(...args: any[]) => void>> = new Map();

  on<K extends keyof Events>(event: K, handler: (...args: Events[K]) => void): void {
  }

  emit<K extends keyof Events>(event: K, ...args: Events[K]): void {
  }

  off<K extends keyof Events>(event: K, handler: (...args: Events[K]) => void): void {
  }
}
module.exports = { EventEmitter };
