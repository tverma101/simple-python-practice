class EventEmitter<Events extends Record<string, unknown[]>> {
  handlers: Map<string, Array<(...args: any[]) => void>> = new Map();

  on<K extends keyof Events>(event: K, handler: (...args: Events[K]) => void): void {
    const key: string = event;
    let list: Array<(...args: any[]) => void> | undefined = this.handlers.get(key);
    if (list === undefined) {
      list = [];
      this.handlers.set(key, list);
    }
    list.push(handler);
  }

  emit<K extends keyof Events>(event: K, ...args: Events[K]): void {
    const list: Array<(...args: any[]) => void> | undefined = this.handlers.get(event);
    if (list === undefined) {
      return;
    }
    for (const handler of list.slice()) {
      handler(...args);
    }
  }

  off<K extends keyof Events>(event: K, handler: (...args: Events[K]) => void): void {
    const key: string = event;
    const list: Array<(...args: any[]) => void> | undefined = this.handlers.get(key);
    if (list === undefined) {
      return;
    }
    this.handlers.set(key, list.filter((existing) => existing !== handler));
  }
}
module.exports = { EventEmitter };
